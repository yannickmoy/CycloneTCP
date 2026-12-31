"""Capture the read-only initial binding audit; preserve all failed setup history."""
from pathlib import Path
import argparse
import hashlib
import json
import os
import subprocess

p = argparse.ArgumentParser()
p.add_argument('--root', type=Path, required=True)
p.add_argument('--evidence', type=Path, required=True)
a = p.parse_args()
root, e = a.root.resolve(), a.evidence.resolve()
here = Path(__file__).resolve().parent
rp = here.parent
cp = rp.parents[2] / 'contracts/packages/router-advertisement-lifecycle/ipv6-text-header-continuous-v1'
reader = rp / 'ipv6-text-header-review-continuous-v2/prepare_review.py'
runtime = rp / 'continuous-runtime-v3/capture.py'
phases = ['generation1', 'setup2', 'plans1', 'calibration1', 'preflight1', 'baseline-qualification1']
for name in phases:
    assert json.loads((e / (name + '-full/freeze.json')).read_text())['unchanged'], name
    assert json.loads((e / (name + '-full/status.json')).read_text())['exit'] == 0, name
for mapname in ['preparation-plan.json', 'setup2-correction-plan.json']:
    for path, digest in json.loads((e / mapname).read_text())['pins'].items():
        assert hashlib.sha256(Path(path).read_bytes()).hexdigest() == digest, path
assert not (e / 'review1-full').exists()
assert not (e / 'initial-review-map.json').exists()
roots = sorted(x for x in rp.glob('ipv6-text-header-*') if x.is_dir() and 'report-' not in x.name)
roots += [rp / 'original-body-adapter-continuous-v3', rp / 'original-body-reuse-continuous-v6', cp]
roots += [e / x for x in ['generation1', 'setup2', 'plans1', 'calibration1', 'preflight1', 'baseline1/run']]
configs = [e / x for x in ['activation-dedup.json', 'baseline1-profile-qualification.json',
    'preparation-plan.json', 'setup2-correction-plan.json', 'baseline1/run/why3.conf',
    'baseline1/run/ipv6__ipv6.c/config/net_config.h']]
configs.append(root.parent / 'SOURCE_SNAPSHOT.json')
for name in phases + ['setup1']:
    configs.extend(e / (name + '-full') / x for x in ['freeze.json', 'status.json'])
command = ['python3', '-B', str(runtime), '--root', str(root), '--out', str(e / 'review1-full')]
for directory in roots:
    command += ['--input-root', str(directory)]
for file in configs:
    command += ['--config', str(file)]
command += ['--', 'python3', '-B', str(reader), '--evidence', str(e)]

def write(path, data):
    with path.open('x') as out:
        json.dump(data, out, indent=2)
        out.write('\n')
        out.flush()
        os.fsync(out.fileno())

write(e / 'review1-plan.json', {'argv': command, 'cwd': str(root),
    'reader_sha256': hashlib.sha256(reader.read_bytes()).hexdigest(),
    'controller_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    'scope': 'Read-only source/token/merged-binding/schedule check; no proof/native execution.'})
with (e / 'review1-wrapper.log').open('xb') as log:
    code = subprocess.run(command, cwd=root, stdout=log, stderr=subprocess.STDOUT).returncode
    log.flush()
    os.fsync(log.fileno())
write(e / 'review1-status.json', {'exit': code})
assert code == 0, code
assert json.loads((e / 'review1-full/freeze.json').read_text())['unchanged']
for path, digest in json.loads((e / 'initial-review-map.json').read_text())['pins'].items():
    assert hashlib.sha256(Path(path).read_bytes()).hexdigest() == digest, path
os.sync()
print('INITIAL_REVIEW', code, flush=True)
