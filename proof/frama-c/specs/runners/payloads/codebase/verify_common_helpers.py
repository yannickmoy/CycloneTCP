#!/usr/bin/env python3
"""Verify actual pinned Common leaf bodies and their no-RTOS dependency contracts."""
import argparse
import csv
import hashlib
import json
import os
from pathlib import Path
import re
import shlex
import subprocess
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(HERE.parent))
import proof_policy as policy
import verify

FUNCTIONS = ['swapInt16', 'swapInt32', 'osSetEvent', 'osAcquireMutex',
             'osReleaseMutex', 'osSuspendAllTasks', 'osResumeAllTasks']
# The unsigned swaps use constant, in-range shifts and generate no RTE guards.
# The four mutex/scheduler functions are empty in the selected backend.
NO_DIRECT_RTE = set(FUNCTIONS) - {'osSetEvent'}


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path, required=True)
    args = parser.parse_args()
    out = args.out.resolve()
    out.mkdir(parents=True, exist_ok=False)
    common = ROOT.parent / 'Common'
    verify.check_source(common)
    common_inputs = verify.common_snapshot(common)
    header = ROOT / 'proof/frama-c/models/common_helpers.h'
    context = HERE / 'contexts/common_helpers.c'
    inputs = [header, context, Path(__file__).resolve(), HERE.parent / 'proof_policy.py']
    inputs += sorted((HERE.parent / 'config').glob('*.h'))
    hashes = {str(p): digest(p) for p in inputs}
    env = os.environ.copy()
    env['PATH'] = str(ROOT.parent / '.proof-tools/bin') + ':' + str(Path.home() / '.opam/default/bin') + ':' + env['PATH']
    config = out / 'why3.conf'
    config.write_text('[main]\nmagic = 14\n')
    with (out / 'prover-detection.log').open('w') as stream:
        subprocess.run(['why3', 'config', 'detect', '-C', str(config)], env=env,
                       stdout=stream, stderr=subprocess.STDOUT, check=True)
    versions = {name: subprocess.check_output([name, flag], env=env, text=True).strip()
                for name, flag in [('frama-c', '-version'), ('why3', '--version'),
                                   ('alt-ergo', '--version'), ('z3', '--version'), ('cvc5', '--version')]}
    gcc = subprocess.check_output(['gcc', '-dumpversion'], env=env, text=True).strip().split('.')[0]
    flags = ['-D__GNUC__=' + gcc, '-U__linux__', '-U__FreeBSD__', '-I' + str(common), '-I.',
             '-Iproof/frama-c/config', '-Iconfig', '-include', str(header)]
    base = ['frama-c', '-wp-why3-config', str(config), '-machdep', 'x86_64',
            '-cpp-extra-args=' + shlex.join(flags), str(common / 'cpu_endian.c'),
            str(common / 'os_port_none.c')]
    names = ','.join(FUNCTIONS)
    wp = base + ['-then', '-wp', '-wp-rte', '-wp-fct', names,
                 '-rte-initialized', names, '-warn-invalid-pointer',
                 '-wp-prover', 'qed,alt-ergo,z3,cvc5', '-wp-timeout', '5',
                 '-wp-report-json', str(out / 'report.json'), '-wp-session', str(out / 'session')]
    eva = base + [str(context), '-main', 'proofCommonHelpersEntry', '-no-lib-entry',
                  '-then', '-rte', '-rte-select', names, '-rte-initialized', names,
                  '-then', '-no-rte', '-eva', '-eva-precision', '4',
                  '-from-verify-assigns', '-show-indirect-deps', '-then', '-report',
                  '-report-csv', str(out / 'properties.csv'), '-save', str(out / 'eva.sav')]
    outcomes = {}
    # Eva/From first; independent WP uses a fresh process and source state.
    for label, command in [('eva', eva), ('wp', wp)]:
        command_file = out / ('command.txt' if label == 'wp' else 'eva-command.txt')
        command_file.write_text(shlex.join(command) + '\n')
        (out / (label + '-argv.json')).write_text(json.dumps(command, indent=2) + '\n')
        code, blocked, timeout = policy.run_process(command, ROOT, env, out / (label + '.log'), 60,
                                                    stop_on_model_warning=False)
        outcomes[label] = {'exit_code': code, 'timeout': timeout,
                           'warnings': policy.scan_log(out / (label + '.log'), policy.BLOCKING_WARNINGS)[0]}
    schedule = re.findall(r'\[wp\] (\d+) goals? scheduled', (out / 'wp.log').read_text())
    if len(schedule) != 1:
        raise ValueError('Missing unique helper proof schedule')
    counts, rte, failures = policy.check_wp_report(out / 'report.json', set(FUNCTIONS), NO_DIRECT_RTE, int(schedule[0]))
    rows = list(csv.DictReader((out / 'properties.csv').open(), delimiter='\t'))
    selected = [r for r in rows if r['function'] in FUNCTIONS or
                (r['function'] == 'proofCommonHelpersEntry' and r['property kind'].startswith('precondition of '))]
    pending = [r for r in selected if r['status'] != 'Valid']
    if hashes != {str(p): digest(p) for p in inputs}:
        raise ValueError('Helper inputs changed during verification')
    verify.check_common_snapshot(common, common_inputs)
    success = (not failures and not pending and all(not r['exit_code'] and not r['timeout'] and not r['warnings']
                                                  for r in outcomes.values()))
    record = {'scope': 'Actual pinned Common bodies, selected no-RTOS backend; empty mutex/scheduler bodies do not prove synchronization.',
              'status': 'proved' if success else 'unresolved', 'functions': FUNCTIONS,
              'tools': versions, 'input_sha256': hashes, 'common_sha256': common_inputs,
              'goals': counts, 'rte_goals': rte, 'unproved': failures,
              'reviewed_no_direct_rte': sorted(NO_DIRECT_RTE),
              'eva_from_properties': selected, 'pending': pending, 'attempts': outcomes,
              'why3_config_sha256': digest(config),
              'evidence_sha256': {p.name: digest(p) for p in out.iterdir() if p.is_file()}}
    (out / 'result.json').write_text(json.dumps(record, indent=2) + '\n')
    print(json.dumps({'status': record['status'], 'goals': counts, 'pending': pending}))
    return 0 if success else 1


if __name__ == '__main__':
    sys.exit(main())
