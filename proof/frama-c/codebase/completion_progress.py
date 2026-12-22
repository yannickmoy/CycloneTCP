#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-2.0-or-later
"""Report a running completion sweep without promoting partial diagnostics."""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import time


def snapshot(run, selection):
    final = run / 'summary.json'
    expected = set(selection)
    if final.exists():
        raw = final.read_bytes()
        report = json.loads(raw)
        if set(report['results']) != expected or report['selected_count'] != len(expected):
            raise ValueError('Final summary does not match the requested selection')
        if dict(Counter(r['status'] for r in report['results'].values())) != report['status_counts']:
            raise ValueError('Final summary status counts do not match its results')
        return {'phase': 'completed_integrity_checked_runner_summary',
                'scope': 'Raw runner outcomes; callee closure and context scope still require review before cumulative acceptance.',
                'selected_count': len(expected), 'recorded_count': len(expected),
                'summary_sha256': hashlib.sha256(raw).hexdigest(),
                'status_counts': report['status_counts'],
                'context_candidate_count': sum(r.get('context_proof', {}).get('status') == 'context_proved' for r in report['results'].values()),
                'results': report['results']}
    profiles = {}
    for path in run.glob('*/profile.json'):
        try:
            profile = json.loads(path.read_text())
        except json.JSONDecodeError:
            continue
        profiles[profile['file']] = profile
    results = {}
    for identity in selection:
        file, name, _ = identity.rsplit(':', 2)
        folder = run / file.replace('/', '__')
        result = folder / name / 'result.json'
        if result.exists():
            try:
                results[identity] = json.loads(result.read_text())
            except json.JSONDecodeError:
                pass  # The writer may be between open() and its final write.
        elif file in profiles and profiles[file]['status'] != 'parsed':
            results[identity] = {'status': profiles[file]['status'],
                                 'reason': 'Unit prerequisite failed; see native/parse logs.'}
        elif file in profiles and name not in profiles[file].get('present', []):
            results[identity] = {'status': 'configuration_excluded'}
    return {'phase': 'partial_diagnostics_not_certificates',
            'scope': 'No completed frozen-input check yet. Do not count these as accepted proofs.',
            'selected_count': len(expected), 'recorded_count': len(results),
            'status_counts': dict(Counter(r['status'] for r in results.values())),
            'context_candidate_count': sum(r.get('context_proof', {}).get('status') == 'context_proved' for r in results.values()),
            'results': results}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--run', type=Path, required=True)
    parser.add_argument('--selection', type=Path, required=True)
    parser.add_argument('--json', type=Path)
    parser.add_argument('--watch-pid', type=int, help='Watch the already-running runner; never launch or stop it')
    parser.add_argument('--completed-record', type=Path, help='Copy the final runner summary only once complete')
    args = parser.parse_args()
    selection = json.loads(args.selection.read_text())
    if not isinstance(selection, list) or len(selection) != len(set(selection)):
        raise ValueError('Selection must be a unique list of function IDs')
    while True:
        result = snapshot(args.run, selection)
        alive = args.watch_pid is not None and Path('/proc', str(args.watch_pid)).exists()
        if args.watch_pid is not None and not alive and result['phase'].startswith('partial'):
            result['phase'] = 'runner_ended_without_final_summary'
        result['run_directory'] = str(args.run.resolve())
        if args.json:
            temporary = args.json.with_suffix('.tmp')
            temporary.write_text(json.dumps(result, indent=2) + '\n')
            temporary.replace(args.json)
        print(json.dumps({k:v for k,v in result.items() if k != 'results'}), flush=True)
        if result['phase'].startswith('completed'):
            if args.completed_record:
                raw = (args.run/'summary.json').read_bytes()
                if hashlib.sha256(raw).hexdigest() != result['summary_sha256']:
                    raise ValueError('Final summary changed during collection')
                temporary = args.completed_record.with_suffix('.tmp')
                temporary.write_bytes(raw)
                temporary.replace(args.completed_record)
            break
        if not alive:
            break
        time.sleep(30)


if __name__ == '__main__':
    main()
