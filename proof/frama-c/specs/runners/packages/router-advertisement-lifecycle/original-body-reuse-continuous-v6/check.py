"""One fixed prospective tool check: unit guards then actual read-only schema."""
from pathlib import Path
import argparse
import json
import os
import subprocess

p = argparse.ArgumentParser()
p.add_argument('--setup', type=Path, required=True)
p.add_argument('--capture', type=Path, required=True)
p.add_argument('--out', type=Path, required=True)
a = p.parse_args()
here = Path(__file__).resolve().parent
a.out.mkdir(exist_ok=False)
commands = [
    ('unit', ['python3', '-B', str(here / 'test_replay.py')]),
    ('actual-metadata', ['python3', '-B', str(here / 'inspect_materialization.py'),
                        '--setup', str(a.setup.resolve()), '--capture', str(a.capture.resolve()),
                        '--out', str(a.out.resolve() / 'actual-metadata')]),
]
(a.out / 'commands.json').write_text(json.dumps(commands, indent=2) + '\n')
status = []
for name, cmd in commands:
    with (a.out / (name + '.log')).open('x') as stream:
        rc = subprocess.run(cmd, stdout=stream, stderr=subprocess.STDOUT).returncode
    status.append({'name': name, 'exit': rc})
    (a.out / 'status.json').write_text(json.dumps(status, indent=2) + '\n')
    os.sync()
    assert rc == 0, (name, rc)
print('FIXED TOOL CHECKS PASSED; no analyzer launched')
