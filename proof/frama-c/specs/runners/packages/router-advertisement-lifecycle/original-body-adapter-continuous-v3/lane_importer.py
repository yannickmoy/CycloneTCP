#!/usr/bin/env python3
"""Pinned private-catalog adapter around the unchanged original-body importer.

No shared catalog/source is edited. Generated forests/catalogs are external.
Only annotation overlays are accepted. Unknown/stale import selectors still fail
the upstream binding checks. This adapter does not implement a proof verdict.
"""
import argparse
import hashlib
import importlib.util
import inspect
import json
import os
from pathlib import Path
import re
import shlex
import shutil
import subprocess
import sys

HERE = Path(__file__).resolve().parent
SUFFIXES = {'.c', '.h', '.acsl'}
REPOSITORIES = ['CycloneTCP', 'Common', 'CycloneCRYPTO', 'CycloneSSL']


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def write_json(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('x') as stream:
        json.dump(value, stream, indent=2, sort_keys=True)
        stream.write('\n')
        stream.flush()
        os.fsync(stream.fileno())


def upstream():
    pins = json.loads((HERE / 'upstream-lineage.json').read_text())['files']
    for name, row in pins.items():
        assert sha(HERE / 'upstream' / name) == row['sha256'], name
    sys.path.insert(0, str(HERE / 'upstream'))
    spec = importlib.util.spec_from_file_location('lane_upstream_importer', HERE / 'upstream/import_contracts.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def source_files(root):
    for directory, dirs, names in os.walk(root):
        dirs[:] = sorted(n for n in dirs if not n.startswith('out-')
                         and n not in {'.git', '.frama-c', '__pycache__', 'fixes', 'specs'})
        for name in sorted(names):
            path = Path(directory) / name
            if path.suffix in SUFFIXES:
                yield path


def output(path):
    path = path.resolve()
    if 'specs' in path.parts or path.exists():
        raise ValueError('Fresh external output required: ' + str(path))
    path.mkdir(parents=True)
    return path


def capture_catalog(source, destination):
    source = source.resolve()
    before = sha(source)
    data = json.loads(source.read_text())
    destination.mkdir()
    (destination / 'catalog.json').write_bytes(source.read_bytes())
    copied = {}
    for row in data['entries'] + data.get('fragments', []):
        rel = Path(row['template'])
        assert not rel.is_absolute() and '..' not in rel.parts
        src, dst = source.parent / rel, destination / rel
        assert sha(src) == row['template_sha256'], ('stale canonical template', src)
        dst.parent.mkdir(parents=True, exist_ok=True)
        dst.write_bytes(src.read_bytes())
        assert sha(dst) == row['template_sha256'] == sha(src)
        copied[str(rel)] = row['template_sha256']
    assert before == sha(source) == sha(destination / 'catalog.json')
    return {'source': str(source), 'sha256': before, 'templates': copied}


def replace_contract(module, text, function, contract, remove=False):
    found = [x for x in module.extract(text) if x['function'] == function]
    assert len(found) <= 1, ('ambiguous source function', function)
    if found:
        row = found[0]
        return text[:row['start']] + ('' if remove else contract) + text[row['end']:]
    if remove:
        return text
    pattern = r'(?m)^[A-Za-z_][A-Za-z_0-9 \t*]*\b' + re.escape(function) + r'\s*\([^;{}]*\)\s*[;{]'
    matches = list(re.finditer(pattern, text))
    assert len(matches) == 1, ('missing/ambiguous declaration', function)
    at = matches[0].start()
    return text[:at] + contract + '\n' + text[at:]


def prepare(args):
    original = args.root.resolve()
    target = output(args.out)
    module = upstream()
    canonical = capture_catalog(args.canonical_catalog, target / 'canonical-snapshot')
    copied = {}
    project = target / 'project'
    for name in REPOSITORIES:
        root = original.parent / name
        if not root.is_dir():
            continue
        for path in source_files(root):
            rel = Path(name) / path.relative_to(root)
            destination = project / rel
            destination.parent.mkdir(parents=True, exist_ok=True)
            destination.write_bytes(path.read_bytes())
            assert sha(path) == sha(destination)
            copied[str(rel)] = {'source': str(path), 'sha256': sha(path)}
    manifest_path = args.interfaces.resolve()
    manifest = json.loads(manifest_path.read_text())
    fixtures = []
    for row in manifest.get('extra_sources', []):
        source = (manifest_path.parent / row['source']).resolve()
        rel = Path(row['destination'])
        assert not rel.is_absolute() and '..' not in rel.parts
        assert rel.parts[:4] == ('CycloneTCP', 'proof', 'frama-c', 'codebase')
        destination = project / rel
        assert not destination.exists()
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_bytes(source.read_bytes())
        fixtures.append({'source': str(source), 'destination': str(rel), 'sha256': sha(source)})
    changes = []
    for row in manifest['interfaces']:
        template = manifest_path.parent / row['template']
        raw = template.read_text()
        prefix = 'function ' + row['function'] + ':\n  contract:\n'
        assert raw.startswith(prefix) and raw.count('function ') == 1
        clauses = raw[len(prefix):].rstrip()
        assert not re.search(r'^\s*#', clauses, re.M), 'Use measured profile values; unresolved guards forbidden here'
        contract = '/*@\n' + clauses + '\n*/'
        for rel, action in row['sites'].items():
            path = project / rel
            before = path.read_text()
            assert action in ['replace', 'remove']
            after = replace_contract(module, before, row['function'], contract, remove=action == 'remove')
            assert module.c_tokens(before) == module.c_tokens(after), ('body/token change', rel)
            path.write_text(after)
            changes.append({'function': row['function'], 'path': rel, 'action': action,
                            'before_sha256': hashlib.sha256(before.encode()).hexdigest(),
                            'after_sha256': sha(path), 'template_sha256': sha(template),
                            'executable_tokens_equal': True})
    for row in manifest.get('annotation_edits', []):
        path = project / row['path']
        before = path.read_text()
        assert before.count(row['before']) == 1, row['path']
        after = before.replace(row['before'], row['after'])
        assert module.c_tokens(before) == module.c_tokens(after)
        path.write_text(after)
        changes.append({'annotation_edit': row['reason'], 'path': row['path'],
                        'before_sha256': hashlib.sha256(before.encode()).hexdigest(),
                        'after_sha256': sha(path), 'executable_tokens_equal': True})
    module.ROOT = project / 'CycloneTCP'
    module.SPECS = HERE
    module.export_catalog(argparse.Namespace(destination=target / 'candidate-catalog'))
    catalog = target / 'candidate-catalog/catalog.json'
    module.check_catalog(argparse.Namespace(catalog=catalog))
    current = json.loads(catalog.read_text())
    prior = json.loads((target / 'canonical-snapshot/catalog.json').read_text())
    indexed = {(x['repository'], x['source']): x for x in prior['entries']}
    differences = []
    unchanged = 0
    for row in current['entries']:
        old = indexed.get((row['repository'], row['source']))
        if old and row['source_sha256'] == old['source_sha256']:
            assert row['template_sha256'] == old['template_sha256']
            unchanged += 1
        else:
            differences.append({'repository': row['repository'], 'source': row['source'],
                                'canonical_source_sha256': old['source_sha256'] if old else None,
                                'candidate_source_sha256': row['source_sha256'],
                                'override_or_private_baseline_difference': True})
    write_json(target / 'preparation.json', {
        'original_root': str(original), 'project_root': str(module.ROOT),
        'interfaces': str(manifest_path), 'interfaces_sha256': sha(manifest_path),
        'extra_sources': fixtures,
        'canonical_snapshot': canonical, 'copied_sources': copied,
        'annotation_changes': changes, 'candidate_catalog_sha256': sha(catalog),
        'canonical_identical_sources': unchanged, 'canonical_differences': differences,
        'reviewed': False, 'accepted': False, 'certified': False,
        'no_inherited_proof_acceptance': True})
    os.sync()


def measured_command(command, out, cwd):
    write_json(out.with_suffix('.argv.json'), {'argv': command, 'cwd': str(cwd)})
    with out.open('xb') as stream:
        try:
            rc = subprocess.run(command, cwd=cwd, stdout=stream, stderr=subprocess.STDOUT, timeout=100).returncode
        except subprocess.TimeoutExpired:
            write_json(out.with_suffix('.status.json'), {'returncode': None, 'wall_timeout': 100})
            raise ValueError('100-second command limit reached; preserve ' + str(out))
    write_json(out.with_suffix('.status.json'), {'returncode': rc})
    if rc:
        raise ValueError('Command failed: ' + str(out))


def run(args):
    if 'specs' in args.out.resolve().parts or args.out.exists():
        raise ValueError('Fresh external output required: ' + str(args.out))
    prepared = args.prepared.resolve()
    info = json.loads((prepared / 'preparation.json').read_text())
    module = upstream()
    module.ROOT = Path(info['project_root'])
    module.SPECS = HERE
    module.recorded = measured_command  # Only stricter per-process timeout/recording.
    if args.original_definition:
        # Explicit project-body exception. No libc replacement and no arbitrary
        # model exclusion: this recipe admits only listed original no-RTOS and endian helper bodies.
        assert set(args.original_definition) <= {'osGetSystemTime:Common/os_port_none.c', 'osAcquireMutex:Common/os_port_none.c', 'osReleaseMutex:Common/os_port_none.c', 'osSuspendAllTasks:Common/os_port_none.c', 'osResumeAllTasks:Common/os_port_none.c', 'swapInt16:Common/cpu_endian.c', 'swapInt32:Common/cpu_endian.c'}
        assert len(set(args.original_definition)) == len(args.original_definition)
        def checked_clock_import(model_names, active, selected_sources, entries):
            excluded = set()
            for explicit_definition in args.original_definition:
                name, rel = explicit_definition.split(':', 1)
                actual = module.ROOT.parent / rel
                original = Path(info['original_root']).parent / rel
                assert str(actual) in selected_sources
                assert module.c_tokens(actual.read_text()) == module.c_tokens(original.read_text())
                definitions = [x for x in module.extract(actual.read_text())
                               if x['function'] == name and x['definition']]
                assert len(definitions) == 1
                model_files = [module.ROOT.parent / x['repository'] / x['source']
                               for x in entries if x['source'].startswith('proof/frama-c/models/')
                               and any(c['function'] == name for c in x['contracts'])]
                assert model_files and name in model_names
                active_paths = {Path(p).resolve() for p in active}
                for path in model_files:
                    assert path.resolve() not in active_paths
                    suffix = '/' + path.relative_to(module.ROOT.parent).as_posix()
                    assert not any(str(p).endswith(suffix) for p in active_paths)
                write_json(args.out.resolve() / ('original-definition-exception-' + name + '.json'), {
                    'function': name, 'source': str(actual), 'sha256': sha(actual),
                    'original_source': str(original), 'original_sha256': sha(original),
                    'executable_tokens_equal': True,
                    'unconsumed_model_files': [str(p) for p in model_files],
                    'active_dependencies': sorted(map(str, active_paths)),
                    'exception': 'Import actual project definition interface; no model body/contract consumed',
                    'initialization_bridge': False})
                excluded.add(name)
            return model_names - excluded
        module.checked_clock_import = checked_clock_import
        code = inspect.getsource(module.run_imported)
        anchor = "        overrides={c['function'] for p in source_hashes for c in extract(read(Path(p)))"
        assert code.count(anchor) == 1
        code = code.replace(anchor, '        model_names=checked_clock_import(model_names,active,source_hashes,catalog_entries)\n' + anchor)
        exec(compile(code, str(HERE / 'explicit-clock-import.py'), 'exec'), module.__dict__)
    base_materialize = module.materialize_catalog

    def materialize(catalog, destination):
        view = base_materialize(catalog, destination)
        # Upstream materializes annotated proof inputs. Retain the remaining
        # unchanged proof configs/strategies/logic files as original-body inputs.
        for repository in REPOSITORIES:
            root = module.ROOT.parent / repository
            if root.is_dir():
                for source in source_files(root):
                    dst = view / repository / source.relative_to(root)
                    if not dst.exists():
                        dst.parent.mkdir(parents=True, exist_ok=True)
                        dst.symlink_to(source)
        return view

    module.materialize_catalog = materialize
    original = Path(info['original_root'])

    def map_path(value):
        # A bare library include is searched by the compiler, not by project cwd.
        if not Path(value).is_absolute() and not (original / value).exists():
            return value
        path = (original / value).absolute() if not Path(value).is_absolute() else Path(value)
        if '/proof/frama-c/models/' in str(path):
            return str(path)  # Keep original project-library recognition/origin.
        try:
            rel = path.relative_to(original.parent)
        except ValueError:
            return value
        return str(module.ROOT.parent / rel)

    frontend = []
    for flag in args.frontend_arg:
        if not flag.startswith('-cpp-extra-args='):
            frontend.append(flag)
            continue
        tokens = shlex.split(flag.split('=', 1)[1])
        result, next_path = [], False
        for token in tokens:
            if next_path:
                result.append(map_path(token)); next_path = False
            elif token in ('-I', '-iquote', '-isystem', '-idirafter', '-include', '-imacros'):
                result.append(token); next_path = True
            elif token.startswith('-I'):
                result.append('-I' + map_path(token[2:]))
            else:
                result.append(token)
        assert not next_path
        frontend.append('-cpp-extra-args=' + shlex.join(result))
    sources = [module.ROOT.parent / source for source in args.source]
    assert all(x.is_file() for x in sources)
    module.run_imported(argparse.Namespace(out=args.out, frontend_arg=frontend,
        analysis=args.analysis, generated=False, catalog=prepared / 'candidate-catalog/catalog.json',
        source=sources, frama_c=args.frama_c))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='operation', required=True)
    p = sub.add_parser('prepare')
    for name in ['root', 'canonical-catalog', 'interfaces', 'out']:
        p.add_argument('--' + name, type=Path, required=True)
    p = sub.add_parser('run')
    p.add_argument('--prepared', type=Path, required=True)
    p.add_argument('--source', action='append', required=True)
    p.add_argument('--out', type=Path, required=True)
    p.add_argument('--frontend-arg', action='append', default=[])
    p.add_argument('--frama-c', default='frama-c')
    p.add_argument('--original-definition', action='append', default=[])
    p.add_argument('analysis', nargs=argparse.REMAINDER)
    args = parser.parse_args()
    if args.operation == 'prepare':
        prepare(args)
    else:
        run(args)


if __name__ == '__main__':
    main()
