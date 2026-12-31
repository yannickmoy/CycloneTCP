"""One zero-goal print-libc probe of the exact successful reference frontend."""
from pathlib import Path
import argparse, hashlib, json, os, re, subprocess

def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def save(p, data):
    with p.open('x') as f:
        json.dump(data, f, indent=2); f.write('\n'); f.flush(); os.fsync(f.fileno())

p = argparse.ArgumentParser(); p.add_argument('--prepared', type=Path, required=True)
p.add_argument('--out', type=Path, required=True); a = p.parse_args()
assert not a.out.exists(); a.out.mkdir(parents=True)
original = json.loads((a.prepared/'reference-argv.json').read_text())
assert json.loads((a.prepared/'reference-status.json').read_text()) == {'returncode': 0, 'timeout': False}
argv = list(original['argv']); assert '-wp' not in argv and '-eva' not in argv
argv.insert(argv.index('-print') + 1, '-print-libc')
argv[argv.index('-ocode') + 1] = str(a.out/'full.c')
argv[argv.index('-audit-prepare') + 1] = str(a.out/'audit.json')
save(a.out/'command.json', {'argv': argv, 'cwd': original['cwd'], 'reference_argv_sha256': sha(a.prepared/'reference-argv.json'), 'scope': 'Only print-libc and fresh output locations differ; zero scheduled proof goals.'})
with (a.out/'command.log').open('x') as f:
    try:
        rc = subprocess.run(argv, cwd=original['cwd'], stdout=f, stderr=subprocess.STDOUT, timeout=90).returncode
        status = {'returncode': rc, 'timeout': False}
    except subprocess.TimeoutExpired:
        status = {'returncode': None, 'timeout': True}
save(a.out/'status.json', status); assert status == {'returncode': 0, 'timeout': False}
text = (a.out/'full.c').read_text()
assert len(re.findall(r'\btypedef\s+unsigned\s+char\s+uint8_t\s*;', text)) == 1
save(a.out/'result.json', {'normalized_source_sha256': sha(a.out/'full.c'), 'scalar_typedef': 'typedef unsigned char uint8_t;', 'command_sha256': sha(a.out/'command.json'), 'scope': 'Actual exact-profile parsed scalar typedef binding only. No clause change or proof claim.'})
