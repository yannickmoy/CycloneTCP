"""Portable original-source diagnostic. Outputs never belong in the source tree."""
from pathlib import Path
import argparse
import hashlib
import importlib.util
import json
import os
import shutil
import subprocess
import sys

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
SHARES = [Path(p) for p in ('/opt/frama-c/share/frama-c', '/opt/frama-c/share/why3', '/home/moy/.opam/default/share/why3')]


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write(path, value):
    with path.open('w') as stream:
        json.dump(value, stream, indent=2)
        stream.write('\n')
        stream.flush()
        os.fsync(stream.fileno())


def run(args):
    root = args.root.resolve()
    out = args.out.resolve()
    specs = HERE.parents[2]
    if out.exists() or root == out or root in out.parents or specs == out or specs in out.parents:
        raise ValueError('Use a fresh external evidence output, outside project/source directories')
    profile = json.loads((HERE / 'profile.json').read_text())
    identities = ['dns_sd/dns_sd_responder_misc.c:' + target + ':1' for target in args.target]
    if len(identities)!=len(set(identities)) or any(identity not in profile['targets'] for identity in identities):
        raise ValueError('Unprepared or duplicate target')
    codebase = root / 'proof/frama-c/codebase'
    sys.path.insert(0, str(codebase))
    spec = importlib.util.spec_from_file_location('verify_response_body', codebase / 'verify_response_body.py')
    verifier = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(verifier)
    if verifier.ROOT.resolve() != root:
        raise ValueError('Local proof helper resolves a different project root')
    os.environ['PATH'] = str(root.parent / '.proof-tools/bin') + ':/home/moy/.opam/default/bin:' + os.environ['PATH']
    out.mkdir(parents=True)
    write(out / 'selection.json', identities)
    write(out / 'target-overrides.json', [dict(file='dns_sd/dns_sd_responder_misc.c', name=target,
        model='Typed', strategy='DnsParseSMT', units=['proof/frama-c/codebase/strategies/dns_parse.c'],
        model_headers=[], split=False, pruning=True, inline=[], init_const=True, variant_with_terminates=True) for target in args.target])
    command = [sys.executable, '-B', str(codebase / 'verify_codebase.py'), '--all-codebase', '--individual',
        '--selection-file', str(out / 'selection.json'), '--target-overrides', str(out / 'target-overrides.json'),
        '--out', str(out / 'run'), '--jobs', '1', '--prover-jobs', '1', '--timeout', '1',
        '--wall-timeout', '15', '--eva-timeout', '15', '--context-wp-timeout', '15',
        '--contract-interfaces', '--context-after-proved', '--continue-on-model-warnings',
        '--string-model', 'local-no-non-escaping', '--eva-before-wp']
    write(out / 'argv.json', {'argv': command, 'cwd': str(root), 'diagnostic_only': True})

    def capture():
        paths = {q.resolve() for q in HERE.rglob('*') if q.is_file() and '__pycache__' not in q.parts}
        paths |= {out / 'selection.json', out / 'target-overrides.json'}
        for directory in SHARES:
            paths |= {q.resolve() for q in directory.rglob('*') if q.is_file()}
        paths |= {q.resolve() for q in Path('/opt/frama-c/lib').rglob('*') if q.is_file()
                  and (q.suffix in ('.cmxs', '.so') or q.name == 'META')}
        for name in ('frama-c', 'why3', 'alt-ergo', 'z3', 'cvc5', 'gcc', 'python3', 'nm'):
            executable = shutil.which(name)
            if executable is None:
                raise ValueError('Missing executable: ' + name)
            paths.add(Path(executable).resolve())
        for directory, dirs, names in os.walk(root):
            dirs[:] = [n for n in dirs if not n.startswith('out-') and n not in ('.git', '.frama-c', '__pycache__')]
            paths |= {Path(directory) / n for n in names if Path(n).suffix == '.json'}
        return verifier.inputs(paths)

    before = capture()
    write(out / 'inputs-before.json', before)
    result = {}
    print(json.dumps({'actual_argv': command, 'out': str(out), 'captured_inputs': len(before)}), flush=True)
    try:
        with (out / 'command.log').open('wb') as log:
            result['returncode'] = subprocess.run(command, cwd=root, stdout=log, stderr=subprocess.STDOUT).returncode
            log.flush()
            os.fsync(log.fileno())
    finally:
        after = capture()
        write(out / 'inputs-after.json', after)
        write(out / 'status.json', result)
        write(out / 'freeze.json', {'stable': before == after,
            'installed_share_files': sum(q.is_file() for d in SHARES for q in d.rglob('*')),
            'scope': 'Original-source diagnostic, including local helper input inventory; generated inner proof/config inputs remain separately recorded by the baseline runner.'})
        if before != after:
            raise ValueError('Diagnostic inputs changed; preserve this attempt')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, required=True)
    parser.add_argument('--target', action='append', required=True)
    parser.add_argument('--out', type=Path, required=True)
    run(parser.parse_args())
