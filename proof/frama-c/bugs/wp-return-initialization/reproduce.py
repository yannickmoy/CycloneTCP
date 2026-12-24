#!/usr/bin/env python3
"""Retain modular WP, inlining and Eva+WP comparison logs; no external prover."""
import json
import hashlib
from pathlib import Path
import shlex
import subprocess

HERE = Path(__file__).resolve().parent
OUT = HERE / 'out'
OUT.mkdir(exist_ok=True)
results = {}
for name, model, inline, eva in [
    ('typed', 'Typed', False, False),
    ('bytes', 'Bytes', False, False),
    ('inline', 'Typed', True, False),
    ('eva-wp', 'Typed', False, True),
]:
    cmd = ['frama-c', str(HERE / 'repro.c'), '-machdep', 'x86_64']
    if inline:
        cmd += ['-inline-calls', 'draw', '-inline-stmt-contracts']
    if eva:
        cmd += ['-main', 'caller', '-then', '-rte', '-rte-select', 'caller,draw',
                '-rte-initialized', 'caller,draw', '-then', '-no-rte', '-eva', '-then']
    else:
        cmd += ['-then']
    cmd += ['-wp', '-wp-fct', 'caller,draw', '-wp-model', model,
            '-wp-prover', 'qed', '-wp-cache', 'none', '-wp-print',
            '-wp-report-json', str(OUT / (name + '.json'))]
    if not eva:
        cmd += ['-wp-rte', '-rte-initialized', 'caller,draw']
    (OUT / (name + '-command.txt')).write_text(shlex.join(cmd) + '\n')
    report = OUT / (name + '.json')
    report.unlink(missing_ok=True)
    proc = subprocess.run(cmd, text=True, capture_output=True, timeout=30)
    (OUT / (name + '.log')).write_text(proc.stdout + proc.stderr)
    goals = json.loads(report.read_text()) if report.exists() else []
    results[name] = {'exit_code': proc.returncode, 'reported_goals': len(goals),
                     'unproved': [g['goal'] for g in goals if not g['passed']]}
version = subprocess.check_output(['frama-c', '-version'], text=True).strip()
(OUT / 'results.json').write_text(json.dumps({
    'version': version, 'runs': results,
    'source_sha256': hashlib.sha256((HERE / 'repro.c').read_bytes()).hexdigest(),
    'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
}, indent=2) + '\n')
print(json.dumps(results, indent=2))
assert all(r['exit_code'] == 0 and r['reported_goals'] for r in results.values())
assert all(len(results[n]['unproved']) == 1 and
           results[n]['unproved'][0].endswith('caller_assert_rte_initialization')
           for n in ('typed', 'bytes'))
assert not results['inline']['unproved'] and not results['eva-wp']['unproved']
