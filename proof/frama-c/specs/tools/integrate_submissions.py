#!/usr/bin/env python3
"""Register immutable investigator submissions without promoting proof acceptance.

Large result exports stay in the evidence library. This tool copies only the
handoff and a compact record. It uses explicit primary fields, never helper goals,
to update the investigation queue. Existing decisions/evidence are retained.
"""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
import hashlib
import json
from pathlib import Path
import re

PRIMARY_KEYS = ('primary_targets', 'identities', 'targets', 'target', 'identity')
DECISIONS = ('reviewed', 'accepted', 'certified')
IDENTITY = re.compile(r'[^:]+\.c:[A-Za-z_]\w*:[1-9]\d*\Z')


def digest(path):
    before = path.stat()
    h = hashlib.sha256()
    with path.open('rb') as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b''):
            h.update(chunk)
    after = path.stat()
    if (before.st_size, before.st_mtime_ns, before.st_ino) != (after.st_size, after.st_mtime_ns, after.st_ino):
        raise ValueError(f'Input changed while reading: {path}')
    return h.hexdigest()


def ref(path):
    return {'path': str(path.resolve()), 'sha256': digest(path), 'bytes': path.stat().st_size}


def load_bound(path):
    bound = ref(path)
    data = json.loads(path.read_text())
    if digest(path) != bound['sha256']:
        raise ValueError(f'Changed JSON: {path}')
    return data, bound


def write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + '.tmp')
    tmp.write_text(json.dumps(data, indent=2) + '\n')
    tmp.replace(path)


def primary_ids(data, queue):
    names = defaultdict(list)
    for row in queue.values():
        names[row['function']].append(row['identity'])
    key = next((k for k in PRIMARY_KEYS if k in data), None)
    if key is None:
        return []
    values = data[key]
    if isinstance(values, dict) and 'identity' not in values and 'function' not in values:
        # Some historical reports label explicit primary records by role.
        if not values or not all(isinstance(v, dict) and isinstance(v.get('identity'), str) for v in values.values()):
            raise ValueError('Unsupported primary mapping')
        values = list(values.values())
    values = values if isinstance(values, list) else [values]
    found = []
    for value in values:
        if isinstance(value, dict):
            value = value.get('identity', value.get('function'))
        if not isinstance(value, str):
            raise ValueError(f'Unsupported primary identity: {value!r}')
        if value not in queue:
            matches = names.get(value, [])
            if len(matches) != 1:
                raise ValueError(f'Missing/ambiguous primary: {value}')
            value = matches[0]
        if not IDENTITY.fullmatch(value) or value in found:
            raise ValueError(f'Invalid/duplicate primary: {value}')
        found.append(value)
    if not found:
        raise ValueError('Empty explicit primary selection')
    return found


def build(root, campaign, destination):
    if destination.exists():
        raise ValueError('Use a fresh plan path')
    q, qb = load_bound(root / 'proof/frama-c/codebase/eva-first-investigation-queue.json')
    queue = {x['identity']: x for x in q['items']}
    if len(queue) != len(q['items']):
        raise ValueError('Duplicate queue identities')
    entries, skipped, already = [], [], []
    existing_index = root / 'proof/frama-c/codebase/investigations/index.json'
    existing = {}
    if existing_index.is_file():
        for item in json.loads(existing_index.read_text())['packages']:
            record = json.loads((existing_index.parent.parent / item['record']).read_text())
            existing[record['id']] = record
    for lane in ('worker-dhcp', 'worker-igmp', 'worker-sntp'):
        for path in sorted((campaign / lane).glob('result*.json')):
            data, bound = load_bound(path)
            ids = primary_ids(data, queue)
            if not ids:
                skipped.append(bound)
                continue
            handoff = path.with_name('HANDOFF_' + path.stem.removeprefix('result-').replace('-', '_').upper() + '.md')
            if not handoff.is_file():
                raise ValueError(f'Missing handoff for {path}')
            # Candidate reports are not granted an acceptance flag by registration.
            flags = {k: data.get(k) for k in DECISIONS}
            if any(v not in (False, None) for v in flags.values()):
                raise ValueError(f'Explicit review reconciliation required: {path}')
            name = lane.removeprefix('worker-') + '-' + path.stem.removeprefix('result-')
            if name in existing:
                old = existing[name]
                if old['result'] != bound or old['handoff'] != ref(handoff) or old['identities'] != ids:
                    raise ValueError(f'Previously registered submission changed: {name}')
                already.append(name)
                continue
            source_paths = sorted({i.rsplit(':', 2)[0] for i in ids})
            entries.append({
                'id': name, 'lane': lane, 'identities': ids, 'result': bound,
                'handoff': ref(handoff), 'original_decisions': flags,
                'source_observation_at_registration': {p: ref(root / p) for p in source_paths},
                'reported_status': data.get('status', 'See bound handoff and result for scoped outcomes'),
                'integration': 'registered; qualified investigation, not proof acceptance',
                'reviewed': False, 'accepted': False, 'certified': False,
                'evidence_scope': 'Original source/profile/contract snapshots and all limitations remain authoritative. Current source hashes are observations, not proof-transfer evidence.',
                'migration': 'Importer packages are published separately; older unreviewed recipes retain authorized lazy migration at semantic review.',
            })
    write(destination, {'schema_version': 1, 'queue_before': qb, 'campaign': str(campaign.resolve()),
                        'packages': entries, 'nonprimary_reports': skipped, 'already_registered': already,
                        'package_count': len(entries),
                        'function_count': len({i for e in entries for i in e['identities']})})
    return {'packages': len(entries), 'functions': len({i for e in entries for i in e['identities']})}


def verify_ref(bound):
    path = Path(bound['path'])
    if not path.is_file() or digest(path) != bound['sha256']:
        raise ValueError(f'Missing/changed bound evidence: {path}')


def build_legacy(root, destination):
    """Use explicit pending leases, not a filename/mtime guess about old work."""
    if destination.exists():
        raise ValueError('Use a fresh plan path')
    base = root / 'proof/frama-c/codebase'
    queue, qb = load_bound(base / 'eva-first-investigation-queue.json')
    leases, lb = load_bound(base / 'parallel-investigation-leases.json')
    by_id = {x['identity']: x for x in queue['items']}
    entries = []
    for lane in leases['leases']:
        for name in lane.get('pending_handoffs', []):
            handoff = Path(lane['workspace']) / name
            stem = name.removeprefix('HANDOFF_').removesuffix('.md').lower().replace('_', '-')
            result = handoff.with_name('result-' + stem + '.json')
            data, bound = load_bound(result)
            ids = primary_ids(data, by_id)
            if not ids or any(data.get(k) not in (False, None) for k in DECISIONS):
                raise ValueError('Legacy primary/decision requires explicit reconciliation: ' + str(result))
            entries.append({
                'id': 'legacy-' + lane['worker'] + '-' + stem, 'lane': 'worker-' + lane['worker'],
                'identities': ids, 'result': bound, 'handoff': ref(handoff),
                'original_decisions': {k: data.get(k) for k in DECISIONS},
                'source_observation_at_registration': {p: ref(root / p) for p in sorted({i.rsplit(':', 2)[0] for i in ids})},
                'reported_status': data.get('status', 'Historical qualified investigation; see bound scope'),
                'relationship': 'historical_supplement',
                'integration': 'registered; preserve newer records for overlapping functions',
                'reviewed': False, 'accepted': False, 'certified': False,
                'evidence_scope': 'Historical captured source/profile only; current-source revalidation remains required.',
                'migration': 'Older unreviewed recipe; lazy migration at semantic review remains authorized.',
            })
    write(destination, {'schema_version': 1, 'queue_before': qb, 'leases_before': lb,
                        'packages': entries, 'package_count': len(entries),
                        'function_count': len({i for e in entries for i in e['identities']})})
    return {'packages': len(entries), 'functions': len({i for e in entries for i in e['identities']})}


def apply(root, plan_path):
    plan, plan_ref = load_bound(plan_path)
    queue_path = root / 'proof/frama-c/codebase/eva-first-investigation-queue.json'
    queue = json.loads(queue_path.read_text())
    if digest(queue_path) != plan['queue_before']['sha256']:
        raise ValueError('Queue changed after planning; generate a fresh plan')
    folder = root / 'proof/frama-c/codebase/investigations'
    # Validate everything before changing the queue or publishing records.
    destinations = []
    prior_index = json.loads((folder / 'index.json').read_text())['packages'] if (folder / 'index.json').is_file() else []
    ids = {identity for item in prior_index for identity in item['identities']}
    for entry in plan['packages']:
        if not re.fullmatch(r'[a-z0-9][a-z0-9-]*', entry['id']) or any(entry[k] for k in DECISIONS):
            raise ValueError('Unsafe package ID or unsupported acceptance promotion')
        for key in ('result', 'handoff'):
            verify_ref(entry[key])
        for bound in entry['source_observation_at_registration'].values():
            verify_ref(bound)
        dest = folder / entry['id']
        if dest.exists():
            raise ValueError(f'Record already exists: {dest}')
        if ids.intersection(entry['identities']) and entry.get('relationship') != 'historical_supplement':
            raise ValueError('Multiple packages claim the same primary; reconcile versions explicitly')
        ids.update(entry['identities'])
        destinations.append(dest)
    before = plan_path.parent / (plan_path.stem + '-queue-before-registration.json')
    if before.exists():
        raise ValueError('Queue backup already exists')
    before.write_bytes(queue_path.read_bytes())
    by_id = {x['identity']: x for x in queue['items']}
    index = list(prior_index)
    for entry, dest in zip(plan['packages'], destinations):
        dest.mkdir(parents=True)
        (dest / 'HANDOFF.md').write_bytes(Path(entry['handoff']['path']).read_bytes())
        record = dict(entry, registration_plan=plan_ref)
        record['local_handoff'] = str((dest / 'HANDOFF.md').relative_to(root))
        write(dest / 'record.json', record)
        rel = str((dest / 'record.json').relative_to(root / 'proof/frama-c/codebase'))
        index.append({'id': entry['id'], 'identities': entry['identities'], 'record': rel,
                      'sha256': digest(dest / 'record.json')})
        for identity in entry['identities']:
            row = by_id[identity]
            if entry.get('relationship') == 'historical_supplement' and row.get('review_record'):
                row.setdefault('historical_investigation_supplements', []).append({
                    'record': rel, 'sha256': digest(dest / 'record.json'),
                    'scope': 'Earlier source/profile; does not supersede the newer investigation',
                })
                continue
            row.setdefault('integration_history', []).append({
                'previous': {k: row.get(k) for k in ('stage', 'reviewed', 'review_record', 'review_record_sha256')},
                'new_record': rel, 'reason': 'Completed worker investigation registered; proof acceptance unchanged',
            })
            row['stage'] = 'investigated_parallel_qualified'
            row['reviewed'] = False
            row['review_record'] = rel
            row['review_record_sha256'] = digest(dest / 'record.json')
            row['integration_status'] = 'registered_unaccepted'
            row['current_source_proof_status'] = 'not_certified_by_registration'
    queue['stage_counts'] = dict(sorted(Counter(x['stage'] for x in queue['items']).items()))
    queue.setdefault('investigation_registrations', []).append(plan_ref)
    write(queue_path, queue)
    write(folder / 'index.json', {'schema_version': 1, 'packages': index,
                                 'package_count': len(index), 'function_count': len(ids),
                                 'scope': 'Registered scoped investigations; not an accepted-proof catalog'})
    return {'packages': len(index), 'functions': len(ids), 'queue_backup': str(before)}


def verify(root, external=True):
    base = root / 'proof/frama-c/codebase'
    index = json.loads((base / 'investigations/index.json').read_text())
    queue = json.loads((base / 'eva-first-investigation-queue.json').read_text())
    rows = {x['identity']: x for x in queue['items']}
    seen = set()
    package_ids, record_paths = set(), set()
    for item in index['packages']:
        if item['id'] in package_ids or item['record'] in record_paths:
            raise ValueError('Duplicate package record in index')
        package_ids.add(item['id']); record_paths.add(item['record'])
        path = base / item['record']
        if digest(path) != item['sha256']:
            raise ValueError(f'Changed compact record: {path}')
        record = json.loads(path.read_text())
        if record['identities'] != item['identities'] or any(record[k] for k in DECISIONS):
            raise ValueError(f'Identity or acceptance changed: {path}')
        if digest(root / record['local_handoff']) != record['handoff']['sha256']:
            raise ValueError('Handoff copy changed')
        if external:
            verify_ref(record['result'])
            verify_ref(record['handoff'])
        for identity in item['identities']:
            row = rows[identity]
            primary = row.get('review_record') == item['record']
            supplements = row.get('historical_investigation_supplements', [])
            supplement = any(x['record'] == item['record'] and x['sha256'] == item['sha256'] for x in supplements)
            if not primary and not (record.get('relationship') == 'historical_supplement' and supplement):
                raise ValueError(f'Missing queue binding: {identity}')
            if primary and (row.get('review_record_sha256') != item['sha256'] or row['reviewed']):
                raise ValueError(f'Queue digest/decision mismatch: {identity}')
            seen.add(identity)
    if len(seen) != index['function_count'] or len(index['packages']) != index['package_count']:
        raise ValueError('Index census mismatch')
    if dict(Counter(x['stage'] for x in queue['items'])) != queue['stage_counts']:
        raise ValueError('Queue census mismatch')
    return {'packages_checked': len(index['packages']), 'functions_checked': len(seen),
            'external_results_rehashed': external, 'proofs_accepted': 0}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[4])
    sub = p.add_subparsers(dest='command', required=True)
    b = sub.add_parser('plan'); b.add_argument('--campaign', type=Path, required=True); b.add_argument('--out', type=Path, required=True)
    legacy = sub.add_parser('legacy-plan'); legacy.add_argument('--out', type=Path, required=True)
    a = sub.add_parser('apply'); a.add_argument('--plan', type=Path, required=True)
    v = sub.add_parser('verify'); v.add_argument('--local-only', action='store_true')
    args = p.parse_args(); root = args.root.resolve()
    if args.command == 'plan': result = build(root, args.campaign, args.out)
    elif args.command == 'legacy-plan': result = build_legacy(root, args.out)
    elif args.command == 'apply': result = apply(root, args.plan)
    else: result = verify(root, not args.local_only)
    print(json.dumps(result, sort_keys=True))


if __name__ == '__main__':
    main()
