#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Compare Eva entry-value tracking before and after kernel inlining."""
import argparse
import csv
import hashlib
import json
from pathlib import Path
import shlex
import subprocess

HERE = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--frama-c', default='/opt/frama-c/bin/frama-c')
parser.add_argument('--out', type=Path, default=HERE / 'out-reproduction')
args = parser.parse_args()
out = args.out.resolve(); out.mkdir(parents=True, exist_ok=False)
results = {}
for mode in ['separate', 'inline']:
    folder = out / mode; folder.mkdir()
    command = [args.frama_c, str(HERE / 'repro.c')]
    if mode == 'inline': command += ['-inline-calls', 'identity']
    command += ['-then', '-print', '-ocode', str(folder / 'normalized.c'),
                '-then', '-eva', '-main', 'main', '-then', '-report',
                '-report-csv', str(folder / 'properties.csv')]
    (folder / 'argv.json').write_text(json.dumps(command, indent=2) + '\n')
    (folder / 'command.txt').write_text(shlex.join(command) + '\n')
    result = subprocess.run(command, cwd=HERE, capture_output=True, text=True, timeout=30)
    (folder / 'proof.log').write_text(result.stdout + result.stderr)
    with (folder / 'properties.csv').open() as stream:
        rows = [r for r in csv.DictReader(stream, delimiter='\t')
                if 'entry_value' in r['property kind'] or 'at(x' in r['property']]
    results[mode] = {'exit_code': result.returncode, 'assertions': rows}
    print(mode, results[mode], flush=True)
(out / 'results.json').write_text(json.dumps({
    'frama_c': subprocess.check_output([args.frama_c, '-version'], text=True).strip(),
    'source_sha256': hashlib.sha256((HERE / 'repro.c').read_bytes()).hexdigest(),
    'results': results}, indent=2) + '\n')
