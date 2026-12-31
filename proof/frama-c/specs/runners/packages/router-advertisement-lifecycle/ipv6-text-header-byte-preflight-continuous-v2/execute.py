"""Read-only preflight controller for the canonical printed-byte matcher."""
from pathlib import Path
import argparse
import hashlib
import json
import os
import subprocess

p = argparse.ArgumentParser()
p.add_argument('--root', type=Path, required=True)
p.add_argument('--evidence', type=Path, required=True)
p.add_argument('--stage', required=True)
a = p.parse_args()
root, e = a.root.resolve(), a.evidence.resolve()
here = Path(__file__).resolve().parent
rp = here.parent
cp = rp.parents[2] / 'contracts/packages/router-advertisement-lifecycle'
baseline = e / 'baseline1/run'
initial = json.loads((e / 'initial-review-map.json').read_text())
for path, digest in initial['pins'].items():
    assert hashlib.sha256(Path(path).read_bytes()).hexdigest() == digest, path
name = a.stage
assert name == 'byte-preflight1', 'This corrected controller is read-only preflight only'
order = ['byte-generation1', 'byte-setup1', 'byte-plans1', 'byte-preflight1',
         'byte-assess1', 'byte-final1', 'byte-controls1', 'byte-callers1']
assert name in order
required = ['assess1', 'native1', 'final1', 'controls1', 'callers1'] + order[:order.index(name)]
for previous in required:
    assert json.loads((e / (previous + '-full/freeze.json')).read_text())['unchanged'], previous
    assert json.loads((e / (previous + '-full/status.json')).read_text())['exit'] == 0, previous
assert not (e / name).exists() and not (e / (name + '-full')).exists()
formal = rp / 'ipv6-text-header-formal-continuous-v2'
roots = [here, rp / 'ipv6-text-header-byte-refinement-continuous-v1', formal, rp / 'original-body-adapter-continuous-v3',
         rp / 'original-body-reuse-continuous-v6', rp / 'ipv6-text-header-native-continuous-v1',
         rp / 'ipv6-text-header-preparation-continuous-v2',
         cp / 'ipv6-text-header-continuous-v1', e / 'generation1', e / 'setup2',
         e / 'plans1', e / 'final1', baseline]
configs = [Path(path) for path in initial['pins']]
configs += [e / 'initial-review-map.json', e / 'byte-refinement-plan.json', e / 'byte-preflight-reader-correction-plan.json',
            baseline / 'why3.conf', baseline / 'ipv6__ipv6.c/config/net_config.h',
            root.parent / 'SOURCE_SNAPSHOT.json']
for previous in required:
    configs.extend(e / (previous + '-full') / x for x in ['freeze.json', 'status.json'])
candidate = cp / 'ipv6-text-header-byte-header-continuous-v1'
prepared = e / 'byte-generation1/prepared'
if name == 'byte-generation1':
    command = ['python3', '-B', str(here / 'prepare.py'), '--root', str(root),
               '--evidence', str(e), '--contracts', str(candidate), '--out', str(e / name)]
else:
    roots += [candidate, e / 'byte-generation1']
    if name == 'byte-setup1':
        command = ['python3', '-B', str(formal / 'setup.py'), '--baseline', str(baseline),
                   '--prepared', str(prepared), '--out', str(e / name)]
    elif name == 'byte-plans1':
        roots += [e / 'byte-setup1']
        command = ['python3', '-B', str(here / 'plans.py'), '--evidence', str(e), '--out', str(e / name)]
    else:
        roots += [e / 'byte-setup1', e / 'byte-plans1']
        if name == 'byte-preflight1':
            command = ['python3', '-B', str(here / 'preflight.py'), '--evidence', str(e), '--out', str(e / name)]
        else:
            roots += [e / 'byte-preflight1']
            phase = {'byte-assess1': 'assessment', 'byte-final1': 'final',
                     'byte-controls1': 'controls', 'byte-callers1': 'callers'}[name]
            command = ['python3', '-B', str(formal / 'phase.py'), '--setup', str(e / 'byte-setup1'),
                       '--plans', str(e / 'byte-plans1'), '--capture', str(e / (name + '-full')),
                       '--out', str(e / name), '--phase', phase]
argv = ['python3', '-B', str(rp / 'continuous-runtime-v3/capture.py'),
        '--root', str(root), '--out', str(e / (name + '-full'))]
for path in roots:
    argv += ['--input-root', str(path)]
for path in configs:
    argv += ['--config', str(path)]
argv += ['--', *command]

def write(path, value):
    with path.open('x') as out:
        json.dump(value, out, indent=2)
        out.write('\n')
        out.flush()
        os.fsync(out.fileno())

write(e / (name + '-plan.json'), {'argv': argv, 'cwd': str(root),
    'scope': 'Distinct fixed-size-byte header variant; unchanged actual source/helpers/profile/analysis flags.'})
with (e / (name + '-wrapper.log')).open('xb') as log:
    code = subprocess.run(argv, cwd=root, stdout=log, stderr=subprocess.STDOUT).returncode
    log.flush()
    os.fsync(log.fileno())
write(e / (name + '-status.json'), {'exit': code})
os.sync()
assert code == 0, (name, code)
assert json.loads((e / (name + '-full/freeze.json')).read_text())['unchanged']
print(name, 'closed unchanged', flush=True)
