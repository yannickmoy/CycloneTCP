"""Wait for the already launched fixed sequence; run only fresh postprocessing.

No proof/native retries. This driver does not create missing phase results.
It stops on any existing failed phase or on its bounded waiting deadline.
"""
from pathlib import Path
import argparse
import hashlib
import json
import os
import subprocess
import time

p = argparse.ArgumentParser()
p.add_argument('--root', type=Path, required=True)
p.add_argument('--evidence', type=Path, required=True)
p.add_argument('--tool-map', type=Path, required=True)
a = p.parse_args()
here = Path(__file__).resolve().parent
e = a.evidence.resolve()
pins = json.loads(a.tool_map.read_text())['files']

def check_pins():
    for path, digest in pins.items():
        assert hashlib.sha256(Path(path).read_bytes()).hexdigest() == digest, path

check_pins()
deadline = time.monotonic() + 7200
phases = ['assess1', 'final1', 'controls1', 'callers1', 'native1']
while True:
    ready = True
    for name in phases:
        status = e / (name + '-continuous-status.json')
        if status.exists():
            assert json.loads(status.read_text())['exit'] == 0, name
        capture = e / (name + '-full')
        if not (capture / 'freeze.json').exists() or not (capture / 'status.json').exists():
            ready = False
            continue
        assert json.loads((capture / 'freeze.json').read_text())['unchanged'], name
        assert json.loads((capture / 'status.json').read_text())['exit'] == 0, name
    if ready:
        break
    assert time.monotonic() < deadline, 'Fixed sequence did not close within waiting deadline'
    time.sleep(5)
check_pins()
cmd = ['python3', '-B', str(here / 'execute_post.py'), '--root', str(a.root.resolve()),
       '--evidence', str(e), '--steps', 'tests1,reader1,audit1']
plan = e / 'post-sequence-execution.json'
assert not plan.exists()
plan.write_text(json.dumps({'argv': cmd, 'cwd': str(a.root.resolve()),
                           'tool_map': str(a.tool_map.resolve()),
                           'tool_map_sha256': hashlib.sha256(a.tool_map.read_bytes()).hexdigest(),
                           'no_substantive_replay': True}, indent=2) + '\n')
os.sync()
rc = subprocess.run(cmd, cwd=a.root.resolve()).returncode
(e / 'post-sequence-status.json').write_text(json.dumps({'exit': rc}) + '\n')
os.sync()
assert rc == 0, rc
print('POSTPROCESSING_CLOSED; finalizer not invoked', flush=True)
