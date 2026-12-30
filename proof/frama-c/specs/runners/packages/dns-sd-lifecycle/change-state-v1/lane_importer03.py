#!/usr/bin/env python3
"""Pinned private-catalog adapter around the unchanged original-body importer.

No shared catalog/source is edited. Generated forests/catalogs are external.
The explicit sealed five-formatter implementation overlay and annotation-only interface overlays are accepted. Unknown/stale import selectors still fail
the upstream binding checks. This adapter does not implement a proof verdict.
"""
import argparse
import hashlib
import importlib.util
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
    pins = json.loads((HERE / 'upstream03-lineage.json').read_text())['files']
    for name, row in pins.items():
        assert sha(HERE / 'upstream03' / name) == row['sha256'], name
    sys.path.insert(0, str(HERE / 'upstream03'))
    spec = importlib.util.spec_from_file_location('lane_upstream_importer', HERE / 'upstream03/import_contracts.py')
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
    implementation = None
    if args.implementation is not None:
        supplied = args.implementation.resolve()
        assert sha(supplied) == '9cd13d3b05d34504ab5f3eb811453ac27e7028798cc2b5497ae69605b979e1ae'
        destination = project / 'CycloneTCP/dns_sd/dns_sd_responder_misc.c'
        before_text = destination.read_text()
        before_hash = sha(destination)
        assert before_hash in ('abb53c68cb782c4c2d5cb343b44bb304f709ce58e1d456291cdea0bf38f05b7b', sha(supplied))
        source_module = importlib.util.spec_from_file_location('checked_formatter_composer', HERE / 'upstream03/formatter_composer.py')
        composer = importlib.util.module_from_spec(source_module); source_module.loader.exec_module(composer)
        replacements = []
        after_text = supplied.read_text()
        for name in composer.REPAIRS.values():
            a, b = composer.function(before_text, name); c, d = composer.function(after_text, name)
            replacements.append((a, b, after_text[c:d]))
        reconstructed = before_text
        for a, b, body in sorted(replacements, reverse=True):
            reconstructed = reconstructed[:a] + body + reconstructed[b:]
        assert reconstructed == after_text
        destination.write_bytes(supplied.read_bytes())
        implementation = {'source': str(supplied), 'sha256': sha(supplied), 'main_before_sha256': before_hash,
                          'allowed_changed_functions': list(composer.REPAIRS.values()),
                          'target_change_state_and_all_other_bytes_unchanged': True,
                          'scope': 'Previously sealed finite native regression; no inherited formal acceptance'}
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
    allowed = {tuple(Path(row['path']).parts[:1]) + (Path(*Path(row['path']).parts[1:]).as_posix(),) for row in changes}
    for row in differences:
        assert (row['repository'], row['source']) in allowed, ('Unexpected canonical difference', row)
    for rel, binding in copied.items():
        assert sha(binding['source']) == binding['sha256'], ('Main source changed during snapshot', rel)
    assert sha(args.canonical_catalog.resolve()) == canonical['sha256'], 'Canonical catalog changed during snapshot'
    write_json(target / 'preparation.json', {
        'original_root': str(original), 'project_root': str(module.ROOT),
        'implementation_overlay': implementation,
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
            rc = subprocess.run(command, cwd=cwd, stdout=stream, stderr=subprocess.STDOUT, timeout=90).returncode
        except subprocess.TimeoutExpired:
            write_json(out.with_suffix('.status.json'), {'returncode': None, 'wall_timeout': 90})
            raise ValueError('90-second command limit reached; preserve ' + str(out))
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
    baseline_root = args.baseline_root.resolve() if args.baseline_root else original

    def map_path(value):
        path = (baseline_root / value).absolute() if not Path(value).is_absolute() else Path(value)
        # Bare include-search names (for example strings.h) are not project paths.
        if not Path(value).is_absolute() and not path.exists():
            return value
        if '/proof/frama-c/models/' in str(path):
            return str(path)  # Keep original project-library recognition/origin.
        try:
            rel = path.relative_to(baseline_root.parent)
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
    module.MODEL_ORIGIN_ROOTS = [baseline_root.parent]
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
    p.add_argument('--implementation', type=Path)
    p = sub.add_parser('run')
    p.add_argument('--baseline-root', type=Path)
    p.add_argument('--prepared', type=Path, required=True)
    p.add_argument('--source', action='append', required=True)
    p.add_argument('--out', type=Path, required=True)
    p.add_argument('--frontend-arg', action='append', default=[])
    p.add_argument('--frama-c', default='frama-c')
    p.add_argument('analysis', nargs=argparse.REMAINDER)
    args = parser.parse_args()
    if args.operation == 'prepare':
        prepare(args)
    else:
        run(args)


if __name__ == '__main__':
    main()
