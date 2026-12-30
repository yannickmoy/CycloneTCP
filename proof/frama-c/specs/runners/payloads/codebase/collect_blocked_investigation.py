#!/usr/bin/env python3
"""Collect the explicitly reviewed blocked-case pilots; never promote the family screen."""
import collections
import json
from pathlib import Path
import time

import checkpoints

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
OUT = HERE / 'out-blocked-investigation'


def checked_summary(folder):
    summary = json.loads((folder / 'summary.json').read_text())
    if summary['run_inputs_sha256'] != checkpoints.digest(folder / 'run-inputs.json'):
        raise ValueError('Summary/input manifest mismatch: ' + str(folder))
    for path in (folder / 'checkpoints').glob('*.json'):
        checkpoint = json.loads(path.read_text())
        if checkpoint['manifest_sha256'] != summary['run_inputs_sha256']:
            raise ValueError('Checkpoint/input mismatch')
        for name, digest in checkpoint['evidence_sha256'].items():
            if checkpoints.digest(folder / name) != digest:
                raise ValueError('Changed evidence: ' + name)
    return summary


def main():
    final_directory = OUT / 'final-contexts'
    final = checked_summary(final_directory)
    screen = checked_summary(OUT / 'family-qed')
    selection = json.loads((HERE / 'blocked-final-selection.json').read_text())
    if set(selection) != set(final['results']):
        raise ValueError('Incomplete final selection')
    # This collection binds current reviewed inputs, not merely historical green counters.
    for name, digest in final['sha256'].items():
        if checkpoints.digest(ROOT / name) != digest:
            raise ValueError('Reviewed inputs changed: ' + name)
    original = json.loads((HERE / 'blocked-investigation-index.json').read_text())
    blocked = {r['identity'] for r in original['items']}
    hooks = set(json.loads((HERE / 'blocked-hook-selection.json').read_text()))
    reviewed = {}
    for identity, result in final['results'].items():
        combined = result.get('context_proof', {})
        if combined.get('status') not in {'context_proved', 'external_model_context_conditional'}:
            raise ValueError('Pilot still requires review: ' + identity)
        if combined.get('unproved_target_properties') or combined.get('unproved_goals'):
            raise ValueError('Unproved target properties: ' + identity)
        if any(r['status'] != 'Valid' for r in combined.get('wrapper_call_preconditions', [])):
            raise ValueError('Unproved harness call: ' + identity)
        conditional = bool(result.get('assumed_external_contracts'))
        independent = result['status'] in {'proved', 'external_model_conditional'}
        if conditional:
            stage = 'reviewed_conditional_independent_and_context' if independent else 'reviewed_conditional_context'
        else:
            stage = 'reviewed_independent_and_context' if independent else 'reviewed_context'
        category = ('empty_default_hook' if identity in hooks else
                    'actual_empty_loopback_callback' if identity.startswith('drivers/loopback/') else
                    'assumed_spi_callback_model' if conditional else
                    'actual_loopback_dispatch_context' if result['name'] == 'nicTick' else
                    'ordinary_nonempty_body')
        reviewed[identity] = {'stage': stage, 'category': category,
                              'originally_blocked': identity in blocked,
                              'result': result,
                              'evidence_directory': str(final_directory / result['file'].replace('/', '__') / result['name'])}
    helper_folder = OUT / 'common-final'
    helper = json.loads((helper_folder / 'result.json').read_text())
    if helper['status'] != 'proved':
        raise ValueError('Common helper verification incomplete')
    for name, digest in helper['evidence_sha256'].items():
        if checkpoints.digest(helper_folder / name) != digest:
            raise ValueError('Changed helper evidence: ' + name)
    for name, digest in helper['input_sha256'].items():
        if checkpoints.digest(Path(name)) != digest:
            raise ValueError('Changed helper input: ' + name)
    screen_results = screen['results']
    record = {
        'scope': 'Source-bound review of selected pilots from the 595 blocked cases; the family screen is diagnostic only.',
        'original_blocked': len(blocked),
        'reviewed_from_blocked': len(blocked & reviewed.keys()),
        'remaining_from_original_blocked': len(blocked - reviewed.keys()),
        'reviewed_stage_counts': dict(collections.Counter(r['stage'] for r in reviewed.values())),
        'reviewed_categories': dict(collections.Counter(r['category'] for r in reviewed.values())),
        'final_summary_sha256': checkpoints.digest(final_directory / 'summary.json'),
        'final_run_inputs_sha256': final['run_inputs_sha256'],
        'final_tools': final['tools'], 'final_source_sha256': final['sha256'],
        'screen': {'functions': len(screen_results), 'actual_provers': 'qed',
                   'legacy_summary_provers_field': 'Names the configured portfolio; saved commands and diagnostic_qed setting establish Qed-only execution.',
                   'status_counts': screen['status_counts'],
                   'complete_goal_reports': sum('goals' in r for r in screen_results.values()),
                   'complete_reports_without_blocking_warnings': sum(r['exit_code'] == 0 and 'goals' in r and not r.get('warnings') for r in screen_results.values()),
                   'warnings': dict(collections.Counter(w for r in screen_results.values() for w in r.get('warnings', []))),
                   'summary_sha256': checkpoints.digest(OUT / 'family-qed/summary.json'),
                   'run_inputs_sha256': screen['run_inputs_sha256']},
        'common_helpers': helper, 'reviewed': reviewed,
        'not_completed': ['ipv6StringToAddr: string/suffix and initialized-word relations remain unresolved; stronger Eva unrolling did not improve the result.',
                          'socketBind: isolated candidate contracts leave aggregate initialization/validity goals; candidate changes were not applied to production.',
                          'Other callback backends and board-enabled GPIO initialization remain outside the selected pilot proofs.'],
    }
    destination = HERE / 'blocked-investigation-results.json'
    checkpoints.atomic_json(destination, record)
    queue_path = HERE / 'eva-first-investigation-queue.json'
    queue = json.loads(queue_path.read_text())
    for item in queue['items']:
        identity = item['identity']
        if identity not in reviewed or item.get('reviewed'):
            continue
        result = reviewed[identity]['result']
        item.update(stage=reviewed[identity]['stage'], reviewed=True,
                    review_record=destination.name, review_record_sha256=checkpoints.digest(destination),
                    followup_independent_status=result['status'],
                    followup_combined_status=result['context_proof']['status'])
    queue['stage_counts'] = dict(collections.Counter(item['stage'] for item in queue['items']))
    queue['updated_unix'] = time.time()
    checkpoints.atomic_json(queue_path, queue)
    print(json.dumps({key: record[key] for key in ['original_blocked', 'reviewed_from_blocked',
                      'remaining_from_original_blocked', 'reviewed_stage_counts', 'reviewed_categories']}))


if __name__ == '__main__':
    main()
