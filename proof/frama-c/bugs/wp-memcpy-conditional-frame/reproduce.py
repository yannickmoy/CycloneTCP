#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Reproduce a WP/Why3 failure following a conditional descriptor frame."""
import argparse
import datetime
import hashlib
import json
from pathlib import Path
import re
import shlex
import shutil
import subprocess

HERE = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--frama-c', default=shutil.which('frama-c') or 'frama-c')
parser.add_argument('--why3-config', type=Path)
parser.add_argument('--provers', default='alt-ergo,z3,cvc5')
parser.add_argument('--timeout', type=int, default=5)
parser.add_argument('--out', type=Path, default=HERE / 'out-reproduction')
parser.add_argument('--context', action='store_true', help='also run the closer parser-shaped reduction')
args = parser.parse_args()
out = args.out.resolve()
out.mkdir(parents=True, exist_ok=False)

def write_json(path, value):
    path.write_text(json.dumps(value, indent=2) + '\n')

def capture(command):
    return subprocess.check_output(command, text=True, timeout=30).strip()

share = Path(capture([args.frama_c, '-print-share-path']))
paths = {HERE / 'repro.c', HERE / 'context.c', Path(__file__).resolve()}
paths.update((share / 'libc').rglob('*.h'))
executable = shutil.which(args.frama_c)
if executable:
    paths.add(Path(executable).resolve())
if args.why3_config:
    paths.add(args.why3_config.resolve())

def hashes():
    return {str(p): hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(paths)}

before = hashes()
write_json(out / 'inputs-before.json', before)
environment = {
    'utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
    'frama_c': capture([args.frama_c, '-version']),
    'share': str(share), 'model': 'Bytes', 'machdep': 'x86_64',
    'provers': args.provers, 'prover_timeout_seconds': args.timeout,
}
write_json(out / 'environment.json', environment)
cases = [
    ('conditional', 'repro.c', [], 'reproduce,init_view'),
    ('direct', 'repro.c', ['DIRECT_FRAME'], 'reproduce,init_view'),
    ('negative', 'repro.c', ['DIRECT_FRAME', 'NEGATIVE_CONTROL'], 'reproduce,init_view'),
]
if args.context:
    cases += [
        ('context-conditional', 'context.c', [], 'reproduce,parse_view'),
        ('context-direct', 'context.c', ['DIRECT_FRAME'], 'reproduce,parse_view'),
    ]
results = {}
for name, source, defines, functions in cases:
    folder = out / name
    folder.mkdir()
    command = [args.frama_c, str(HERE / source), '-machdep', 'x86_64']
    if args.why3_config:
        command += ['-wp-why3-config', str(args.why3_config.resolve())]
    if defines:
        command += ['-cpp-extra-args=' + ' '.join('-D' + x for x in defines)]
    command += ['-then', '-wp', '-wp-fct', functions, '-wp-model', 'Bytes',
                '-wp-prover', args.provers, '-wp-timeout', str(args.timeout),
                '-wp-par', '2', '-wp-cache', 'none', '-wp-print',
                '-wp-report-json', str(folder / 'report.json')]
    write_json(folder / 'argv.json', command)
    (folder / 'command.txt').write_text(shlex.join(command) + '\n')
    with (folder / 'proof.log').open('w') as stream:
        try:
            run = subprocess.run(command, cwd=HERE, stdout=stream,
                                 stderr=subprocess.STDOUT, timeout=180)
            exit_code = run.returncode
        except subprocess.TimeoutExpired:
            exit_code = 'wall-timeout'
    log = (folder / 'proof.log').read_text()
    report = folder / 'report.json'
    goals = json.loads(report.read_text()) if report.exists() else []
    schedule = re.findall(r'\[wp\] (\d+) goals? scheduled', log)
    complete = bool(goals) and schedule == [str(len(goals))]
    unique = len({(g['goal'], g.get('behavior')) for g in goals}) == len(goals)
    assertions = [g for g in goals if g['property'] == 'reproduce_assert_copied']
    results[name] = {
        'exit_code': exit_code, 'complete_schedule': complete,
        'unique_goals': unique, 'scheduled': len(goals),
        'valid': sum(g['passed'] is True for g in goals),
        'unproved': [g['goal'] for g in goals if not g['passed']],
        'copied_assertion': assertions,
        'why3_error': '[Why3 Error]' in log,
    }
    print(name, {k: v for k, v in results[name].items() if k != 'copied_assertion'}, flush=True)
after = hashes()
write_json(out / 'inputs-after.json', after)
write_json(out / 'results.json', {
    'environment': environment, 'inputs_unchanged': before == after, 'cases': results,
})
assert before == after, 'Inputs changed during verification'
assert all(r['exit_code'] == 0 and r['complete_schedule'] and r['unique_goals']
           for r in results.values()), 'Incomplete or invalid proof run; inspect the saved logs'
