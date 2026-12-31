"""Fresh analysis of one verified original-body importer materialization.

This is a private prospective adapter. It does NOT rerun catalog normalization
for each selected function, does not execute normalized C, and does not create
an upstream importer run.json. Its setup receipt and phase-wide outer capture
must be retained. No proof verdict is inferred from this script's exit status.
"""
from pathlib import Path
import argparse
import hashlib
import importlib.util
import json
import os
import re
import subprocess
import sys

HERE = Path(__file__).resolve().parent
ADAPTER = HERE.parent / 'original-body-adapter-continuous-v3'
BOOL = {
    '-then', '-wp', '-wp-rte', '-warn-invalid-pointer', '-wp-init-const',
    '-wp-no-init-summarize-array', '-wp-literals', '-wp-split', '-wp-no-pruning',
    '-eva', '-no-lib-entry', '-lib-entry', '-eva-no-skip-stdlib-specs',
    '-eva-no-remove-redundant-alarms', '-eva-no-show-progress', '-deps',
    '-show-indirect-deps', '-from-verify-assigns', '-rte', '-no-rte',
    '-report', '-print', '-no-unicode',
}
VALUE = {
    '-wp-why3-config', '-wp-fct', '-rte-initialized', '-rte-select', '-wp-model', '-wp-cache',
    '-wp-par', '-wp-timeout', '-wp-prover', '-wp-report-json', '-wp-session',
    '-wp-out', '-wp-prop', '-main', '-eva-precision', '-eva-context-depth',
    '-eva-context-width', '-from-verbose', '-report-csv', '-ocode', '-eva-msg-key',
}
OUTPUT = {'-wp-report-json', '-wp-session', '-wp-out', '-report-csv', '-ocode'}
SELECT = {'-wp-fct', '-rte-initialized', '-rte-select', '-main'}


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def write(path, data):
    with path.open('x') as stream:
        json.dump(data, stream, indent=2)
        stream.write('\n')
        stream.flush()
        os.fsync(stream.fileno())


def load_upstream():
    spec = importlib.util.spec_from_file_location('reuse_lane', ADAPTER / 'lane_importer.py')
    lane = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(lane)
    return lane.upstream()  # Checks every copied upstream tool hash.


def definition_names(text):
    return set(re.findall(r'(?m)^[A-Za-z_][A-Za-z_0-9 \t*]*\b([A-Za-z_][A-Za-z_0-9]*)'
                          r'\s*\([^;{}]*\)\s*\{', text))


def checked_analysis(args, definitions, out, captured, output_module):
    assert isinstance(args, list) and args and all(isinstance(x, str) for x in args)
    result = []
    inputs = {}
    i = 0
    while i < len(args):
        flag = args[i]
        assert '=' not in flag, ('Split argument spelling required', flag)
        if flag in BOOL:
            result.append(flag)
            i += 1
            continue
        assert flag in VALUE and i + 1 < len(args), ('Unsupported analysis selector', flag)
        value = args[i + 1]
        assert value and (not value.startswith('-') or
                          (flag == '-eva-msg-key' and value == '-initial-state')), (flag, value)
        if flag in SELECT:
            names = value.split(',')
            assert names and all(re.fullmatch(r'[A-Za-z_][A-Za-z_0-9]*', x)
                                 and x in definitions for x in names), (flag, value)
        elif flag == '-wp-model':
            assert value == 'Typed'
        elif flag in ['-wp-par', '-wp-timeout']:
            assert value == '1'
        elif flag == '-wp-cache':
            assert value == 'none'
        elif flag == '-wp-prover':
            assert value == 'qed,alt-ergo,z3,cvc5'
        elif flag == '-wp-why3-config':
            path = Path(value).resolve()
            assert path.is_file() and captured.get(str(path)) == sha(path), path
            inputs[str(path)] = sha(path)
        elif flag == '-eva-msg-key':
            assert value == '-initial-state'  # Handled below as an explicit exception.
        elif flag == '-wp-prop':
            assert value == 'false_control', 'Only named false-post selection is supported'
        elif flag not in OUTPUT:
            assert value.isdigit() and 0 <= int(value) <= 64, (flag, value)
        # Frama-C requires equals spelling for a string starting with '-'.
        result += [flag + '=' + value] if flag == '-eva-msg-key' else [flag, value]
        i += 2
    if '-wp' in result:
        for flag, value in [('-wp-model', 'Typed'), ('-wp-par', '1'),
                            ('-wp-timeout', '1'), ('-wp-cache', 'none')]:
            assert result.count(flag) == 1 and result[result.index(flag) + 1] == value, flag
    return output_module.rewrite(result, out, HERE), inputs


def checked_original_sources(prefix, setup, inputs):
    # The importer deliberately symlinks unchanged original source files into
    # source-view. Validate the lexical view path AND its captured real target.
    paths = [Path(x) for x in prefix if x.endswith('.c')]
    view = (setup / 'source-view').absolute()
    assert paths and all(x.is_absolute() and '..' not in x.parts
                         and view in x.absolute().parents
                         and str(x.resolve()) in inputs
                         and sha(x) == inputs[str(x.resolve())] for x in paths)
    return paths


def manifest_digest(path, value, stem):
    if stem == 'inputs':
        digest = value
    else:
        assert stem == 'analysis-inputs' and isinstance(value, dict)
        assert set(value) == {'sha256', 'resolved_path'}
        assert str(Path(path).resolve()) == value['resolved_path'], path
        digest = value['sha256']
    assert isinstance(digest, str) and re.fullmatch(r'[0-9a-f]{64}', digest)
    return digest


def inspect_setup(setup, captured):
    run = json.loads((setup / 'run.json').read_text())
    assert run['mode'] == 'catalog-checked-integrated'
    assert run['source_mode'] == 'original-C with external project interfaces; original libc models retained'
    assert run['reviewed'] is False and run['accepted'] is False
    assert json.loads((setup / 'analysis.status.json').read_text()) == {'returncode': 0}
    inputs = {}
    for stem in ['inputs', 'analysis-inputs']:
        before = json.loads((setup / (stem + '-before.json')).read_text())
        after = json.loads((setup / (stem + '-after.json')).read_text())
        assert before == after, stem
        for path, value in before.items():
            digest = manifest_digest(path, value, stem)
            assert sha(path) == digest, path
            resolved = str(Path(path).resolve())
            assert captured.get(resolved) == digest, ('Outer capture omitted setup input', path)
            assert resolved not in inputs or inputs[resolved] == digest
            inputs[resolved] = digest
    consumption = json.loads((setup / 'resolved/project-consumption.json').read_text())
    assert consumption['body_source'] == 'original profile-resolved C, not a normalized-C reparse'
    interface = setup / 'resolved/project.acsl'
    assert consumption['interface_sha256'] == sha(interface)
    record = json.loads((setup / 'analysis.argv.json').read_text())
    assert set(record) == {'argv', 'cwd'}
    argv = record['argv']
    assert argv.count('-then') == 1 and argv[0] == 'frama-c'
    cut = argv.index('-then')
    assert argv[cut + 1:cut + 3] == ['-print', '-no-unicode']
    assert '-wp' not in argv and '-eva' not in argv and '-load' not in argv
    assert argv.count('-acsl-import') == 1
    assert Path(argv[argv.index('-acsl-import') + 1]).resolve() == interface
    prefix = argv[:cut]
    checked_original_sources(prefix, setup, inputs)
    assert Path(record['cwd']).resolve() == (setup / 'source-view/CycloneTCP').resolve()
    for name in ['run.json', 'analysis.status.json', 'analysis.argv.json', 'effective.c',
                 'analysis-audit.json', 'resolved/project-consumption.json', 'resolved/project.acsl',
                 'inputs-before.json', 'inputs-after.json',
                 'analysis-inputs-before.json', 'analysis-inputs-after.json']:
        path = (setup / name).resolve()
        assert captured.get(str(path)) == sha(path), ('Outer capture omitted setup receipt', path)
        inputs[str(path)] = sha(path)
    return prefix, record['cwd'], inputs, consumption


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--setup', type=Path, required=True)
    p.add_argument('--analysis', type=Path, required=True)
    p.add_argument('--capture', type=Path, required=True)
    p.add_argument('--out', type=Path, required=True)
    a = p.parse_args()
    setup, out = a.setup.resolve(), a.out.resolve()
    assert not out.exists() and 'specs' not in out.parts
    captured = json.loads((a.capture / 'inputs-before.json').read_text())
    prefix, cwd, inputs, consumption = inspect_setup(setup, captured)
    assert captured.get(str(a.analysis.resolve())) == sha(a.analysis)
    inputs[str(a.analysis.resolve())] = sha(a.analysis)
    inputs[str(Path(__file__).resolve())] = sha(__file__)
    assert captured.get(str(Path(__file__).resolve())) == sha(__file__)
    u = load_upstream()
    output_spec = importlib.util.spec_from_file_location('reuse_outputs', ADAPTER / 'upstream/output_paths.py')
    output_module = importlib.util.module_from_spec(output_spec)
    output_spec.loader.exec_module(output_module)
    args, explicit_inputs = checked_analysis(json.loads(a.analysis.read_text()),
        definition_names((setup / 'effective.c').read_text()), out, captured, output_module)
    inputs.update(explicit_inputs)
    for flag, name in [('-cache', 'cache'), ('-state', 'state'), ('-audit-prepare', 'analysis-audit.json')]:
        assert prefix.count(flag) == 1
        prefix[prefix.index(flag) + 1] = str(out / name)
    command = prefix + ['-then'] + args
    out.mkdir()
    write(out / 'reuse-inputs-before.json', inputs)
    write(out / 'analysis.argv.json', {'argv': command, 'cwd': cwd})
    try:
        with (out / 'analysis.log').open('xb') as stream:
            rc = subprocess.run(command, cwd=cwd, stdout=stream, stderr=subprocess.STDOUT,
                                timeout=100).returncode
        status = {'returncode': rc}
    except subprocess.TimeoutExpired:
        status = {'returncode': None, 'wall_timeout': 100}
    write(out / 'analysis.status.json', status)
    after = {path: sha(path) for path in inputs}
    write(out / 'reuse-inputs-after.json', after)
    assert after == inputs, 'Materialization/config inputs changed'
    audit = out / 'analysis-audit.json'
    dependencies_equal = None
    if audit.exists():
        expected = u.stable_dependencies(u.audit_sources(setup / 'analysis-audit.json', Path(cwd)))
        actual = u.stable_dependencies(u.audit_sources(audit, Path(cwd)))
        dependencies_equal = expected == actual
        assert dependencies_equal, 'Actual header dependencies changed'
    if status == {'returncode': 0}:
        assert dependencies_equal is True, 'Successful analysis missing dependency audit'
    write(out / 'reuse-run.json', {
        'mode': 'verified-original-body-materialization-reuse',
        'setup': str(setup), 'setup_run_sha256': sha(setup / 'run.json'),
        'catalog_normalization_rerun': False, 'saved_state_loaded': False,
        'source_mode': 'identical original-C frontend and external imported interfaces',
        'consumption': consumption, 'dependencies_equal': dependencies_equal,
        'analysis': status, 'reviewed': False, 'accepted': False, 'certified': False,
        'qualification': 'Setup binding is reused under exact hashes and outer runtime capture; read actual nonempty reports separately.'})
    os.sync()
    print(json.dumps(status))


if __name__ == '__main__':
    main()
