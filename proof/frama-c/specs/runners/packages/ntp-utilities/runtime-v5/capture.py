"""Prospective full runtime/project capture using the snapshot's canonical census.

No historical coverage extension. The Git object database is not traversed; baseline
object identity remains the snapshot's explicit read-only Git binding.
"""
from pathlib import Path
import argparse, importlib.util, json, os, subprocess, sys

sys.dont_write_bytecode = True

def save(path, data):
    with path.open('x') as stream:
        json.dump(data, stream, indent=2); stream.write('\n'); stream.flush(); os.fsync(stream.fileno())

def main():
    p = argparse.ArgumentParser(); p.add_argument('--root', type=Path, required=True)
    p.add_argument('--out', type=Path, required=True)
    p.add_argument('--input-root', type=Path, action='append', default=[])
    p.add_argument('--config', type=Path, action='append', default=[])
    p.add_argument('--why3-config', type=Path, action='append')
    p.add_argument('--driver', type=Path, action='append', default=[])
    p.add_argument('command', nargs=argparse.REMAINDER); a = p.parse_args()
    root = a.root.resolve(); out = a.out.resolve(); assert not out.exists()
    command = a.command[1:] if a.command[:1] == ['--'] else a.command; assert command
    task_roots = [x.resolve() for x in a.input_root] + [Path(__file__).parent.resolve()]
    assert all(x.is_dir() and not out.is_relative_to(x) for x in task_roots)
    assert not out.is_relative_to(root.parent)
    out.mkdir(parents=True)
    env = dict(os.environ); env['PYTHONDONTWRITEBYTECODE'] = '1'
    env['PATH'] = str(root.parent/'.proof-tools/bin') + ':/home/moy/.opam/default/bin:' + env['PATH']
    runtime_path = root/'proof/frama-c/specs/tools/runtime_inputs.py'
    spec = importlib.util.spec_from_file_location('prospective_runtime_inputs', runtime_path)
    runtime = importlib.util.module_from_spec(spec); sys.modules[spec.name] = runtime; spec.loader.exec_module(runtime)
    def snapshot(label):
        project = set()
        for repository in ['CycloneTCP', 'Common', 'CycloneCRYPTO', 'CycloneSSL']:
            for directory, dirs, names in os.walk(root.parent/repository):
                dirs[:] = [x for x in dirs if x not in {'.git', '.frama-c'} and not x.startswith('out-')]
                project.update((Path(directory)/x).resolve() for x in names if (Path(directory)/x).is_file())
        declared = project | {x.resolve() for x in a.config}
        if a.why3_config: declared.update(x.resolve() for x in a.why3_config)
        declared.update(x.resolve() for x in a.driver)
        assert all(x.is_file() for x in declared)
        census = runtime.discover(configurations=a.why3_config, driver_files=a.driver,
            python_sources=[*declared, Path(__file__)], input_roots=task_roots,
            extra_tools=['nm', 'bash'], native_headers=True, env=env)
        combined = runtime.Census(tuple(sorted(set(census.files) | declared)), census.metadata)
        save(out/('runtime-'+label+'.json'), census.metadata)
        return combined.hashes()
    before = snapshot('before'); save(out/'inputs-before.json', before)
    save(out/'argv.json', {'argv': command, 'cwd': str(root), 'environment': {'PATH': env['PATH'], 'PYTHONDONTWRITEBYTECODE': '1'}})
    status = {}
    try:
        with (out/'command.log').open('x') as stream:
            result = subprocess.run(command, cwd=root, env=env, stdout=stream, stderr=subprocess.STDOUT)
        status['exit'] = result.returncode
    finally:
        save(out/'status.json', status)
        after = snapshot('after'); save(out/'inputs-after.json', after)
        save(out/'freeze.json', {'unchanged': before == after, 'count': len(before),
            'scope': 'Prospective private project plus current canonical runtime census, existing local pyc, actual declared/default Why3 configuration and driver closure. No historical coverage or model-validity claim.'})
        assert before == after, 'Inputs changed; retain failed capture without promotion'
    print(json.dumps({'exit': status['exit'], 'inputs': len(before), 'stable': True}), flush=True)
    raise SystemExit(status['exit'])

if __name__ == '__main__': main()
