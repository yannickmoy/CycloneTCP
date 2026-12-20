#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-2.0-or-later
"""Retry all unresolved inventory IDs and keep contract/context coverage separate."""
import argparse
import collections
import concurrent.futures
import json
import os
from pathlib import Path
import shlex
import subprocess
import sys

import verify_codebase as driver

HERE = Path(__file__).resolve().parent
ROOT = driver.ROOT
POLICY = {'string_model': 'local-no-non-escaping',
          'eva_before_wp': True, 'eva_seconds': 5, 'context_wp_seconds': 8,
          'wp_reviewed_seconds': 30, 'wp_diagnostic_seconds': 8,
          'solver_seconds': 5, 'solver_jobs': 1, 'maximum_concurrent_functions': 2,
          'address_space_limit_mib_per_process': 1536,
          'eva_context_depth': 1, 'eva_context_width': 1}

def validate_resume(previous, selected, hashes):
    if previous['selected'] != selected:
        raise ValueError('Resume selection differs')
    if previous['sha256'] != hashes:
        raise ValueError('Frozen production/proof inputs changed since paused run')
    if previous['policy'] != POLICY:
        raise ValueError('Resume proof settings differ')


def read(path):
    return json.loads(path.read_text())


def baseline(inventory):
    coverage = read(HERE / 'replay-assertions-coverage.json')
    previous = read(HERE / 'replay-assertions-results.json')
    ids = {f['id'] for f in inventory['functions']}
    if ids != {f['id'] for f in coverage['functions']}:
        raise ValueError('Inventory changed; baseline reconciliation required')
    # Verify production inputs before carrying forward earlier certificates.
    prefix = 'ipv6/ipv6_misc.c'
    for file in inventory['sources']:
        if file != prefix and driver.digest(ROOT / file) != previous['sha256'][file]:
            raise ValueError('Previously recorded production input changed: ' + file)
    local = read(HERE / 'local-string-prefix-assertions-results.json')
    if driver.digest(ROOT / prefix) != local['replay_inputs_sha256'][prefix]:
        raise ValueError('Prefix proof source changed')
    known, harnesses = {}, []
    for row in coverage['functions']:
        if row['status'] != 'proved' and 'additional_proof' not in row:
            continue
        old = previous['core_current_replay']['results'].get(row['name'], {}) if row['file'].startswith('core/') else {}
        if old.get('engine') == 'Eva':
            harnesses.append(row['id'])
        else:
            known[row['id']] = {'status': 'carried_full_contract_proof',
                                 'record': 'replay-assertions-results.json',
                                 'profile': row.get('additional_proof', {}).get('profile', 'IPv4/IPv6')}
    known['ipv6/ipv6_misc.c:ipv6CompPrefix:1'] = {
        'status': 'carried_full_contract_proof', 'record': 'local-string-prefix-assertions-results.json',
        'profile': 'IPv4/IPv6, local string model'}
    return known, harnesses


def aggregate(out):
    manifest = read(out / 'manifest.json')
    results = dict(manifest.get('resumed_results', {}))
    for phase in ('ip', 'core', 'other'):
        summary = read(out / phase / 'summary.json')
        for key, result in summary['results'].items():
            identity = key if phase != 'core' else result['file'] + ':' + key + ':1'
            if identity in results:
                raise ValueError('Duplicate resumed/new identity: ' + identity)
            results[identity] = dict(result, phase=phase)
    expected = set(manifest['selected'])
    if set(results) != expected:
        raise ValueError('Missing or unexpected retry result IDs')
    new = {key for key, value in results.items() if value['status'] == 'proved'}
    context = {key for key, value in results.items()
               if value.get('context_proof', {}).get('status') == 'context_proved'}
    full = set(manifest['carried_proofs']) | new
    counts = dict(collections.Counter(r['status'] for r in results.values()))
    result = {
        'inventory_count': manifest['inventory_count'], 'retried_count': len(results),
        'carried_full_contract_count': len(manifest['carried_proofs']),
        'new_full_contract_count': len(new), 'full_contract_count': len(full),
        'not_fully_proved_count': manifest['inventory_count'] - len(full),
        'additional_generated_context_count': len(context - full),
        'not_closed_even_in_generated_context': manifest['inventory_count'] - len(full | context),
        'previous_harness_only_ids_retried': manifest['previous_harness_only'],
        'status_counts': counts,
        'eva_status_counts': dict(collections.Counter(
            eva['status'] for r in results.values() for eva in
            ([r['eva']] if r.get('eva', {}).get('scope') else r.get('eva', {}).values()))),
        'context_status_counts': dict(collections.Counter(
            r.get('context_proof', {}).get('status', 'not_required_or_unavailable') for r in results.values())),
        'new_full_contract_ids': sorted(new), 'additional_generated_context_ids': sorted(context - full),
        'results': results, 'carried_proofs': manifest['carried_proofs'],
        'scope': 'Independent full-contract WP and separately counted generated-entry Eva/WP; profiles are not composed',
        'manifest_sha256': driver.digest(out / 'manifest.json'),
        'phase_summary_sha256': {phase: driver.digest(out / phase / 'summary.json') for phase in ('ip', 'core', 'other')},
    }
    (out / 'assessment.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({key: value for key, value in result.items()
                      if key.endswith('_count') or key.endswith('_counts')}, indent=2), flush=True)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path, default=HERE / 'out-eva-local-unresolved')
    parser.add_argument('--aggregate-only', action='store_true')
    parser.add_argument('--resume-from', type=Path, help='reuse completed attempts with identical production inputs/settings')
    args = parser.parse_args()
    out = args.out.resolve()
    if args.aggregate_only:
        aggregate(out); return
    out.mkdir(parents=True, exist_ok=False)
    inventory = driver.invmod.source_inventory()
    known, harnesses = baseline(inventory)
    selected = [f for f in inventory['functions'] if f['id'] not in known]
    hashes = driver.source_hashes(inventory)
    resumed = {}
    resume_evidence = {}
    if args.resume_from:
        prior = args.resume_from.resolve()
        old = read(prior / 'manifest.json')
        validate_resume(old, [f['id'] for f in selected], hashes)
        resumed.update(old.get('resumed_results', {}))
        if not set(resumed).issubset({f['id'] for f in selected}):
            raise ValueError('Unknown transitive resumed function')
        resume_evidence.update(old.get('resume_evidence_sha256', {}))
        for path, digest in resume_evidence.items():
            if driver.digest(Path(path)) != digest:
                raise ValueError('Transitive resumed evidence changed: ' + path)
        for phase in ('ip', 'core', 'other'):
            records = (prior / phase).glob('*/result.json') if phase == 'core' else (prior / phase).glob('*/*/result.json')
            for path in records:
                value = read(path)
                name = path.parent.name
                matches = [f for f in selected if f['name'] == name and
                           (f['file'] == value['file'] if phase == 'core' else
                            f['file'].replace('/', '__') == path.parent.parent.name)]
                if not matches: raise ValueError('Unknown resumed function: ' + str(path))
                for function in matches:
                    if function['id'] in resumed:
                        raise ValueError('Duplicate resumed function: ' + function['id'])
                    resumed[function['id']] = dict(value, phase=phase, resumed_record=str(path))
                resume_evidence[str(path)] = driver.digest(path)
        resume_evidence[str(prior / 'manifest.json')] = driver.digest(prior / 'manifest.json')
    manifest = {'inventory_count': len(inventory['functions']), 'carried_proofs': known,
                'selected': [f['id'] for f in selected], 'previous_harness_only': harnesses,
                'sha256': hashes, 'policy': POLICY}
    manifest.update(resumed_results=resumed, resume_evidence_sha256=resume_evidence)
    (out / 'manifest.json').write_text(json.dumps(manifest, indent=2) + '\n')
    pending = [f for f in selected if f['id'] not in resumed]
    phases = {
        'ip': [f for f in pending if f['file'].split('/')[0] in ('ipv4', 'ipv6')],
        'core': [f for f in pending if f['file'].startswith('core/')],
        'other': [f for f in pending if f['file'].split('/')[0] not in ('ipv4', 'ipv6', 'core')],
    }
    common = ['--string-model', 'local-no-non-escaping', '--eva-before-wp',
              '--eva-timeout', '5', '--context-wp-timeout', '8', '--timeout', '5',
              '--wall-timeout', '30', '--prover-jobs', '1']
    commands = {}
    for phase, functions in phases.items():
        selection = out / (phase + '-selection.json')
        selection.write_text(json.dumps([f['id'] for f in functions], indent=2) + '\n')
        if phase == 'core':
            command = [sys.executable, str(HERE.parent / 'core/verify_core.py'), '--retry-all',
                       '--functions', *[f['name'] for f in functions], '--jobs', '1']
        else:
            command = [sys.executable, str(HERE / 'verify_codebase.py'), '--all-codebase',
                       '--selection-file', str(selection), '--individual',
                       '--diagnostic-wall-timeout', '8', '--jobs', '2' if phase == 'other' else '1']
        commands[phase] = command + common + ['--out', str(out / phase)]
        (out / (phase + '-command.txt')).write_text(shlex.join(commands[phase]) + '\n')
    def run(phase):
        print('Starting ' + phase + ': ' + str(len(phases[phase])) + ' functions', flush=True)
        with (out / (phase + '.log')).open('w') as stream:
            status = subprocess.run(commands[phase], cwd=ROOT, stdout=stream, stderr=subprocess.STDOUT).returncode
        if status not in (0, 1) or not (out / phase / 'summary.json').exists():
            raise RuntimeError('Incomplete runner execution: ' + phase + '; see its log')
        print('Completed ' + phase, flush=True)
    with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
        pending = [pool.submit(run, phase) for phase in ('ip', 'core')]
        for future in pending: future.result()
    run('other')
    driver.check_hashes(ROOT, hashes)
    for path, digest in resume_evidence.items():
        if driver.digest(Path(path)) != digest: raise ValueError('Resumed evidence changed: ' + path)
    aggregate(out)


if __name__ == '__main__':
    main()
