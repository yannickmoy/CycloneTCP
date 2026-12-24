#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Compare stock memset, an initialization postcondition and a broken C loop."""
import argparse
import hashlib
import json
from pathlib import Path
import shlex
import shutil
import subprocess

HERE = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--frama-c', default=shutil.which('frama-c') or '/opt/frama-c/bin/frama-c')
parser.add_argument('--why3-config', type=Path)
parser.add_argument('--provers', default='alt-ergo,z3,cvc5')
parser.add_argument('--out', type=Path, default=HERE / 'out-reproduction')
args = parser.parse_args()
out = args.out.resolve()
out.mkdir(parents=True, exist_ok=False)
results = {}
for name, define in [('stock', None), ('initialized', 'EXTEND_MEMSET'),
                     ('negative', 'BROKEN_LOOP')]:
    folder = out / name
    folder.mkdir()
    command = [args.frama_c, str(HERE / 'repro.c'), '-machdep', 'x86_64']
    if args.why3_config:
        command += ['-wp-why3-config', str(args.why3_config.resolve())]
    if define:
        command += ['-cpp-extra-args=-D' + define]
    command += ['-then', '-wp', '-wp-model', 'Bytes', '-wp-rte',
                '-rte-initialized', 'library_clear,loop_clear',
                '-wp-fct', 'library_clear,loop_clear', '-wp-prover', args.provers,
                '-wp-timeout', '5', '-wp-par', '1', '-wp-cache', 'none',
                '-wp-report-json', str(folder / 'report.json')]
    (folder / 'argv.json').write_text(json.dumps(command, indent=2) + '\n')
    (folder / 'command.txt').write_text(shlex.join(command) + '\n')
    run = subprocess.run(command, cwd=HERE, capture_output=True, text=True, timeout=120)
    (folder / 'proof.log').write_text(run.stdout + run.stderr)
    report = folder / 'report.json'
    goals = json.loads(report.read_text()) if report.exists() else []
    results[name] = {'exit_code': run.returncode, 'functions': {}}
    for function in ['library_clear', 'loop_clear']:
        selected = [g for g in goals if g['function'] == function and not g.get('smoke')]
        results[name]['functions'][function] = {
            'scheduled': len(selected), 'valid': sum(g['passed'] is True for g in selected),
            'unproved': [g['property'] for g in selected if not g['passed']]}
    print(name, results[name], flush=True)
(out / 'results.json').write_text(json.dumps({
    'frama_c': subprocess.check_output([args.frama_c, '-version'], text=True).strip(),
    'source_sha256': hashlib.sha256((HERE / 'repro.c').read_bytes()).hexdigest(),
    'results': results}, indent=2) + '\n')
