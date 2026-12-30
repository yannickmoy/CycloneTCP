"""Finish only pending tests/readers/seal; all new raw outputs remain external."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess

p = argparse.ArgumentParser()
for name in ['task', 'prefix', 'evidence', 'native-source', 'contract-source']:
    p.add_argument('--' + name, type=Path, required=True)
a = p.parse_args()
R = Path.cwd()
S = Path(__file__).resolve().parent
W, P, E = a.task.resolve(), a.prefix.resolve(), a.evidence.resolve()
NS, CS = a.native_source.resolve(), a.contract_source.resolve()
J = lambda path: json.loads(Path(path).read_text())
H = lambda path: hashlib.sha256(Path(path).read_bytes()).hexdigest()


def write(path, value):
    with path.open('x') as stream:
        json.dump(value, stream, indent=2)
        stream.write('\n')
        stream.flush()
        os.fsync(stream.fileno())


def check_capture(path):
    before = J(path / 'inputs-before.json')
    assert before == J(path / 'inputs-after.json')
    assert J(path / 'freeze.json')['unchanged'] and J(path / 'status.json')['exit'] == 0
    assert all(H(f) == h for f, h in before.items())


def historical_link(name, target):
    link = Path(str(P) + '-' + name)
    assert not link.exists() and not link.is_symlink(), link
    assert target.is_dir()
    link.symlink_to(target, target_is_directory=True)
    fd = os.open(link.parent, os.O_RDONLY | os.O_DIRECTORY)
    os.fsync(fd)
    os.close(fd)


assert not E.is_relative_to(S) and not E.is_relative_to(CS) and not E.is_relative_to(NS)
check_capture(E / 'native1-full')
assert J(E / 'native1-wrapper-status.json')['exit'] == 0
historical_link('native1', E / 'native1')
historical_link('native1-full', E / 'native1-full')
base = Path(str(P) + '-baseline2/run')
old_roots = sorted((R / 'proof/frama-c/codebase').glob(P.name + '-*'))
old_roots = [x for x in old_roots if x.is_dir()]
prior = W.parent / 'repaired-ndp-router-adv/completion-manifest2.json'
prior_data = J(prior)
prior_roots, prior_files = set(), []
for name in prior_data['files']:
    path = Path(name)
    if path.is_relative_to(R / 'proof/frama-c/codebase'):
        rel = path.relative_to(R / 'proof/frama-c/codebase')
        prior_roots.add(R / 'proof/frama-c/codebase' / rel.parts[0])
    elif path.is_relative_to(R.parent / 'tmp'):
        rel = path.relative_to(R.parent / 'tmp')
        prior_roots.add(R.parent / 'tmp' / rel.parts[0])
    else:
        prior_files.append(path)

commands = {}
for phase, tool in [('tests1', 'run_tests.py'), ('reader1', 'read_results.py'), ('audit1', 'source_audit.py')]:
    roots = old_roots + [W, NS, CS]
    if phase in ['reader1', 'audit1']:
        roots += [E / 'tests1', E / 'tests1-full']
    if phase == 'audit1':
        roots += [E / 'reader1', E / 'reader1-full'] + sorted(prior_roots)
    configs = [base / 'why3.conf', base / 'ipv6__ndp_router_adv.c/config/net_config.h',
               E / 'resume-preflight.json', E / 'native1-plan.json', E / 'finish-plan.json']
    if phase == 'audit1':
        configs += prior_files + [prior]
    cmd = ['python3', str(S / 'full_share_freeze_outputs.py'), '--out', str(E / (phase + '-full'))]
    for path in configs:
        cmd += ['--config', str(path)]
    for root in roots:
        cmd += ['--input-root', str(root)]
    cmd += ['--', 'python3', str(S / tool)]
    if phase != 'tests1':
        cmd += ['--task', str(W), '--prefix', str(P)]
    cmd += ['--out', str(E / phase)]
    commands[phase] = cmd

finalize = ['python3', str(S / 'finalize.py'), '--task', str(W), '--prefix', str(P), '--evidence', str(E)]
for root in [S, NS, CS]:
    finalize += ['--source-root', str(root)]
pins = {str(f): H(f) for root in [S, NS, CS] for f in root.rglob('*')
        if f.is_file() and '__pycache__' not in f.parts}
write(E / 'finish-plan.json', {'commands': commands, 'finalize': finalize, 'source_pins': pins,
      'sequence': ['tests1', 'reader1', 'audit1', 'finalize', 'seal rehash'],
      'compatibility_links_only_after_successful_closure': True,
      'no_proof_or_native_rerun': True, 'reviewed': False, 'accepted': False, 'certified': False})
for phase in ['tests1', 'reader1', 'audit1']:
    assert all(H(f) == h for f, h in pins.items())
    with (E / (phase + '-wrapper.log')).open('x') as stream:
        rc = subprocess.run(commands[phase], stdout=stream, stderr=subprocess.STDOUT).returncode
        stream.flush()
        os.fsync(stream.fileno())
    write(E / (phase + '-wrapper-status.json'), {'argv': commands[phase], 'exit': rc})
    os.sync()
    assert rc == 0, (phase, rc)
    check_capture(E / (phase + '-full'))
    historical_link(phase, E / phase)
    historical_link(phase + '-full', E / (phase + '-full'))
    print('CLOSED', phase, flush=True)

assert all(H(f) == h for f, h in pins.items())
rc = subprocess.run(finalize).returncode
assert rc == 0
seal = J(E / 'completion-manifest.json')
assert all(H(f) == h for f, h in seal['files'].items())
for name in ['result-repaired-ndp-router-adv-init.json', 'HANDOFF_REPAIRED_NDP_ROUTER_ADV_INIT.md']:
    link = R.parent / name
    assert not link.exists() and not link.is_symlink()
    link.symlink_to(E / name)
os.sync()
print('SEALED', seal['count'], H(E / 'completion-manifest.json'), flush=True)
