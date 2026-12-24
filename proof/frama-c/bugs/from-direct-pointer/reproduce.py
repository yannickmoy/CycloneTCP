#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Compare direct, redundant-indirect and genuinely missing dependencies."""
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
for name, define in [('direct', None), ('redundant', 'EXPLICIT_INDIRECT'),
                     ('missing_offset', 'OMIT_OFFSET_DEPENDENCY')]:
    folder = out / name; folder.mkdir()
    command = [args.frama_c, str(HERE / 'repro.c')]
    if define: command += ['-cpp-extra-args=-D' + define]
    command += ['-eva', '-then', '-from-verify-assigns', '-show-indirect-deps',
                '-then', '-report', '-report-csv', str(folder / 'properties.csv')]
    (folder / 'argv.json').write_text(json.dumps(command, indent=2) + '\n')
    (folder / 'command.txt').write_text(shlex.join(command) + '\n')
    r = subprocess.run(command, cwd=HERE, capture_output=True, text=True, timeout=30)
    (folder / 'proof.log').write_text(r.stdout + r.stderr)
    with (folder / 'properties.csv').open() as stream:
        rows = [x for x in csv.DictReader(stream, delimiter='\t')
                if x['function'] == 'select_offset' and x['property kind'] == 'from clause']
    results[name] = {'exit_code': r.returncode, 'from_properties': rows}
    print(name, results[name], flush=True)
(out / 'results.json').write_text(json.dumps({
    'frama_c': subprocess.check_output([args.frama_c, '-version'], text=True).strip(),
    'source_sha256': hashlib.sha256((HERE / 'repro.c').read_bytes()).hexdigest(),
    'results': results}, indent=2) + '\n')
