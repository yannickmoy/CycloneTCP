#!/usr/bin/env python3
"""Verify the boot setter's body, clock interface and context model assumptions.

Requires a fresh modular run using snmp-boot-setter-targets.json. The body
result remains conditional on WP's allocation-separation hypothesis; this
script checks that hypothesis for the recorded four-call context only.
"""
import argparse
import csv
import json
from pathlib import Path
import re
import shlex
import subprocess
import verify_response_body as v

ROOT = v.ROOT
CALLER = 'snmpAgentSetEngineBoots'
CLOCK = 'osGetSystemTime'
MUTEXES = ['osAcquireMutex', 'osReleaseMutex']
HEADER = ROOT/'proof/frama-c/models/snmp_boot_clock.h'


def check(directory, counts, rte):
    goals = json.loads((directory/'report.json').read_text())
    log = (directory/'command.log').read_text()
    schedules = re.findall(r'\[wp\] (\d+) goals? scheduled', log)
    if len(schedules) != 1 or len(goals) != int(schedules[0]):
        raise RuntimeError('Missing or inconsistent goal schedule')
    identities = {(g['goal'], g.get('behavior')) for g in goals}
    if len(identities) != len(goals) or not goals:
        raise RuntimeError('Empty or duplicate goal schedule')
    if any(g.get('smoke') or g['passed'] is not True or g['verdict'] != 'valid' for g in goals):
        raise RuntimeError('An obligation remains unresolved')
    actual = {f: sum(g['function'] == f for g in goals) for f in {g['function'] for g in goals}}
    if actual != counts:
        raise RuntimeError('Unexpected function/goal coverage: '+str(actual))
    for function in rte:
        if not any(g['function'] == function and '_assert_rte_' in g['goal'] for g in goals):
            raise RuntimeError('Missing runtime checks for '+function)
    if 'Statement specifications not yet supported' in log:
        raise RuntimeError('A statement contract was skipped')
    return actual


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--modular-run', type=Path, required=True)
    parser.add_argument('--out', type=Path, required=True)
    args = parser.parse_args()
    baseline, out = args.modular_run.resolve(), args.out.resolve()
    out.mkdir(parents=True, exist_ok=False)
    base = baseline/'snmp__snmp_agent.c'
    target = base/CALLER
    context = target/'eva'/CALLER
    fingerprint = json.loads((baseline/'run-inputs.json').read_text())['fingerprint']
    for root, key in [(ROOT, 'sha256'), (ROOT.parent/'Common', 'common_sha256')]:
        for name, expected in fingerprint[key].items():
            if v.digest(root/name) != expected:
                raise RuntimeError('Recorded modular input changed: '+name)
    modular = json.loads((target/'report.json').read_text())
    checks = [g for g in modular if 'call_osGetSystemTime_requires' in g['goal']]
    if len(checks) != 1 or checks[0]['passed'] is not True or checks[0]['verdict'] != 'valid':
        raise RuntimeError('The original-source clock precondition is not proved')
    v.write_json(out/'caller-precondition.json', checks)
    argv = shlex.split((target/'command.txt').read_text())
    if '-load' in argv or '-inline-calls' in argv:
        raise RuntimeError('Expected independent modular baseline')
    extra = {baseline/'run-inputs.json', target/'command.txt', target/'report.json',
             context/'command.txt', base/'native-command.txt', base/'config/net_config.h',
             Path(argv[argv.index('-wp-why3-config')+1])}
    before = v.inputs(extra)
    v.write_json(out/'inputs-before.json', before)
    v.verify.check_source(ROOT.parent/'Common')

    dependencies = out/'dependencies'
    cmd = list(argv)
    for flag in ['-wp-fct', '-rte-initialized']:
        cmd[cmd.index(flag)+1] = ','.join(MUTEXES+[CLOCK])
    for flag, name in [('-wp-report-json', 'report.json'), ('-wp-session', 'session')]:
        cmd[cmd.index(flag)+1] = str(dependencies/name)
    v.command_run(cmd, dependencies)
    dependency_counts = check(dependencies, {MUTEXES[0]: 1, MUTEXES[1]: 1, CLOCK: 2}, [CLOCK])

    source = HEADER.read_text()
    position = source.index('systime_t '+CLOCK+'(')
    start = source.rfind('/*@', 0, position)
    end = source.index('*/', start)+2
    if source[end:position].strip():
        raise RuntimeError('Clock contract boundary changed')
    text = source[:start]+'\n'*source[start:end].count('\n')+source[end:]
    if v.verify.tokens(source) != v.verify.tokens(text):
        raise RuntimeError('View changed executable tokens')
    view = out/'snmp_boot_clock.h'
    view.write_text(text)
    view_hash = v.digest(view)
    v.write_json(out/'view-map.json', {'source': str(HEADER), 'source_sha256': v.digest(HEADER),
                 'view_sha256': view_hash, 'removed_contract': source[start:end]})

    native = shlex.split((base/'native-command.txt').read_text())
    commands, preprocessed = [], []
    for header in [HEADER, view]:
        cmd = list(native)
        cmd[1:1] = ['-include', str(header)]
        subprocess.run(cmd, cwd=ROOT, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        commands.append(list(cmd))
        cmd.remove('-fsyntax-only')
        cmd[1:1] = ['-E', '-P']
        commands.append(cmd)
        preprocessed.append(subprocess.check_output(cmd, cwd=ROOT))
    if preprocessed[0] != preprocessed[1]:
        raise RuntimeError('Native preprocessing differs')
    v.write_json(out/'native-commands.json', commands)
    v.write_json(out/'native-result.json', {'preprocessing_identical': True})

    body = out/'body'
    body.mkdir()
    cmd = [s.replace(str(HEADER), str(view)) for s in argv]
    position = cmd.index('-then')
    cmd[position:position] = ['-inline-calls', CLOCK]
    for flag, name in [('-wp-report-json', 'report.json'), ('-wp-session', 'session')]:
        cmd[cmd.index(flag)+1] = str(body/name)
    parsed = cmd[:cmd.index('-then')]+['-print', '-ocode', str(body/'parsed.c')]
    v.command_run(parsed, body, 'parse')
    text = (body/'parsed.c').read_text()
    position = text.rindex('error_t '+CALLER+'(')
    text = text[position:text.index('\n}', position)+2]
    if 'requires' in text or 'ensures' in text:
        raise RuntimeError('Residual statement contract in caller body')
    v.command_run(cmd, body)
    body_counts = check(body, {CALLER: 57}, [CALLER])

    model = out/'model-preconditions'
    cmd = shlex.split((context/'command.txt').read_text())
    position = cmd.index('-then')
    cmd[position:position] = ['-wp', '-wp-fct', CALLER, '-wp-model', 'Bytes',
                             '-wp-check-memory-model', '-wp-prover', 'none', '-wp-gen',
                             '-wp-report-json', str(model/'generated-wp.json'),
                             '-wp-out', str(model/'wp-out')]
    cmd[cmd.index('-report-csv')+1] = str(model/'properties.csv')
    cmd[cmd.index('-save')+1] = str(model/'eva.sav')
    cmd += ['-print', '-ocode', str(model/'parsed.c')]
    v.command_run(cmd, model)
    with (model/'properties.csv').open() as stream:
        properties = list(csv.DictReader(stream, delimiter='\t'))
    calls = [p for p in properties if p['property kind'] == 'precondition of '+CALLER]
    separation = [p for p in calls if '\\separated' in p['property']]
    if len(calls) != 12 or len(separation) != 4 or any(p['status'] != 'Valid' for p in calls):
        raise RuntimeError('Caller model/input requirements are not all Valid')
    v.write_json(out/'context-call-checks.json', calls)
    after = v.inputs(extra)
    v.write_json(out/'inputs-after.json', after)
    if before != after or v.digest(view) != view_hash:
        raise RuntimeError('Inputs changed during verification')
    v.verify.check_source(ROOT.parent/'Common')
    result = {'body_goals': body_counts, 'dependency_goals': dependency_counts,
              'clock_call_preconditions_valid': 1, 'context_call_preconditions_valid': len(calls),
              'context_allocation_separation_checks_valid': len(separation), 'inputs_unchanged': True,
              'scope': 'Independent body obligations conditional on WP allocation separation; that additional condition is validated for the constructed context only. Modular return initialization remains open. Unsupported global WP guards, asynchronous ticks and other clock backends are not certified.'}
    v.write_json(out/'result.json', result)
    print(json.dumps(result))


if __name__ == '__main__':
    main()
