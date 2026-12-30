#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-2.0-or-later
"""Replay bounded NDP From checks with one constant-length site per input length.

Start from an Eva command emitted by verify_codebase.py for the chosen helper.
Only its entry source and output destinations change; feature/includes/models
and actual callee units are retained. This is bounded dependency evidence, not
an independent WP proof or coverage of every contract-allowed heap.
"""
import argparse
import csv
import hashlib
import json
from pathlib import Path
import shlex
import subprocess

ROOT = Path(__file__).resolve().parents[3]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--function', choices=['ndpGetOption', 'ndpCheckOptions'], required=True)
    parser.add_argument('--eva-command', type=Path, required=True)
    parser.add_argument('--capacity', type=int, default=512)
    parser.add_argument('--out', type=Path, required=True, help='New directory; never overwritten')
    parser.add_argument('--prepare-only', action='store_true')
    args = parser.parse_args()
    if not 1 <= args.capacity <= 1024:
        parser.error('Capacity must be between 1 and 1024')
    command = shlex.split(args.eva_command.read_text())
    if '-eva' not in command or '-load' in command:
        parser.error('Use a fresh Eva command, not a saved-state or WP command')
    entries = [i for i, x in enumerate(command) if Path(x).name == 'entry.c']
    if len(entries) != 1 or args.function not in ' '.join(command):
        parser.error('Expected exactly one generated entry.c for the chosen function')
    out = args.out.resolve()
    out.mkdir(parents=True, exist_ok=False)
    entry = out / 'entry.c'
    lines = ['/* Finite contexts: every length is retained, no assumes. */',
             '#include "ipv6/ndp_misc.c"', '#include <__fc_builtin.h>',
             'void proofEvaGeneratedEntry(void)', '{',
             f'  uint8_t bytes[{args.capacity}];',
             '  Frama_C_make_unknown((char *)bytes,sizeof(bytes));',
             f'  switch(Frama_C_interval(0,{args.capacity})) {{']
    for length in range(args.capacity + 1):
        extra = ',Frama_C_interval(0,255)' if args.function == 'ndpGetOption' else ''
        lines.append(f'  case {length}: {args.function}(bytes,{length}{extra}); break;')
    lines += ['  }', '}']
    entry.write_text('\n'.join(lines) + '\n')
    command[entries[0]] = str(entry)
    for option in ['-save', '-report-csv']:
        while option in command:
            i = command.index(option)
            del command[i:i+2]
    command += ['-then', '-from-verify-assigns', '-show-indirect-deps', '-deps',
                '-then', '-report', '-report-csv', str(out / 'properties.csv')]
    (out / 'command.txt').write_text(shlex.join(command) + '\n')
    (out / 'argv.json').write_text(json.dumps(command, indent=2) + '\n')
    metadata = {'scope': f'one separate initialized {args.capacity}-byte buffer; all lengths '
                        f'0..{args.capacity}; getter selector 0..255',
                'full_contract_certificate': False,
                'entry_sha256': hashlib.sha256(entry.read_bytes()).hexdigest(),
                'base_command_sha256': hashlib.sha256(args.eva_command.read_bytes()).hexdigest()}
    if args.prepare_only:
        print(shlex.join(command))
    else:
        metadata['frama_c'] = subprocess.check_output([command[0], '-version'], text=True).strip()
        try:
            with (out / 'proof.log').open('w') as stream:
                run = subprocess.run(command, cwd=ROOT, stdout=stream, stderr=subprocess.STDOUT, timeout=600)
            metadata['exit_code'] = run.returncode
        except subprocess.TimeoutExpired:
            metadata['status'] = 'wall_timeout'
        report = out / 'properties.csv'
        if report.exists():
            with report.open() as stream:
                rows = list(csv.DictReader(stream, delimiter='\t'))
            metadata['dependencies'] = [r for r in rows if r['function'] == args.function
                                         and r['property kind'] == 'from clause']
            metadata['unresolved_entry_checks'] = [r for r in rows if r['function'] == 'proofEvaGeneratedEntry'
                and r['property kind'] == 'precondition of ' + args.function and r['status'] != 'Valid']
        print(json.dumps(metadata, indent=2))
    (out / 'results.json').write_text(json.dumps(metadata, indent=2) + '\n')


if __name__ == '__main__':
    main()
