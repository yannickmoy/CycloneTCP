#!/usr/bin/env python3
"""Import CycloneTCP dispatch observations and sealed handoffs into LEANin.

Existing dispatch files and proof registry stay authoritative. This adapter does
not schedule agents, apply repairs, register proof results, or accept proofs.
"""
import argparse
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import sys
import tempfile


def load_helper(skill):
    scripts = skill / 'scripts'
    sys.path.insert(0, str(scripts))
    spec = importlib.util.spec_from_file_location('leanin_coordination', scripts / 'coordination.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def stable_json(path, helper):
    before = helper.bound(path)
    data = helper.load_json(path)
    if helper.bound(path) != before:
        raise ValueError('Changed JSON during read: ' + str(path))
    return data, before


def frozen_json(folder, data, helper):
    wire = (helper.encoded(data) + '\n').encode()
    name = hashlib.sha256(wire).hexdigest() + '.json'
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / name
    if target.exists():
        if target.read_bytes() != wire:
            raise ValueError('Changed immutable adapter snapshot')
    else:
        fd, tmp = tempfile.mkstemp(dir=folder, prefix='.snapshot-')
        try:
            with os.fdopen(fd, 'wb') as stream:
                stream.write(wire); stream.flush(); os.fsync(stream.fileno())
            os.replace(tmp, target)
        finally:
            if os.path.exists(tmp):
                os.unlink(tmp)
    return helper.bound(target)


def artifact(entry, key, helper):
    expected = entry.get(key + '_sha256')
    if key in entry:
        result = helper.bound(entry[key])
    else:
        # Historical IPv6 entries omit paths, but declare exact content hashes.
        if not expected or not entry.get('evidence'):
            raise ValueError('Missing explicit artifact path/hash: ' + key)
        pattern = 'result*.json' if key == 'result' else 'HANDOFF*.md'
        candidates = [helper.bound(p) for p in Path(entry['evidence']).glob(pattern)]
        matches = [r for r in candidates if r['sha256'] == expected]
        if len(matches) != 1:
            raise ValueError('Missing/ambiguous hash-bound artifact: ' + key)
        result = matches[0]
    if expected and result['sha256'] != expected:
        raise ValueError('Declared artifact hash mismatch: ' + result['path'])
    return result


def registration_receipts(base, helper):
    """Only exact registered result/handoff/scope matches can acknowledge delivery."""
    index, _ = stable_json(base / 'investigations/index.json', helper)
    queue, _ = stable_json(base / 'eva-first-investigation-queue.json', helper)
    rows = {r['identity']: r for r in queue['items']}
    found = {}
    for item in index['packages']:
        path = base / item['record']
        record, binding = stable_json(path, helper)
        if binding['sha256'] != item['sha256'] or record['identities'] != item['identities']:
            raise ValueError('Changed registration record: ' + str(path))
        if any(record.get(k) is not False for k in ('reviewed', 'accepted', 'certified')):
            raise ValueError('Registration decision requires explicit reconciliation')
        local_handoff = base.parents[2] / record['local_handoff']
        if helper.bound(local_handoff)['sha256'] != record['handoff']['sha256']:
            raise ValueError('Changed registered handoff copy: ' + str(local_handoff))
        for identity in item['identities']:
            row = rows[identity]
            primary = row.get('review_record') == item['record'] and row.get('review_record_sha256') == item['sha256']
            supplement = any(x['record'] == item['record'] and x['sha256'] == item['sha256']
                             for x in row.get('historical_investigation_supplements', []))
            if not primary and not supplement:
                raise ValueError('Missing central queue binding: ' + identity)
        key = (record['result']['sha256'], record['handoff']['sha256'], tuple(sorted(record['identities'])))
        if key in found:
            raise ValueError('Ambiguous duplicate registration')
        found[key] = binding
    return found


def sync(root, queue, helper, reservation_name='continuous-dispatch-20261230.json'):
    base = root / 'proof/frama-c/codebase'
    snapshots = queue.path.parent / (queue.path.name + '.snapshots')

    def apply(action, payload):
        request = {'actor': 'coordinator', 'action': action, 'payload': payload}
        request['op_id'] = 'cyclonetcp:' + hashlib.sha256(helper.encoded(request).encode()).hexdigest()
        return queue.apply(request)

    apply('init', {'campaign': str(root.resolve()) + ':' + reservation_name, 'dispatch': 'external'})
    reservation, reservation_ref = stable_json(base / reservation_name, helper)
    registration = registration_receipts(base, helper)
    delivered = 0
    for lane, config in reservation['lanes'].items():
        apply('reserve', {'lane': lane, 'identities': config['reserved_identities']})
        path = base / config['state_file']
        state, source = stable_json(path, helper)
        snapshot = frozen_json(snapshots, {'source': source, 'state': state}, helper)
        apply('observe', {'lane': lane, 'source': snapshot,
                          'summary': {'origin': source, 'reservation': reservation_ref,
                                      **{k: state.get(k) for k in ('status', 'active_pool', 'phase', 'next_pools', 'updated_utc', 'updated_at')},
                                      'completed_count': len(state['completed'])}})
        for entry in state['completed']:
            artifacts = {k: artifact(entry, k, helper) for k in ('result', 'handoff')}
            artifacts['completion_record'] = frozen_json(snapshots, entry, helper)
            # Bind declared auxiliary receipts too; do not recursively read huge raw manifests.
            for name, value in entry.items():
                if name in ('result', 'handoff', 'evidence') or not isinstance(value, str):
                    continue
                if name in ('seal', 'manifest', 'supplemental_postcheck', 'postpublication_failure') or name + '_sha256' in entry:
                    artifacts[name] = artifact(entry, name, helper)
            submission = lane + ':' + artifacts['result']['sha256']
            apply('ingest', {'id': submission, 'lane': lane, 'identities': entry['identities'], 'artifacts': artifacts})
            delivered += 1
            key = (artifacts['result']['sha256'], artifacts['handoff']['sha256'], tuple(sorted(entry['identities'])))
            if key in registration:
                apply('register', {'id': submission, 'receipt': registration[key]})
    result = helper.status(queue.snapshot())
    result['deliveries_seen_this_sync'] = delivered
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    root = Path(__file__).resolve().parents[4]
    parser.add_argument('--root', type=Path, default=root)
    parser.add_argument('--skill-root', type=Path, default=root.parent / 'LEANin')
    parser.add_argument('--db', type=Path, required=True, help='Local external state file; keep outside Git')
    parser.add_argument('--reservation', default='continuous-dispatch-20261230.json')
    parser.add_argument('command', choices=('sync', 'status', 'verify'))
    args = parser.parse_args()
    helper = load_helper(args.skill_root)
    queue = helper.Queue(args.db)
    try:
        if args.command == 'sync':
            result = sync(args.root, queue, helper, args.reservation)
        elif args.command == 'verify':
            result = queue.verify()
        else:
            result = helper.status(queue.snapshot())
        print(json.dumps(result, indent=2, sort_keys=True))
    except (ValueError, KeyError, OSError, helper.sqlite3.Error) as exc:
        parser.exit(2, f'coordination adapter: {exc}\n')


if __name__ == '__main__':
    main()
