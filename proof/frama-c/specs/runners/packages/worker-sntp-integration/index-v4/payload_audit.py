"""Map captured common-runner pools to main migration lineage, without replay.

A broad input freeze includes unused scripts. Pool membership does not prove a
runner was invoked or imported, and common-runner availability does not migrate
the package's private fixture/contracts/driver.
"""
from pathlib import Path
import argparse, hashlib, json, os, collections

def h(p):
    p = Path(p)
    if not p.is_file(): return None
    s = hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda: f.read(1024 * 1024), b''): s.update(b)
    return s.hexdigest()

def read(p): return json.loads(Path(p).read_text())
def save(p, data):
    with Path(p).open('x') as f:
        json.dump(data, f, indent=2); f.write('\n'); f.flush(); os.fsync(f.fileno())

def main():
    p = argparse.ArgumentParser(); p.add_argument('--index', type=Path, required=True)
    p.add_argument('--main', type=Path, required=True); p.add_argument('--out', type=Path, required=True)
    a = p.parse_args(); assert not a.out.exists(); a.out.mkdir(parents=True)
    index = read(a.index); migration_path = a.main / 'proof/frama-c/specs/runners/manifest.json'
    migration_hash = h(migration_path); migration = read(migration_path)['assets']; cache = {}; outputs = []; observed = {}
    for package in index['packages']:
        result_path = Path(package['result']['path']); assert h(result_path) == package['result']['sha256']
        worker = result_path.parent; d = read(result_path); captures = {}
        def path(s):
            q = Path(s); return q if q.is_absolute() else worker / q
        if isinstance(d.get('input_hash_manifests'), dict):
            captures.update({str(path(k)): v for k, v in d['input_hash_manifests'].items()})
        if isinstance(d.get('manifests'), dict) and 'input-manifests.json' in d['manifests']:
            item = d['manifests']['input-manifests.json']; assert h(item['path']) == item['sha256']
            captures.update({str(path(k)): v for k, v in read(item['path']).items()})
        if d.get('evidence'):
            root = Path(d['evidence']); detail = read(package['details']['path'])
            for item in detail['manifests']:
                if Path(item['path']).name == 'raw-manifest.json':
                    assert h(item['path']) == item['sha256']
                    for k, v in read(item['path']).items():
                        if k.endswith('/inputs-before.json'):
                            q = Path(k); captures[str(q if q.is_absolute() else root / q)] = v
        bindings = {}; manifests = []; unrecognized = []
        for name, digest in sorted(captures.items()):
            actual = h(name); manifests.append({'path': name, 'expected_sha256': digest, 'actual_sha256': actual, 'matches': actual == digest})
            if actual != digest: continue
            observed[name] = digest
            if digest not in cache:
                data = read(name); records = data.get('files', data) if isinstance(data, dict) else None
                found = []
                if isinstance(records, dict):
                    for source, value in records.items():
                        if not isinstance(source, str) or not isinstance(value, str) or len(value) != 64: continue
                        marker = '/proof/frama-c/'
                        if marker not in source: continue
                        relative = source.split(marker, 1)[1]
                        if relative in migration:
                            found.append((source, value, relative))
                cache[digest] = found
            if not cache[digest]: unrecognized.append(name)
            for source, value, relative in cache[digest]:
                key = (relative, value)
                if key not in bindings:
                    entry = migration[relative]; canonical = a.main / 'proof/frama-c/specs/runners' / entry['canonical']
                    expected = entry.get('payload_sha256', entry.get('original_sha256'))
                    current = h(canonical); observed[str(canonical)] = current
                    bindings[key] = {'legacy_key': relative, 'captured_original_sha256': value, 'migration_original_sha256': entry.get('original_sha256'), 'original_hash_matches': value == entry.get('original_sha256'), 'canonical': str(canonical), 'canonical_sha256': current, 'expected_canonical_sha256': expected, 'canonical_current_matches': current == expected, 'source_read_edits': entry.get('source_read_edits', []), 'captured_source_paths': set(), 'manifest_paths': set()}
                bindings[key]['captured_source_paths'].add(source); bindings[key]['manifest_paths'].add(name)
        values = []
        for value in bindings.values():
            value['captured_source_paths'] = sorted(value['captured_source_paths']); value['manifest_paths'] = sorted(value['manifest_paths']); values.append(value)
        values.sort(key=lambda x: (x['legacy_key'], x['captured_original_sha256']))
        detail = {'package': package['id'], 'result_sha256': package['result']['sha256'], 'capture_manifests': manifests, 'pool_bindings': values, 'zero_matching_runner_manifests': unrecognized, 'scope': 'Captured input pool, not actual execution/consumption. Only exact original-hash matches plus current canonical hash establish availability through the recorded migration. No semantic equivalence or package portability theorem.'}
        destination = a.out / (package['id'] + '.json'); save(destination, detail)
        outputs.append({'package': package['id'], 'detail': str(destination), 'sha256': h(destination), 'capture_manifests': len(manifests), 'mismatching_capture_manifests': sum(not x['matches'] for x in manifests), 'runner_versions': len(values), 'compatible_versions': sum(x['original_hash_matches'] and x['canonical_current_matches'] for x in values), 'distinct_original_versions': sum(not x['original_hash_matches'] for x in values), 'missing_or_changed_canonical': sum(not x['canonical_current_matches'] for x in values)})
        print(json.dumps(outputs[-1]), flush=True)
    changes = [{'path': k, 'before': v, 'after': h(k)} for k, v in observed.items() if h(k) != v]
    assert h(migration_path) == migration_hash
    save(a.out / 'result.json', {'index': str(a.index), 'index_sha256': h(a.index), 'migration_manifest': str(migration_path), 'migration_manifest_sha256': migration_hash, 'tool_sha256': h(__file__), 'packages': outputs, 'observed_files': len(observed), 'changes': changes, 'scope': 'Read-only captured-runner-pool audit. No analyzer, compiler or test invocation. Private primary source packages remain private despite common runner availability.', 'reviewed': False, 'accepted': False, 'certified': False})

if __name__ == '__main__': main()
