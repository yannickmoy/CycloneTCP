#!/usr/bin/env python3
"""Replay finite-code decoder contexts with Eva and WP in one process.

Frama-C 33 does not serialize custom WP strategy registration in Eva saves.
Independent WP results are separate; this driver checks actual-body contexts,
From clauses, the complete scheduled context goals, and every selected control.
"""
import argparse
import collections
import csv
import json
from pathlib import Path
import shlex

import verify_response_body as evidence

TARGETS = (
    ('igmp/igmp_common.c', 'igmpDecodeFloatingPointValue', 'DecodeByte'),
    ('mld/mld_common.c', 'mldDecodeFloatingPointValue8', 'DecodeByte'),
    ('mld/mld_common.c', 'mldDecodeFloatingPointValue16', 'DecodeWord'),
)


def set_option(command, option, value):
    if option in command:
        command[command.index(option) + 1] = str(value)
    else:
        position = command.index('-then') if '-then' in command else len(command)
        command[position:position] = [option, str(value)]


def replay(run, directory, source, function, strategy):
    base = run / source.replace('/', '__')
    context = base / function / 'eva' / function
    eva_file = context / 'command.txt'
    wp_file = context / 'combined/command.txt'
    command = shlex.split(eva_file.read_text())
    tail = shlex.split(wp_file.read_text())
    extra = {eva_file, wp_file, base / 'config/net_config.h', run / 'why3.conf'}
    extra.update(Path(argument).resolve() for argument in command
                 if argument.endswith('.c') and Path(argument).is_file())
    directory.mkdir()
    before = evidence.inputs(extra)
    evidence.write_json(directory / 'inputs-before.json', before)
    passed = False
    try:
        set_option(command, '-report-csv', directory / 'eva-properties.csv')
        set_option(command, '-save', directory / 'eva.sav')
        index = command.index('-eva')
        command[index:index] = ['-deps', '-show-indirect-deps', '-from-verify-assigns']
        tail = tail[tail.index('-no-eva'):]
        set_option(tail, '-wp-fct', function)
        set_option(tail, '-wp-prover', 'tip,alt-ergo,z3,cvc5')
        set_option(tail, '-wp-strategy', strategy)
        set_option(tail, '-wp-script', 'init')
        set_option(tail, '-wp-report-json', directory / 'report.json')
        set_option(tail, '-wp-session', directory / 'session')
        set_option(tail, '-report-csv', directory / 'properties.csv')
        evidence.command_run(command + ['-then'] + tail, directory, timeout=180)
        goals = json.loads((directory / 'report.json').read_text())
        identities = {(goal['goal'], goal.get('behavior')) for goal in goals}
        if not goals or len(identities) != len(goals) or not all(goal['passed'] for goal in goals):
            raise RuntimeError('The complete scheduled context proof did not pass')
        if {goal['function'] for goal in goals} != {function}:
            raise RuntimeError('Unexpected context goal coverage')
        with (directory / 'properties.csv').open() as stream:
            rows = list(csv.DictReader(stream, delimiter='\t'))
        selected = [row for row in rows if row['function'] in (function, 'proofEvaGeneratedEntry')]
        if not selected or any(row['status'] != 'Valid' for row in selected):
            raise RuntimeError('A target, dependency, caller or control property is not Valid')
        result = {
            'scope': 'constructed scalar input context; independent proof is separate',
            'function': function,
            'scheduled_goals': len(goals),
            'properties': selected,
            'property_counts': dict(collections.Counter(row['function'] for row in selected)),
        }
        evidence.write_json(directory / 'result.json', result)
        passed = True
    finally:
        after = evidence.inputs(extra)
        unchanged = before == after
        evidence.write_json(directory / 'inputs-after.json', after)
        evidence.write_json(directory / 'status.json', {'inputs_unchanged': unchanged, 'passed': passed and unchanged})
        if not unchanged:
            raise RuntimeError('Inputs changed during the context proof')
    return {'function': function, 'scheduled_goals': len(goals), 'all_selected_properties': 'Valid'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--run', type=Path, required=True)
    parser.add_argument('--out', type=Path, required=True)
    args = parser.parse_args()
    out = args.out.resolve()
    out.mkdir(parents=True, exist_ok=False)
    results = []
    for source, function, strategy in TARGETS:
        result = replay(args.run.resolve(), out / function, source, function, strategy)
        results.append(result)
        print(json.dumps(result), flush=True)
    evidence.write_json(out / 'summary.json', results)


if __name__ == '__main__':
    main()
