#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-2.0-or-later
"""Replay a context-scoped Eva/WP experiment, NOT a full-contract certificate."""
import argparse
import csv
import json
import os
from pathlib import Path
import shlex

import verify_codebase as driver

HERE = Path(__file__).resolve().parent
ROOT = driver.ROOT
TARGET = 'ipv6CompPrefix'


def rows(path, function, kind=None):
    with path.open() as stream:
        return [r for r in csv.DictReader(stream, delimiter='\t')
                if r['function'] == function and
                (kind is None or r['property kind'] == kind)]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path, default=HERE / 'out-eva-wp-prefix')
    args = parser.parse_args()
    out = args.out.resolve()
    out.mkdir(parents=True, exist_ok=False)  # Never overwrite earlier evidence.
    env = os.environ.copy()
    env['PATH'] = os.pathsep.join([str(ROOT.parent / '.proof-tools/bin'),
                                  str(Path.home() / '.opam/default/bin'), env['PATH']])
    verify = driver.verify
    common = ROOT.parent / 'Common'
    verify.check_source(common)
    common_hashes = verify.common_snapshot(common)
    hashes = driver.source_hashes(driver.invmod.source_inventory())
    versions = {name: verify.output([name, flag], env=env).splitlines()[0]
                for name, flag in [('frama-c', '-version'), ('gcc', '-dumpfullversion'),
                                   ('why3', '--version'), ('alt-ergo', '--version'),
                                   ('z3', '-version'), ('cvc5', '--version')]}
    if versions['frama-c'] != '33.0 (Arsenic)':
        raise ValueError('This experiment requires Frama-C 33.0 (Arsenic)')
    why3 = out / 'why3.conf'
    why3.write_text('[main]\nmagic = 14\n')
    with (out / 'prover-detection.log').open('w') as stream:
        verify.run(['why3', 'config', 'detect', '-C', str(why3)], env=env, stdout=stream)
    config = out / 'config'
    config.mkdir()
    (config / 'net_config.h').write_text('#include "' + str(HERE / 'config/net_config.h') + '"\n')
    cpp = shlex.join(['-D__GNUC__=' + versions['gcc'].split('.')[0],
                     '-U__linux__', '-U__FreeBSD__', '-I' + str(common), '-I.',
                     '-I' + str(ROOT / 'ipv6'), '-I' + str(config),
                     '-Iproof/frama-c/config', '-include', str(common / 'error.h'),
                     '-include', 'strings.h'])
    base = ['frama-c', '-machdep', 'x86_64', '-cpp-extra-args=' + cpp,
            'ipv6/ipv6_misc.c', str(HERE / 'eva_prefix_harness.c')]

    def run(folder, name, command):
        (folder / (name + '-command.txt')).write_text(shlex.join(command) + '\n')
        code, _, timeout = driver.gates.run_proof_process(
            command, ROOT, env, folder / (name + '.log'), 90)
        if code or timeout:
            raise RuntimeError(f'{name} failed: exit={code}, timeout={timeout}; see {folder}')

    for label, entry in [('ordinary', 'evaPrefixEntry'), ('escaped', 'evaPrefixEscaped')]:
        folder = out / label
        folder.mkdir()
        run(folder, 'eva', base + [
            '-main', entry, '-lib-entry', '-then', '-warn-invalid-pointer',
            '-rte', '-rte-select', TARGET, '-rte-initialized', TARGET,
            '-then', '-no-rte', '-eva', '-eva-precision', '4',
            '-eva-no-skip-stdlib-specs', '-eva-no-remove-redundant-alarms',
            '-then', '-report', '-report-csv', str(folder / 'eva.csv'),
            '-save', str(folder / 'eva.sav')])
        if label == 'ordinary':
            # Separate process: preserve Eva's statuses and genuine before/after reports.
            # Explicit SMT portfolio: saved projects do not restore named WP strategies.
            run(folder, 'wp', [
                'frama-c', '-load', str(folder / 'eva.sav'), '-no-eva',
                '-wp-why3-config', str(why3), '-wp', '-wp-fct', TARGET,
                '-wp-model', 'Bytes', '-wp-no-init-const', '-wp-no-init-summarize-array',
                '-wp-literals', '-wp-split', '-wp-no-pruning', '-wp-cache', 'none',
                '-wp-par', '2', '-wp-timeout', '15', '-wp-script', 'dry',
                '-wp-prover', 'qed,alt-ergo,z3,cvc5',
                '-wp-session', str(folder / 'session'), '-wp-print',
                '-wp-report-json', str(folder / 'wp.json'), '-then', '-report',
                '-report-csv', str(folder / 'combined.csv'),
                '-save', str(folder / 'combined.sav')])

    positive = rows(out / 'ordinary/eva.csv', TARGET, 'precondition of memcmp')
    negative = rows(out / 'escaped/eva.csv', TARGET, 'precondition of memcmp')
    entry_checks = rows(out / 'escaped/eva.csv', 'evaPrefixEscaped',
                        'precondition of ipv6CompPrefix')
    goals = json.loads((out / 'ordinary/wp.json').read_text())
    combined = rows(out / 'ordinary/combined.csv', TARGET)

    def dangling(properties):
        return {r['property']: r['status'] for r in properties
                if r['property'].startswith('danglingness:')}

    checks = {
        'eva_both_non_escaping_valid': dangling(positive) == {
            'danglingness: s1: non_escaping(s1, n)': 'Valid',
            'danglingness: s2: non_escaping(s2, n)': 'Valid'},
        'eva_all_six_memcmp_preconditions_valid':
            len(positive) == 6 and all(r['status'] == 'Valid' for r in positive),
        'wp_nonempty_all_goals_valid': bool(goals) and all(
            g['function'] == TARGET and g['passed'] and g['verdict'] == 'valid' for g in goals),
        'combined_target_all_valid': bool(combined) and all(r['status'] == 'Valid' for r in combined),
        'control_target_entry_preconditions_valid':
            len(entry_checks) == 2 and all(r['status'] == 'Valid' for r in entry_checks),
        'control_rejects_dangling_first_argument': dangling(negative) == {
            'danglingness: s1: non_escaping(s1, n)': 'Invalid or unreachable',
            'danglingness: s2: non_escaping(s2, n)': 'Valid'} and
            "precondition 'danglingness,s1' got status invalid" in
            (out / 'escaped/eva.log').read_text(),
    }
    driver.check_hashes(ROOT, hashes)
    if verify.common_snapshot(common) != common_hashes:
        raise ValueError('Common changed during analysis')
    result = {
        'scope': 'Diagnostic: Eva-generated ordinary-byte entry context only',
        'full_contract_certificate': False,
        'checks': checks, 'tools': versions,
        'wp_goals': len(goals),
        'eva_memcmp_preconditions': positive,
        'negative_memcmp_preconditions': negative,
        'negative_entry_preconditions': entry_checks,
        'warnings': driver.blocking_warnings((out / 'ordinary/wp.log').read_text()),
        'source_sha256': hashes, 'common_sha256': common_hashes,
        'artifact_sha256': {str(p.relative_to(out)): driver.digest(p)
                            for p in sorted(out.rglob('*')) if p.is_file()},
    }
    (out / 'result.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({'scope': result['scope'], 'checks': checks,
                      'wp_goals': len(goals), 'result': str(out / 'result.json')}, indent=2))
    if not all(checks.values()):
        raise SystemExit(1)


if __name__ == '__main__':
    main()
