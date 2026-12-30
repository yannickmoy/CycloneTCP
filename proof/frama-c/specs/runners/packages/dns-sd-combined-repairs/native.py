"""Fresh finite native checks of the composed formatter repairs; no proof transfer."""
from pathlib import Path
import argparse
import hashlib
import json
import os
import re
import shlex
import shutil
import signal
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
SHARES = [Path(p) for p in ('/opt/frama-c/share/frama-c', '/opt/frama-c/share/why3', '/home/moy/.opam/default/share/why3')]


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('w') as stream:
        json.dump(value, stream, indent=2)
        stream.write('\n')
        stream.flush()
        os.fsync(stream.fileno())


def files(root):
    return {p.resolve() for p in root.rglob('*') if p.is_file() and '__pycache__' not in p.parts}


def dependencies(text, cwd):
    flattened = text.replace('\\\n', ' ')
    if ':' not in flattened:
        raise ValueError('Missing GCC dependency target')
    return sorted({str((cwd / token).resolve()) if not Path(token).is_absolute() else str(Path(token).resolve())
                   for token in shlex.split(flattened.split(':', 1)[1])})


def plan(composition, assets, out, phase):
    recipes = json.loads((assets / 'recipes.json').read_text())
    result = []
    for case in recipes['cases']:
        for original in case['commands']:
            item = dict(original)
            category = item['category']
            if phase == 'discover' and not (category == 'headers' and 'headers-before' in item['name']):
                continue
            if phase == 'check' and category not in ('headers', 'compile'):
                continue
            if phase == 'check' and 'headers-after' in item['name']:
                continue
            source_root = composition / 'sources' / item['variant'] / 'CycloneTCP'
            substitutions = {'{ROOT}': str(source_root), '{LIB}': str(source_root.parent),
                             '{ASSETS}': str(assets), '{OUT}': str(out / case['identity'])}
            argv = []
            for token in item['argv']:
                for old, new in substitutions.items():
                    token = token.replace(old, new)
                if any(marker in token for marker in substitutions):
                    raise ValueError('Unresolved recipe placeholder')
                argv.append(token)
            if phase == 'check' and category == 'compile':
                pre = list(argv)
                pre[pre.index('-c')] = '-E'
                pre.insert(pre.index('-E') + 1, '-P')
                pos = pre.index('-o')
                del pre[pos:pos + 2]
                result.append(dict(item, name='preprocess-check/' + item['name'], category='preprocess', argv=pre, cwd=str(source_root), case=case['identity'], identity=case['identity'] + '/preprocess-check/' + item['name']))
                argv[argv.index('-c')] = '-fsyntax-only'
                pos = argv.index('-o')
                del argv[pos:pos + 2]
                item['category'] = 'strict'
            item.update(argv=argv, cwd=str(source_root), case=case['identity'],
                        identity=case['identity'] + '/' + item['name'])
            result.append(item)
    if len({x['identity'] for x in result}) != len(result) or not result:
        raise ValueError('Empty or repeated native schedule')
    return result, recipes['negative_environment']


def run(args):
    composition = args.composition.resolve()
    assets = args.assets.resolve()
    out = args.out.resolve()
    if out.exists() or HERE == out or HERE in out.parents or assets == out or assets in out.parents or composition == out or composition in out.parents:
        raise ValueError('Use fresh external evidence outside input directories')
    for relative, expected in json.loads((assets / 'SOURCE_MANIFEST.json').read_text()).items():
        if sha(assets / relative) != expected:
            raise ValueError('Changed fixture source: ' + relative)
    for relative, expected in json.loads((composition / 'SNAPSHOT_MANIFEST.json').read_text()).items():
        if sha(composition / relative) != expected:
            raise ValueError('Changed composed source: ' + relative)
    schedule, environment = plan(composition, assets, out, args.phase)
    header_reference = {}
    header_paths = set()
    if args.phase != 'discover':
        if args.headers is None:
            raise ValueError('Actual header discovery is required')
        header_dir = args.headers.resolve()
        if not json.loads((header_dir / 'freeze.json').read_text())['stable']:
            raise ValueError('Header discovery capture did not close')
        header_reference = json.loads((header_dir / 'header-dependencies.json').read_text())
        expected = json.loads((header_dir / 'discovered-header-hashes.json').read_text())
        for name, digest in expected.items():
            if sha(Path(name)) != digest:
                raise ValueError('Changed discovered header: ' + name)
        header_paths = set(map(Path, expected))
    out.mkdir(parents=True)
    write(out / 'plan.json', schedule)
    write(out / 'environment.json', environment)
    shutil.copy2(Path(__file__), out / 'producer.py')
    def capture():
        paths = files(composition) | files(assets) | files(HERE) | header_paths
        if args.headers:
            paths |= files(args.headers.resolve())
        paths |= {p.resolve() for base in SHARES for p in base.rglob('*') if p.is_file()}
        paths |= {p.resolve() for p in Path('/opt/frama-c/lib').rglob('*') if p.is_file()
                  and (p.suffix in ('.cmxs', '.so') or p.name == 'META')}
        for name in ('gcc', 'nm', 'python3', 'frama-c', 'why3', 'alt-ergo', 'z3', 'cvc5'):
            binary = shutil.which(name)
            if binary:
                paths.add(Path(binary).resolve())
        paths |= toolchain_paths
        return {str(p): sha(p) for p in sorted(paths)}

    from toolchain_capture import resolve
    toolchain_paths = resolve(out / "toolchain-resolution")
    before = capture()
    write(out / 'inputs-before.json', before)
    results = {}
    deps = {}
    observations = {}
    executed = []
    env = dict(os.environ, **environment)
    print(json.dumps({'phase': args.phase, 'commands': len(schedule), 'out': str(out), 'inputs': len(before)}), flush=True)
    try:
        for item in schedule:
            directory = out / item['identity']
            directory.mkdir(parents=True)
            write(directory / 'argv.json', {'argv': item['argv'], 'cwd': item['cwd']})
            if '-o' in item['argv']:
                Path(item['argv'][item['argv'].index('-o') + 1]).parent.mkdir(parents=True, exist_ok=True)
            started = time.monotonic()
            with (directory / 'command.log').open('wb') as log:
                child = subprocess.Popen(item['argv'], cwd=item['cwd'], env=env,
                                         stdout=log, stderr=subprocess.STDOUT, start_new_session=True)
                try:
                    status = {'returncode': child.wait(timeout=90)}
                except subprocess.TimeoutExpired:
                    os.killpg(child.pid, signal.SIGKILL)
                    status = {'returncode': child.wait(), 'timeout': 90}
                log.flush()
                os.fsync(log.fileno())
            status.update(seconds=time.monotonic() - started, log_sha256=sha(directory / 'command.log'))
            write(directory / 'status.json', status)
            results[item['identity']] = status
            executed.append(item)
            write(out / 'results-progress.json', results)
            write(out / 'executed-progress.json', executed)
            text = (directory / 'command.log').read_text(errors='replace')
            category = item['category']
            if 'timeout' in status:
                raise ValueError('Timed-out command: ' + item['identity'])
            if 'control' in category:
                oracle = item['oracle']
                if status['returncode'] != -signal.SIGABRT:
                    raise ValueError('Unexpected negative exit: ' + item['identity'])
                asan = re.search(r'ERROR: AddressSanitizer: ([^\s]+)', text)
                access = re.search(r'(READ|WRITE) of size ([0-9]+)', text)
                assertion = re.search(r"Assertion [`'](.*?)' failed", text)
                observed = {'empty': not text.strip(), 'asan_category': asan[1] if asan else None,
                            'access': list(access.groups()) if access else None,
                            'ubsan': 'runtime error:' in text, 'assertion': assertion[1] if assertion else None}
                if observed != {k: v for k, v in oracle.items() if k != 'kind'}:
                    raise ValueError('Negative diagnostic differs: ' + item['identity'] + ' ' + repr(observed))
                observations[item['identity']] = dict(observed, returncode=status['returncode'],
                    log_sha256=status['log_sha256'], raw_frames=re.findall(r'^\s*#[0-9]+.*$', text, re.M)[:8],
                    allocation_lines=[line for line in text.splitlines() if 'located ' in line or 'region [' in line],
                    scope='Finite fixture/control only; source/lifetime exclusions and ABI limits retained')
            else:
                if status['returncode'] != 0:
                    raise ValueError('Failed command: ' + item['identity'])
                if category in ('strict', 'compile', 'link') and text.strip():
                    raise ValueError('Unexpected strict compiler/linker diagnostic: ' + item['identity'])
                if category == 'headers':
                    found = dependencies(text, Path(item['cwd']))
                    if str(Path(item['argv'][-1]).resolve()) not in found:
                        raise ValueError('Source missing from actual-M output')
                    key = item['identity'].replace('headers-after', 'headers-before')
                    if header_reference and found != header_reference[key]:
                        raise ValueError('Actual header closure changed: ' + item['identity'])
                    if args.phase != 'discover' and not set(found) <= before.keys():
                        raise ValueError('Uncaptured consumed header')
                    deps[item['identity']] = found
                if category.startswith('positive'):
                    if status['log_sha256'] != item['oracle']['stdout_sha256']:
                        raise ValueError('Fixture/golden stdout differs: ' + item['identity'])
                    observations[item['identity']] = {'returncode': 0, 'stdout': text,
                        'log_sha256': status['log_sha256'], 'qualification': 'Fresh assertions and observed output; historical hash is expected oracle only'}
                if category == 'symbols':
                    symbols = re.findall(r'^[0-9a-fA-F]+ [Tt] (\w+)$', text, re.M)
                    if not set(item['required_symbols']) <= set(symbols):
                        raise ValueError('Actual function symbols missing')
                    if sorted(s for s in symbols if s.startswith('__wrap_')) != item['wrapper_symbols']:
                        raise ValueError('Unexpected wrapped provider')
            if category.startswith('positive') or 'control' in category:
                write(out / 'observations-progress.json', observations)
                print(item['identity'], status['returncode'], flush=True)
        if executed != schedule:
            raise ValueError('Incomplete native command sequence')
        write(out / 'header-dependencies.json', deps)
        if args.phase == 'discover':
            write(out / 'discovered-header-hashes.json', {name: sha(Path(name)) for name in sorted({p for values in deps.values() for p in values})})
        write(out / 'observations.json', observations)
        write(out / 'complete.json', {'commands': len(executed), 'phase': args.phase,
            'positive_runs': sum(x['category'].startswith('positive') for x in executed),
            'negative_controls': sum('control' in x['category'] for x in executed),
            'reviewed': False, 'accepted': False, 'certified': False})
    finally:
        write(out / 'results.json', results)
        write(out / 'executed.json', executed)
        after = capture()
        write(out / 'inputs-after.json', after)
        write(out / 'freeze.json', {'stable': before == after, 'inputs': len(before),
            'share_files': sum(p.is_file() for base in SHARES for p in base.rglob('*'))})
        if before != after:
            raise ValueError('Native inputs changed; preserve this attempt')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--composition', type=Path, required=True)
    parser.add_argument('--assets', type=Path, required=True)
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--phase', choices=('discover', 'check', 'native'), required=True)
    parser.add_argument('--headers', type=Path)
    run(parser.parse_args())
