#!/usr/bin/env python3
"""Check the SNMP response body and its modular interface obligations separately.

The caller contract stays intact. Only the already-checked overhead callee's
contracts are omitted from a temporary, C-equivalent view used for inlining.
This avoids unsupported generated statement contracts without assuming a result.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shlex
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / 'proof/frama-c'))
import verify

CALLER = 'snmpInitResponse'
CALLEE = 'snmpComputeMessageOverhead'
FILES = ('snmp/snmp_agent_message.c', 'snmp/snmp_agent_message.h')


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write_json(path, value):
    path.write_text(json.dumps(value, indent=2) + '\n')


def inputs(extra):
    paths = set(extra)
    for root in (ROOT, ROOT.parent/'Common', ROOT.parent/'CycloneCRYPTO', ROOT.parent/'CycloneSSL'):
        for directory, dirs, names in os.walk(root):
            dirs[:] = [n for n in dirs if not n.startswith('out-') and n not in ('.git', '.frama-c', '__pycache__')]
            for name in names:
                path = Path(directory)/name
                if path.suffix in ('.c', '.h', '.py', '.patch'):
                    paths.add(path)
    return {str(p): digest(p) for p in sorted(paths)}


def command_run(argv, directory, name='command', timeout=120):
    directory.mkdir(parents=True, exist_ok=True)
    write_json(directory/(name+'.json'), argv)
    (directory/(name+'.txt')).write_text(shlex.join(argv) + '\n')
    with (directory/(name+'.log')).open('w') as stream:
        result = subprocess.run(argv, cwd=ROOT, stdout=stream, stderr=subprocess.STDOUT, timeout=timeout)
    if result.returncode:
        raise RuntimeError(f'{name} failed: exit {result.returncode}')


def check_goals(directory, function):
    goals = json.loads((directory/'report.json').read_text())
    log = (directory/'command.log').read_text()
    schedules = re.findall(r'\[wp\] (\d+) goals? scheduled', log)
    if len(schedules) != 1 or len(goals) != int(schedules[0]):
        raise RuntimeError('Missing or inconsistent goal schedule')
    if not goals or any(g['function'] != function or not g['passed'] for g in goals):
        raise RuntimeError(f'Unresolved {function} obligations')
    if not any('_assert_rte_' in g['goal'] for g in goals):
        raise RuntimeError('Missing RTE schedule')
    if 'Statement specifications not yet supported' in log:
        raise RuntimeError('Skipped statement contract')
    return {'scheduled': len(goals), 'valid': len(goals)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--modular-run', type=Path, required=True)
    parser.add_argument('--out', type=Path, required=True)
    args = parser.parse_args()
    baseline = args.modular_run.resolve()
    out = args.out.resolve()
    out.mkdir(parents=True, exist_ok=False)
    target = baseline/'snmp__snmp_agent_message.c'/CALLER
    fingerprint = json.loads((baseline/'run-inputs.json').read_text())['fingerprint']
    for name in FILES:
        if digest(ROOT/name) != fingerprint['sha256'][name]:
            raise RuntimeError('Source changed since modular precondition checks: '+name)
    modular = json.loads((target/'report.json').read_text())
    checks = [g for g in modular if f'call_{CALLEE}_requires' in g['goal']]
    if len(checks) != 5 or not all(g['passed'] for g in checks):
        raise RuntimeError('All five callee preconditions must be proved on the original source')
    write_json(out/'caller-preconditions.json', checks)
    base_argv = shlex.split((target/'command.txt').read_text())
    if '-load' in base_argv or '-inline-calls' in base_argv:
        raise RuntimeError('Expected independent modular baseline')
    extra = {baseline/'run-inputs.json', target/'command.txt', target/'report.json',
             target.parent/'native-command.txt', target.parent/'config/net_config.h',
             Path(base_argv[base_argv.index('-wp-why3-config')+1])}
    before = inputs(extra)
    write_json(out/'inputs-before.json', before)
    verify.check_source(ROOT.parent/'Common')

    callee = out/'callee'
    argv = list(base_argv)
    for flag in ('-wp-fct', '-rte-initialized'):
        argv[argv.index(flag)+1] = CALLEE
    for flag, name in (('-wp-report-json', 'report.json'), ('-wp-session', 'session')):
        argv[argv.index(flag)+1] = str(callee/name)
    command_run(argv, callee)
    callee_result = check_goals(callee, CALLEE)

    view = out/'view'
    (view/'snmp').mkdir(parents=True)
    mapping = {}
    for name in FILES:
        source = (ROOT/name).read_text()
        position = source.index('error_t '+CALLEE+'(')
        start = source.rfind('/*@', 0, position)
        end = source.index('*/', start)+2
        if source[end:position].strip():
            raise RuntimeError('Callee contract boundary changed')
        contract = source[start:end]
        text = source[:start] + '\n'*contract.count('\n') + source[end:]
        if verify.tokens(source) != verify.tokens(text):
            raise RuntimeError('View changed C tokens')
        mapping[name] = {'original_sha256': digest(ROOT/name),
                         'callee_contract_sha256': hashlib.sha256(contract.encode()).hexdigest()}
        if name.endswith('.c'):
            position = source.index('error_t '+CALLER+'(')
            start = source.rfind('/*@', 0, position)
            contract = source[start:source.index('*/', start)+2]
            if contract not in text:
                raise RuntimeError('Caller contract changed in view')
            mapping[name]['caller_contract_sha256'] = hashlib.sha256(contract.encode()).hexdigest()
        (view/name).write_text(text)
        mapping[name]['view_sha256'] = digest(view/name)
    write_json(out/'view-map.json', mapping)
    view_hashes = {str(view/name): digest(view/name) for name in FILES}

    native = shlex.split((target.parent/'native-command.txt').read_text())
    native_commands, preprocessed = [], []
    for path, overlay in ((FILES[0], False), (str(view/FILES[0]), True)):
        argv = native[:-1]+[path]
        if overlay:
            argv[1:1] = ['-I'+str(view)]
        subprocess.run(argv, cwd=ROOT, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        native_commands.append(list(argv))
        argv.remove('-fsyntax-only')
        argv[1:1] = ['-E', '-P']
        preprocessed.append(subprocess.check_output(argv, cwd=ROOT))
        native_commands.append(argv)
    if preprocessed[0] != preprocessed[1]:
        raise RuntimeError('Native preprocessing differs')
    write_json(out/'native-commands.json', native_commands)
    write_json(out/'native-result.json', {'identical': True, 'sha256': hashlib.sha256(preprocessed[0]).hexdigest()})

    body = out/'body'
    body.mkdir()
    argv = list(base_argv)
    argv[argv.index(FILES[0])] = str(view/FILES[0])
    index = next(i for i, a in enumerate(argv) if a.startswith('-cpp-extra-args='))
    argv[index] = argv[index].replace('-cpp-extra-args=', '-cpp-extra-args=-I'+str(view)+' ')
    # The default cpp command prepends -I., which would defeat the overlay.
    argv[1:1] = ['-cpp-command', 'gcc -C -E', '-cpp-frama-c-compliant']
    index = argv.index('-then')
    argv[index:index] = ['-inline-calls', CALLEE]
    for flag, name in (('-wp-report-json', 'report.json'), ('-wp-session', 'session')):
        argv[argv.index(flag)+1] = str(body/name)
    parsed = argv[:argv.index('-then')]+['-print', '-ocode', str(body/'parsed.c')]
    command_run(parsed, body, 'parse')
    text = (body/'parsed.c').read_text()
    position = text.rindex('error_t '+CALLER+'(')
    text = text[position:text.index('\n}', position)+2]
    if 'requires' in text or 'ensures' in text:
        raise RuntimeError('Callee statement contract unexpectedly retained')
    command_run(argv, body)
    body_result = check_goals(body, CALLER)
    after = inputs(extra)
    write_json(out/'inputs-after.json', after)
    if before != after or view_hashes != {p: digest(Path(p)) for p in view_hashes}:
        raise RuntimeError('Inputs changed during verification')
    verify.check_source(ROOT.parent/'Common')
    write_json(out/'result.json', {'callee': callee_result, 'caller_body': body_result,
               'caller_preconditions_valid': len(checks), 'inputs_unchanged': True,
               'scope': 'Independent generated WP obligations with separately checked callee interface; unsupported global WP guard classes are not certified.'})
    print(json.dumps({'callee': callee_result, 'caller_body': body_result, 'caller_preconditions_valid': len(checks)}))


if __name__ == '__main__':
    main()
