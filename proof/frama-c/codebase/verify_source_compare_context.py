#!/usr/bin/env python3
"""Replay the source-list comparison context with Eva and WP in one process.

Frama-C 33.0 does not restore this custom strategy registration from an Eva
save. Keep registration, actual-body dependency analysis, and WP in one process.
This is bounded context evidence, separate from independent caller/callee WP.
"""
import argparse
import collections
import csv
import json
from pathlib import Path
import shlex

import verify_response_body as evidence

ROOT = Path(__file__).resolve().parents[3]
FUNCTIONS = ('ipv4CompareSrcAddrLists', 'ipv4FindSrcAddr', 'proofEvaGeneratedEntry')


def set_option(command, option, value):
    if option in command:
        command[command.index(option) + 1] = str(value)
    else:
        command.extend((option, str(value)))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--run', type=Path, required=True)
    parser.add_argument('--out', type=Path, required=True)
    args = parser.parse_args()
    run = args.run.resolve()
    out = args.out.resolve()
    base = run / 'ipv4__ipv4_multicast.c'
    context = base / FUNCTIONS[0] / 'eva' / FUNCTIONS[0]
    eva_command = context / 'command.txt'
    wp_command = context / 'combined/command.txt'
    extra = {eva_command, wp_command, base / 'config/net_config.h'}
    out.mkdir(parents=True, exist_ok=False)
    before = evidence.inputs(extra)
    evidence.write_json(out / 'inputs-before.json', before)
    success = False
    try:
        command = shlex.split(eva_command.read_text())
        set_option(command, '-report-csv', out / 'eva-properties.csv')
        set_option(command, '-save', out / 'eva.sav')
        set_option(command, '-rte-select', ','.join(FUNCTIONS[:2]))
        set_option(command, '-rte-initialized', ','.join(FUNCTIONS[:2]))
        index = command.index('-eva')
        command[index:index] = ['-deps', '-show-indirect-deps', '-from-verify-assigns']
        tail = shlex.split(wp_command.read_text())
        tail = tail[tail.index('-no-eva'):]
        set_option(tail, '-wp-fct', ','.join(FUNCTIONS))
        set_option(tail, '-wp-prover', 'tip,alt-ergo,z3,cvc5')
        set_option(tail, '-wp-strategy', 'SourceMembership')
        set_option(tail, '-wp-script', 'init')
        set_option(tail, '-wp-report-json', out / 'report.json')
        set_option(tail, '-wp-session', out / 'session')
        set_option(tail, '-report-csv', out / 'properties.csv')
        # A newly appended option must precede the final report stage.
        if tail.index('-wp-strategy') > tail.index('-then'):
            index = tail.index('-wp-strategy')
            strategy = tail[index:index + 2]
            del tail[index:index + 2]
            index = tail.index('-then')
            tail[index:index] = strategy
        evidence.command_run(command + ['-then'] + tail, out)
        goals = json.loads((out / 'report.json').read_text())
        identities = {(g['goal'], g.get('behavior')) for g in goals}
        if not goals or len(identities) != len(goals) or not all(g['passed'] for g in goals):
            raise RuntimeError('The complete scheduled context proof did not pass')
        if {g['function'] for g in goals} != set(FUNCTIONS):
            raise RuntimeError('Unexpected context goal coverage')
        with (out / 'properties.csv').open() as stream:
            rows = list(csv.DictReader(stream, delimiter='\t'))
        selected = [row for row in rows if row['function'] in FUNCTIONS]
        if not selected or any(row['status'] != 'Valid' for row in selected):
            raise RuntimeError('A selected caller, callee, or control property is not Valid')
        result = {
            'scope': 'bounded constructed context; independent proof is separate',
            'scheduled_goals': len(goals),
            'properties': selected,
            'property_counts': dict(collections.Counter(row['function'] for row in selected)),
        }
        evidence.write_json(out / 'result.json', result)
        success = True
    finally:
        after = evidence.inputs(extra)
        unchanged = before == after
        evidence.write_json(out / 'inputs-after.json', after)
        evidence.write_json(out / 'status.json', {'inputs_unchanged': unchanged, 'passed': success and unchanged})
        if not unchanged:
            raise RuntimeError('Inputs changed during the context proof')
    print(json.dumps({'context_goals': len(goals), 'all_selected_properties': 'Valid'}))


if __name__ == '__main__':
    main()
