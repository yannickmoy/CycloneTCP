"""Read-only actual setup schema/identity check; launches no analyzer."""
from pathlib import Path
import argparse
import json
import os
import replay

p = argparse.ArgumentParser()
p.add_argument('--setup', type=Path, required=True)
p.add_argument('--capture', type=Path, required=True)
p.add_argument('--out', type=Path, required=True)
a = p.parse_args()
captured = json.loads((a.capture / 'inputs-before.json').read_text())
prefix, cwd, inputs, consumption = replay.inspect_setup(a.setup.resolve(), captured)
names = replay.definition_names((a.setup / 'effective.c').read_text())
assert {'slaacInit', 'slaacStop', 'proofInit', 'proofStop'} <= names
a.out.mkdir(exist_ok=False)
replay.write(a.out / 'result.json', {
    'kind': 'read-only actual setup identity check',
    'setup': str(a.setup.resolve()), 'source_mode': consumption['body_source'],
    'frontend': prefix, 'cwd': cwd, 'checked_inputs': len(inputs),
    'actual_definition_names': sorted(names),
    'analyzer_launched': False, 'proof_results_reused': False,
    'reviewed': False, 'accepted': False, 'certified': False})
os.sync()
print('ACTUAL MATERIALIZATION METADATA CHECKED; no analysis executed')
