"""Read-only package/source discovery; no proof, registry edit, or raw-log migration.

This supplements the coordinator's investigation registration. It verifies referenced
metadata and reusable source bytes, not every raw artifact or historical runtime.
Whole-file and lexical-body comparisons are observations, never proof equivalence.
"""
from pathlib import Path
import argparse, collections, hashlib, json, os, re, time

HEX = re.compile(r'^[0-9a-f]{64}$')
QUAL = re.compile(r'qualif|supplement|correction|provenance|limitation|scope|replay|portab|finding|refinement|omission', re.I)
CODE = {'.py', '.c', '.h', '.acsl', '.in', '.patch', '.sh', '.ml'}
CACHE = {}
OBSERVED = {}
BODY_CACHE = {}

def sha(path):
    p = Path(path)
    if not p.is_file():
        return None
    st = p.stat(); key = (str(p), st.st_mtime_ns, st.st_size)
    if key not in CACHE:
        h = hashlib.sha256()
        with p.open('rb') as f:
            for block in iter(lambda: f.read(1024 * 1024), b''):
                h.update(block)
        CACHE[key] = h.hexdigest()
    return CACHE[key]

def load(path):
    return json.loads(Path(path).read_text())

def ref(path, expected=None):
    p = Path(path); digest = sha(p)
    item = {'path': str(p), 'exists': digest is not None, 'sha256': digest}
    if expected is not None:
        item.update(expected_sha256=expected, matches_expected=digest == expected)
    if digest is not None:
        item['bytes'] = p.stat().st_size
        OBSERVED.setdefault(str(p), digest)
    return item

def save(path, data):
    with Path(path).open('x') as f:
        json.dump(data, f, indent=2); f.write('\n'); f.flush(); os.fsync(f.fileno())

def absolute(path, worker):
    p = Path(path)
    return p if p.is_absolute() else worker / p

def identities(data):
    value = data.get('identities', data.get('targets', data.get('identity', data.get('target', []))))
    return [value] if isinstance(value, str) else value

def rows(value, worker):
    if not isinstance(value, dict):
        return {}
    return {str(absolute(k, worker)): v for k, v in value.items()
            if isinstance(v, str) and HEX.fullmatch(v)}

def body_tokens(path, function):
    """Lexical body observation, excluding comments. Reject ambiguous definitions."""
    cache_key = (sha(path), function)
    if cache_key in BODY_CACHE:
        return BODY_CACHE[cache_key]
    text = Path(path).read_text(errors='replace')
    pattern = r'/\*[\s\S]*?\*/|//[^\n]*|"(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\'|[A-Za-z_]\w*|0[xX][0-9a-fA-F]+|\d+(?:\.\d+)?|\S'
    ts = [m.group() for m in re.finditer(pattern, text) if not m.group().startswith(('/*', '//'))]
    depth = 0; found = []
    for i, t in enumerate(ts):
        if depth == 0 and t == function and i + 1 < len(ts) and ts[i + 1] == '(':
            j = i + 1; par = 0
            while j < len(ts):
                par += (ts[j] == '(') - (ts[j] == ')'); j += 1
                if par == 0:
                    break
            if j < len(ts) and ts[j] == '{':
                k = j; braces = 0
                while k < len(ts):
                    braces += (ts[k] == '{') - (ts[k] == '}'); k += 1
                    if braces == 0:
                        break
                if braces == 0:
                    found.append(hashlib.sha256(json.dumps(ts[j:k], separators=(',', ':')).encode()).hexdigest())
        depth += (t == '{') - (t == '}')
    answer = {'definition_count': len(found), 'tokens_sha256': found[0] if len(found) == 1 else None}
    BODY_CACHE[cache_key] = answer
    return answer

def shallow_qualifications(root):
    """Bounded discovery, plus all qualified filenames from recorded manifests."""
    result = []
    if not root.is_dir():
        return result
    for directory, dirs, files in os.walk(root):
        rel = Path(directory).relative_to(root)
        if len(rel.parts) >= 3:
            dirs[:] = []
        dirs[:] = [x for x in dirs if x not in {'snapshot', 'snapshot01', 'snapshot02', 'bin', 'obj', '.git', '__pycache__'}]
        for name in files:
            p = Path(directory) / name
            if p.suffix in {'.json', '.md', '.txt'} and QUAL.search(name):
                result.append(p)
    return result

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--worker', type=Path, required=True)
    ap.add_argument('--main', type=Path, required=True)
    ap.add_argument('--legacy-plan', type=Path, required=True)
    ap.add_argument('--out', type=Path, required=True)
    a = ap.parse_args(); assert not a.out.exists(); a.out.mkdir(parents=True)
    specs = a.main / 'proof/frama-c/specs'
    migration_path = specs / 'runners/manifest.json'
    migration = load(migration_path)['assets']
    by_original = collections.defaultdict(list)
    for name, entry in migration.items():
        if entry.get('original_sha256'):
            by_original[entry['original_sha256']].append((name, entry))
    legacy = [x for x in load(a.legacy_plan)['packages'] if x['lane'] == 'worker-sntp']
    assert len(legacy) == 9
    inputs = [(p, None) for p in sorted(a.worker.glob('result-*.json'))]
    inputs += [(Path(x['result']['path']), x) for x in legacy]
    registrations = collections.defaultdict(list)
    for p in (a.main / 'proof/frama-c/codebase/investigations').glob('*/record.json'):
        d = load(p)
        registrations[json.dumps(d, sort_keys=True)].append(p)
    summary = []; packages = a.out / 'packages'; packages.mkdir()
    for result_path, old in inputs:
        d = load(result_path); worker = result_path.parent; ids = identities(d)
        assert ids and all(isinstance(x, str) and len(x.split(':')) == 3 for x in ids), result_path
        slug = result_path.stem.removeprefix('result-'); key = ('legacy-' if old else '') + slug
        handoff = Path(old['handoff']['path']) if old else worker / ('HANDOFF_' + slug.upper().replace('-', '_') + '.md')
        assert handoff.is_file(), handoff
        result_ref = ref(result_path, old['result']['sha256'] if old else None)
        handoff_ref = ref(handoff, old['handoff']['sha256'] if old else None)
        modern = isinstance(d.get('evidence'), str)
        task = Path(d['evidence']) if modern else worker / 'tmp' / slug
        manifest_refs = []; assets = {}; raw = {}; seals = []
        if modern:
            # A failed publication may precede the delivered one. Select by exact
            # result hash, never by highest directory suffix.
            matched = []
            for pub in task.glob('publication*'):
                if (pub / 'result.json').is_file() and sha(pub / 'result.json') == sha(result_path):
                    matched.append(pub)
            assert len(matched) == 1, (key, matched)
            pub = matched[0]
            for name in ['SEAL.json', 'POSTSEAL.json']:
                if (pub / name).is_file(): seals.append(ref(pub / name))
            for name in ['assets-manifest.json', 'raw-manifest.json']:
                p = pub / name; expected = d.get(name.replace('-', '_').removesuffix('.json') + '_sha256')
                manifest_refs.append(ref(p, expected)); content = load(p)
                if name.startswith('assets'): assets.update(rows(content, worker))
                else:
                    raw.update({str(task / k) if not Path(k).is_absolute() else k: v for k, v in content.items()})
        elif isinstance(d.get('manifests'), dict):
            for name, entry in d['manifests'].items():
                p = Path(entry['path']); manifest_refs.append(ref(p, entry['sha256']))
                if name == 'assets.json': assets.update(rows(load(p), worker))
                if name == 'raw.json': raw.update(rows(load(p), worker))
            pub = Path(d['manifests']['assets.json']['path']).parent
            if (pub / 'publication.json').is_file(): seals.append(ref(pub / 'publication.json'))
        else:
            assets.update(rows(d.get('assets', {}), worker))
            for field in ['input_hash_manifests', 'report_artifact_hashes']:
                for path, digest in rows(d.get(field), worker).items():
                    manifest_refs.append(ref(path, digest))
            if isinstance(d.get('raw_artifacts_manifest'), str):
                p = absolute(d['raw_artifacts_manifest'], worker); manifest_refs.append(ref(p)); raw.update(rows(load(p), worker))
            # Old records use report-manifest plus root result/handoff hashes;
            # do not manufacture a modern SEAL.json.
        for s in seals:
            data = load(s['path'])
            for field, expected in [('result_sha256', sha(result_path)), ('handoff_sha256', sha(handoff))]:
                if field in data: s[field + '_matches_delivery'] = data[field] == expected
        src_map = {}
        for field in ['sources', 'source_sha256', 'source_dependency_hashes']:
            for path, digest in d.get(field, {}).items():
                if isinstance(digest, str) and HEX.fullmatch(digest) and Path(path).suffix in {'.c', '.h'}:
                    rel = path.removeprefix('CycloneTCP/')
                    if path.startswith('Common/'): rel = '../' + path
                    src_map[rel] = {'sha256': digest, 'result_pointer': '/' + field + '/' + path}
        binding_reports = []
        for field in ['canonical_binding', 'profile_source_binding']:
            binding = d.get(field)
            if isinstance(binding, dict) and isinstance(binding.get('path'), str):
                binding_path = absolute(binding['path'], worker)
                binding_reports.append(ref(binding_path, binding.get('sha256')))
                binding = load(binding_path) if binding_path.is_file() else None
            if isinstance(binding, dict):
                for item in binding.get('bindings', []):
                    if not isinstance(item, dict): continue
                    path = item.get('source'); digest = item.get('source_sha256')
                    if not isinstance(path, str) or not isinstance(digest, str) or not HEX.fullmatch(digest): continue
                    if '/CycloneTCP/' in path: rel = path.rsplit('/CycloneTCP/', 1)[1]
                    elif '/Common/' in path: rel = '../Common/' + path.rsplit('/Common/', 1)[1]
                    else: continue
                    if Path(rel).suffix in {'.c', '.h'}:
                        prior = src_map.get(rel)
                        if prior and prior['sha256'] != digest:
                            binding_reports.append({'binding_conflict': rel, 'declared': prior, 'additional': item, 'scope': 'Distinct source versions retained; no overwrite.'})
                        else:
                            src_map[rel] = {'sha256': digest, 'result_pointer': '/' + field, 'source_witness': ref(path, digest)}
        source_comparison = []
        for rel, item in src_map.items():
            mainpath = a.main / rel; before = ref(mainpath)
            source_comparison.append({'relative_path': rel, 'declared_historical': item, 'main': before, 'whole_file_equal': before['sha256'] == item['sha256']})
        # All manifest-bound primary C/H variants remain explicit: do not infer
        # which variant was final merely from a candidate directory's name.
        variants = []; merged = dict(raw); merged.update(assets)
        for identity in ids:
            rel, function, _ = identity.split(':'); mainpath = a.main / rel
            mainref = ref(mainpath); mainbody = body_tokens(mainpath, function)
            groups = collections.defaultdict(list)
            for path, digest in merged.items():
                if path.endswith('/' + rel) and isinstance(digest, str) and HEX.fullmatch(digest): groups[digest].append(path)
            if rel in src_map:
                digest = src_map[rel]['sha256']; original = worker / 'CycloneTCP' / rel
                if sha(original) == digest: groups[digest].append(str(original))
            observations = []
            for digest, paths in sorted(groups.items()):
                available = next((Path(p) for p in paths if sha(p) == digest), None)
                body = body_tokens(available, function) if available else None
                observations.append({'sha256': digest, 'manifest_bound_paths': sorted(set(paths)), 'verified_witness': ref(available, digest) if available else None, 'whole_file_equals_main': digest == mainref['sha256'], 'lexical_body': body, 'lexical_body_equals_main': bool(body and body['tokens_sha256'] and body['tokens_sha256'] == mainbody['tokens_sha256'])})
            variants.append({'identity': identity, 'main': mainref, 'main_lexical_body': mainbody, 'variants': observations, 'qualification': 'Lexical body equality ignores comments only; does not establish type/macro/header/profile/helper/contract or proof equivalence. Final variant selection remains in the bound result/replay, not inferred here.'})
        header_variants = []
        for rel in sorted({str(Path(i.split(':')[0]).with_suffix('.h')) for i in ids}):
            groups = collections.defaultdict(list)
            for path, digest in merged.items():
                if path.endswith('/' + rel) and isinstance(digest, str) and HEX.fullmatch(digest): groups[digest].append(path)
            if rel in src_map:
                original = worker / 'CycloneTCP' / rel; digest = src_map[rel]['sha256']
                if sha(original) == digest: groups[digest].append(str(original))
            mainref = ref(a.main / rel); observations = []
            for digest, paths in sorted(groups.items()):
                witness = next((p for p in paths if sha(p) == digest), None)
                observations.append({'sha256': digest, 'manifest_bound_paths': sorted(set(paths)), 'verified_witness': ref(witness, digest) if witness else None, 'whole_file_equals_main': digest == mainref['sha256']})
            header_variants.append({'relative_path': rel, 'main': mainref, 'variants': observations, 'qualification': 'All declared header versions retained; exact consumed final header remains bound by original argv/dependency manifests.'})
        reusable = []; roots = set(); absent = []; migration_matches = []
        for path, digest in sorted(assets.items()):
            p = Path(path)
            if p.suffix not in CODE or any(x in p.parts for x in ['wp', 'session', 'sessions', '__pycache__']): continue
            r = ref(p, digest)
            r['asset_role'] = 'runner/tool source' if p.suffix in {'.py', '.sh', '.ml'} else 'contract/patch source' if p.suffix in {'.acsl', '.in', '.patch'} else 'manifest-bound source/fixture/view; canonical reusable role not inferred'
            reusable.append(r)
            if not r['matches_expected']: absent.append(r)
            marker = '/specs/'
            if marker in path:
                prefix, tail = path.split(marker, 1); parts = tail.split('/')
                if 'packages' in parts:
                    at = parts.index('packages'); roots.add(prefix + marker + '/'.join(parts[:at + 3]))
            elif p.is_relative_to(task):
                roots.add(str(task))
            # Only actual captured original bytes qualify for this declared
            # migration mapping; a basename match alone is insufficient.
            for legacy_name, entry in by_original.get(digest, []):
                canonical = specs / 'runners' / entry['canonical']
                expected = entry.get('payload_sha256', entry.get('original_sha256'))
                migration_matches.append({'captured': r, 'migration_key': legacy_name, 'canonical': ref(canonical, expected), 'source_read_edits': entry.get('source_read_edits', []), 'scope': 'Declared migration lineage from exact original hash; transformed payload equivalence is not re-proved by this index.'})
        qual = {}
        for field, value in d.items():
            if QUAL.search(field):
                encoded = json.dumps(value, sort_keys=True).encode()
                qual['/' + field] = {'value': value} if len(encoded) < 24000 else {'encoded_sha256': hashlib.sha256(encoded).hexdigest(), 'encoded_bytes': len(encoded), 'scope': 'Full value preserved at this JSON pointer in the hash-bound result; not copied into compact index.'}
        extra = set(shallow_qualifications(task))
        sibling_roots = [p for p in (worker / 'tmp').glob(slug + '-*') if p.is_dir()]
        for sibling in sibling_roots:
            extra.update(shallow_qualifications(sibling))
        for path in merged:
            p = Path(path)
            if QUAL.search(p.name) and p.suffix in {'.json', '.md', '.txt'}: extra.add(p)
        # Selected root-level supplements can lie beside rather than inside the
        # original task. Keep them if their stem names this package.
        for p in worker.glob('*'):
            if p.is_file() and QUAL.search(p.name) and slug.replace('-', '_') in p.stem.lower().replace('-', '_'): extra.add(p)
        supplemental = [ref(p, merged.get(str(p))) for p in sorted(extra) if p.is_file()]
        reg = [ref(p) for text, paths in registrations.items() if sha(result_path) in text for p in paths]
        data = {'id': key, 'identities': ids, 'historical_old_campaign': bool(old), 'result': result_ref, 'handoff': handoff_ref, 'registration_records': reg, 'seal_records': seals, 'manifests': manifest_refs, 'source_comparison': source_comparison, 'primary_source_variants': variants, 'primary_header_variants': header_variants, 'canonical_source_binding_reports': binding_reports, 'reusable_source_roots': sorted(roots), 'reusable_assets': reusable, 'missing_or_changed_reusable_assets': absent, 'declared_payload_migrations': migration_matches, 'migration_status': 'modern main source packages discoverable; consumption scope remains in result' if modern else 'historical mixed source/evidence package; lazy importer/source migration deferred', 'qualification_fields': qual, 'supplemental_artifacts': supplemental, 'supplement_search_sibling_roots': [str(p) for p in sorted(sibling_roots)], 'main_sidecars': [x for x in reusable if Path(x['path']).suffix in {'.acsl', '.in'} and '/specs/contracts/' in x['path']], 'importer_qualification': 'Sidecar presence and recorded canonical/consumption report references are discovery evidence only. This index does not re-execute Importer or revalidate effective merged contract consumption.', 'reviewed': False, 'accepted': False, 'certified': False}
        save(packages / (key + '.json'), data)
        summary.append({'id': key, 'identities': ids, 'details': ref(packages / (key + '.json')), 'result': result_ref, 'handoff': handoff_ref, 'seal_records': seals, 'main_source_roots': [x for x in sorted(roots) if '/specs/' in x], 'private_source_roots': [x for x in sorted(roots) if '/specs/' not in x], 'migration_status': data['migration_status'], 'manifest_count': len(manifest_refs), 'qualified_supplement_count': len(supplemental), 'reusable_asset_count': len(reusable), 'missing_or_changed_reusable_asset_count': len(absent), 'payload_migration_count': len(migration_matches), 'source_variants': sum(len(x['variants']) for x in variants), 'header_variants': sum(len(x['variants']) for x in header_variants), 'declared_source_comparisons': len(source_comparison), 'historical_old_campaign': bool(old)})
        print(json.dumps({'package': key, 'assets_checked': len(reusable), 'missing_or_changed': len(absent), 'variants': summary[-1]['source_variants']}), flush=True)
    source_stability = []
    for path, digest in sorted(OBSERVED.items()):
        # Metadata and reusable source observations only. Raw artifact contents
        # were intentionally not exhaustively rehashed.
        current = sha(path)
        if current != digest: source_stability.append({'path': path, 'before': digest, 'after': current})
    save(a.out / 'observed-inputs.json', OBSERVED)
    result = {'schema_version': 1, 'generated_unix': time.time(), 'tool': ref(__file__), 'worker': str(a.worker), 'main': str(a.main), 'legacy_plan': ref(a.legacy_plan), 'runner_migration_manifest': ref(migration_path), 'scope': 'Read-only discovery and source-binding supplement to coordinator registration. No proof rerun, acceptance, central mutation, or raw-log copy into Git. Metadata and selected reusable source hashes rechecked; raw manifests bound, not all raw artifacts rehashed.', 'body_comparison_scope': 'Lexical target-body observations alone are not semantics or proof equivalence. All manifest-bound variants retained; final-stage selection not guessed.', 'supplement_discovery_scope': 'Qualified filenames from recorded asset/raw manifests plus bounded task-depth3, matching worker/tmp sibling roots and matching worker-root supplements. Full limitations remain preserved in hash-bound result/handoff and pointed fields. No claim that every free-form unregistered external document was found.', 'packages': summary, 'counts': {'packages': len(summary), 'current_campaign': sum(not x['historical_old_campaign'] for x in summary), 'old_pending': len(legacy), 'primary_occurrences': sum(len(x['identities']) for x in summary), 'unique_primary_identities': len({i for x in summary for i in x['identities']}), 'modern': sum(bool(x['main_source_roots']) for x in summary), 'observed_input_files': len(OBSERVED), 'missing_or_changed_reusable_assets': sum(x['missing_or_changed_reusable_asset_count'] for x in summary)}, 'observation_changes': source_stability, 'reviewed': False, 'accepted': False, 'certified': False}
    save(a.out / 'index.json', result)
    save(a.out / 'INDEX_SEAL.json', {'index': ref(a.out / 'index.json'), 'observed_inputs': ref(a.out / 'observed-inputs.json'), 'package_details': {p.name: sha(p) for p in sorted(packages.iterdir())}, 'scope': 'Index seal only, not a proof-package recertification.'})
    print(json.dumps(result['counts']))

if __name__ == '__main__':
    main()
