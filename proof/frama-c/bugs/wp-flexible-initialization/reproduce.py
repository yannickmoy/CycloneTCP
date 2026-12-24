#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Compare aggregate/fixed-field initialization with a flexible array member."""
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
parser.add_argument('--out', type=Path, default=HERE / 'out-reproduction')
args = parser.parse_args()
out = args.out.resolve(); out.mkdir(parents=True, exist_ok=False)
results = {}
for name in ['whole', 'field']:
    folder = out / name; folder.mkdir()
    command = [args.frama_c, str(HERE / 'repro.c'), '-machdep', 'x86_64']
    if name == 'field':
        command += ['-cpp-extra-args=-DFIELD_INIT']
    command += ['-then', '-wp', '-wp-model', 'Typed', '-wp-rte',
                '-rte-initialized', 'port', '-wp-fct', 'port', '-wp-prover', 'qed',
                '-wp-report-json', str(folder / 'report.json')]
    (folder / 'argv.json').write_text(json.dumps(command, indent=2) + '\n')
    (folder / 'command.txt').write_text(shlex.join(command) + '\n')
    result = subprocess.run(command, cwd=HERE, capture_output=True, text=True, timeout=30)
    log = result.stdout + result.stderr
    (folder / 'proof.log').write_text(log)
    report = folder / 'report.json'
    goals = json.loads(report.read_text()) if report.exists() else []
    results[name] = {'exit_code': result.returncode, 'duplicate_definition':
                     'Duplicate definition (Definitions.Symbol:IsInit_' in log,
                     'scheduled': len(goals), 'valid': sum(g['passed'] is True for g in goals)}
    print(name, results[name], flush=True)
(out / 'results.json').write_text(json.dumps({
    'frama_c': subprocess.check_output([args.frama_c, '-version'], text=True).strip(),
    'source_sha256': hashlib.sha256((HERE / 'repro.c').read_bytes()).hexdigest(),
    'results': results}, indent=2) + '\n')
