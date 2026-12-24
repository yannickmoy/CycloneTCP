#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-2.0-or-later
"""Prepare per-function review work from a completed sweep; never accept proofs.

Every selected identity is retained. Combined successes need scope/callee review;
all other results, including exclusions and build failures, need investigation.
The generated queue deliberately has no automatic 'reviewed' disposition.
"""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path

from completion_progress import snapshot


def build_queue(run, selection):
    report = snapshot(run, selection)
    if report['phase'] != 'completed_integrity_checked_runner_summary':
        raise ValueError('A completed sweep summary is required; partial results are not review completion')
    summary = json.loads((run / 'summary.json').read_text())
    inputs_hash = hashlib.sha256((run / 'run-inputs.json').read_bytes()).hexdigest()
    if summary.get('run_inputs_sha256') != inputs_hash:
        raise ValueError('Summary does not match the saved run inputs')
    items = []
    for identity in selection:
        result = report['results'][identity]
        source, function, occurrence = identity.rsplit(':', 2)
        combined = result.get('context_proof', {}).get('status')
        items.append({
            'identity': identity, 'source': source, 'function': function,
            'occurrence': int(occurrence),
            'stage': 'scope_and_callee_review' if combined == 'context_proved' else 'investigate',
            'reviewed': False, 'review_record': None,
            'runner_status': result['status'], 'combined_status': combined,
            'eva_gate_reasons': result.get('eva_gate_reasons', []),
            'evidence_directory': str(run / source.replace('/', '__') / function),
        })
    return {
        'schema_version': 1,
        'scope': 'Review work queue, not proof acceptance or a claim of manual investigation',
        'run_directory': str(run.resolve()),
        'summary_sha256': report['summary_sha256'],
        'run_inputs_sha256': inputs_hash,
        'selected_count': len(selection),
        'stage_counts': dict(Counter(item['stage'] for item in items)),
        'items': items,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--run', type=Path, required=True)
    parser.add_argument('--selection', type=Path, required=True)
    parser.add_argument('--out', type=Path, required=True, help='New queue file; existing review work is never overwritten')
    args = parser.parse_args()
    selection = json.loads(args.selection.read_text())
    if not isinstance(selection, list) or len(selection) != len(set(selection)):
        raise ValueError('Selection must be a unique list of function IDs')
    result = build_queue(args.run, selection)
    with args.out.open('x') as stream:
        json.dump(result, stream, indent=2)
        stream.write('\n')
    print(json.dumps({key: value for key, value in result.items() if key != 'items'}))


if __name__ == '__main__':
    main()
