#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-2.0-or-later
"""Replay the first TCP core proof batch, without changing production C."""
import argparse
import collections
import csv
import hashlib
import json
import os
import re
from pathlib import Path
import shlex
import shutil
import subprocess
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import verify

ROOT = verify.ROOT
FUNCTIONS = ('tcpIsPortInUse', 'tcpComputeWindowScaleFactor',
             'tcpIsDuplicateAck', 'tcpGetOption', 'tcpAddOption',
             'tcpUpdateSackBlocks')
UNITS = ('core/tcp.c', 'core/tcp_misc.c')
EVA = {'tcpGetOption': 'proofGetOption', 'tcpAddOption': 'proofAddOption',
       'tcpUpdateSackBlocks': 'proofSack'}
EXPECTED_RTE = {'tcpGetOption': 36, 'tcpAddOption': 27, 'tcpUpdateSackBlocks': 62}
RTE_KINDS = {'initialization', 'mem_access', 'signed_overflow', 'index_bound',
             'pointer_value', 'pointer_alignment'}


def check_eva(log_path, report, fn, entry):
    """Reject unknowns, assumed safety properties, missing coverage and alarms."""
    log = log_path.read_text()
    if '[eva:alarm]' in log or 'Warning:' in log or 'User Error:' in log:
        raise RuntimeError('Eva emitted an alarm/warning/error: ' + fn)
    if log.count('====== ANALYSIS SUMMARY ======') != 1:
        raise RuntimeError('Missing or repeated Eva analysis summary')
    if 'No errors or warnings raised during the analysis.' not in log:
        raise RuntimeError('Eva did not report a clean analysis')
    if f'Values at end of function {fn}:' not in log:
        raise RuntimeError('Target function was not analyzed: ' + fn)
    coverage = re.search(r'(\d+) functions analyzed .*?In these functions, (\d+) statements reached \(out of (\d+)\): 100% coverage', log, re.S)
    if not coverage or int(coverage[1]) != 2 or int(coverage[2]) == 0 or coverage[2] != coverage[3]:
        raise RuntimeError('Incomplete or unexpected reached-function coverage')
    with report.open() as stream:
        rows = list(csv.DictReader(stream, delimiter='\t'))
    if not rows or set(rows[0]) != {'directory', 'file', 'line', 'function', 'property kind', 'status', 'property'}:
        raise RuntimeError('Empty or malformed Eva property report')
    relevant = [row for row in rows if row['function'] in {fn, entry}]
    # Eva does not prove frame clauses or termination. Do not count them.
    checked = [row for row in relevant if row['property kind'] not in
               {'assigns clause', 'from clause', 'loop assigns', 'loop variant'}]
    if not checked or any(row['status'] != 'Valid' for row in checked):
        raise RuntimeError('Unproved Eva properties for ' + fn)
    target = [row for row in checked if row['function'] == fn]
    kinds = collections.Counter(row['property kind'] for row in target)
    if not all(kinds[k] for k in ('initialization', 'mem_access', 'precondition', 'postcondition', 'loop invariant')):
        raise RuntimeError('Missing RTE/contract coverage for ' + fn)
    if not any(row['function'] == entry and row['property kind'] == 'precondition of ' + fn for row in checked):
        raise RuntimeError('Missing reachable caller preconditions for ' + fn)
    if sum(kinds[k] for k in RTE_KINDS) != EXPECTED_RTE[fn]:
        raise RuntimeError('Unexpected number of generated RTE properties for ' + fn)
    return {'engine': 'Eva', 'rte_properties': sum(kinds[k] for k in RTE_KINDS),
            'target_properties': len(target), 'checked_properties_with_harness': len(checked),
            'reached_statements_with_harness': int(coverage[2]),
            'unproved_rte_properties': 0, 'frame_and_termination_proved': False}



def check_native(common, out, env):
    flags = ['-std=c11', '-I' + str(common), '-I.',
             '-Iproof/frama-c/tcp/config', '-Iproof/frama-c/config']
    checked = {}
    for unit in UNITS:
        baseline = out / ('baseline-' + Path(unit).name)
        baseline.write_text(verify.approved_baseline.expected_source(ROOT, unit))
        def preprocess(source):
            return verify.run(['gcc', *flags, '-E', '-P', str(source)], cwd=ROOT,
                              env=env, stdout=subprocess.PIPE).stdout
        before, after = preprocess(baseline), preprocess(unit)
        if before != after:
            raise RuntimeError('Native preprocessed C differs from upstream: ' + unit)
        verify.run(['gcc', *flags, '-fsyntax-only', unit], cwd=ROOT, env=env)
        checked[unit] = hashlib.sha256(after.encode()).hexdigest()
    layout = '#include "core/net.h"\n' + '\n'.join([
        '_Static_assert(sizeof(TcpHeader) == 20, "header size");',
        '_Static_assert(_Alignof(TcpHeader) == 1, "header alignment");',
        '_Static_assert(offsetof(TcpHeader, options) == 20, "options offset");',
        '_Static_assert(sizeof(TcpOption) == 2, "option size");',
        '_Static_assert(_Alignof(TcpOption) == 1, "option alignment");',
        '_Static_assert(sizeof(TcpSackBlock) == 8, "SACK size");']) + '\n'
    (out / 'layout.c').write_text(layout)
    verify.run(['gcc', *flags, '-fsyntax-only', str(out / 'layout.c')], cwd=ROOT, env=env)
    return {'preprocessed_sha256': checked, 'byte_identical_to_corrected_baseline': True,
            'c11_syntax': 'passed', 'packed_layout': 'passed'}


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--common', type=Path, default=ROOT.parent / 'Common')
    ap.add_argument('--out', type=Path, default=HERE / 'out')
    ap.add_argument('--functions', nargs='+', choices=FUNCTIONS, default=list(FUNCTIONS))
    ap.add_argument('--timeout', type=int, default=10)
    ap.add_argument('--smoke', action='store_true')
    args = ap.parse_args()
    common, out = args.common.resolve(), args.out.resolve()
    out.mkdir(parents=True, exist_ok=True)
    summary = out / 'summary.json'
    if summary.exists():
        summary.unlink()
    verify.check_source(common)
    env = os.environ.copy()
    extra = [ROOT.parent / '.proof-tools/bin', Path.home() / '.opam/default/bin']
    env['PATH'] = os.pathsep.join(map(str, extra)) + os.pathsep + env['PATH']
    for tool in ('frama-c', 'why3', 'alt-ergo', 'z3', 'cvc5', 'gcc'):
        if not shutil.which(tool, path=env['PATH']):
            raise RuntimeError('Missing tool: ' + tool)
    version = verify.output(['frama-c', '-version'], env=env)
    if version != '33.0 (Arsenic)':
        raise RuntimeError('Expected Frama-C 33.0 (Arsenic), got ' + version)
    config = out / 'why3.conf'
    config.write_text('[main]\nmagic = 14\n')
    with (out / 'prover-detection.log').open('w') as log:
        verify.run(['why3', 'config', 'detect', '-C', str(config)], env=env, stdout=log)
    native = check_native(common, out, env)
    major = verify.output(['gcc', '-dumpversion'], env=env).split('.')[0]
    cpp = shlex.join([f'-D__GNUC__={major}', '-I' + str(common), '-I.',
                      '-Iproof/frama-c/tcp/config', '-Iproof/frama-c/config',
                      '-include', str(common / 'error.h'), '-include', 'strings.h'])
    inputs = list(UNITS) + ['core/tcp.h', 'core/tcp_misc.h', 'core/socket.h',
              'core/net.h', 'proof/frama-c/strategies.c',
              'proof/frama-c/tcp/config/net_config.h',
              'proof/frama-c/config/net_config.h', 'proof/frama-c/config/os_port_config.h',
              'proof/frama-c/tcp/harness.c', 'proof/frama-c/tcp/verify_tcp.py',
              'proof/frama-c/verify.py']
    inputs += verify.approved_baseline.INPUTS
    hashes = {name: hashlib.sha256((ROOT / name).read_bytes()).hexdigest() for name in inputs}
    results, failures = {}, []
    for fn in args.functions:
        report = out / (fn + ('.csv' if fn in EVA else '.json'))
        if report.exists():
            report.unlink()
        cmd = ['frama-c', '-wp-why3-config', str(config), '-machdep', 'x86_64',
               '-cpp-extra-args=' + cpp, 'proof/frama-c/strategies.c',
               UNITS[0] if fn == 'tcpIsPortInUse' else UNITS[1],
               '-then', '-wp', '-wp-rte', '-wp-fct', fn, '-warn-invalid-pointer',
               '-rte-initialized', fn, '-wp-literals', '-wp-no-init-summarize-array',
               '-wp-split', '-wp-no-pruning', '-wp-prover', verify.WP_PROVERS,
               '-wp-strategy', 'Memory', '-wp-script', 'dry',
               '-wp-session', str(out / 'session'), '-wp-cache', 'none',
               '-wp-par', '4', '-wp-timeout', str(args.timeout),
               '-wp-report-json', str(report)]
        if fn in EVA:
            cmd = ['frama-c', '-machdep', 'x86_64', '-cpp-extra-args=' + cpp,
                   'core/tcp_misc.c', 'proof/frama-c/tcp/harness.c',
                   '-then', '-warn-invalid-pointer', '-rte', '-rte-select', fn,
                   '-rte-initialized', fn, '-then', '-no-rte', '-main', EVA[fn],
                   '-eva', '-eva-precision', '4', '-eva-slevel', '20000',
                   '-eva-domains', 'cvalue,equality,symbolic-locations,octagon',
                   '-eva-split-limit', '1000', '-eva-alloc-builtin', 'fresh',
                   '-report', '-report-csv', str(report)]
        if args.smoke and fn not in EVA:
            cmd += ['-wp-smoke-tests', '-wp-smoke-timeout', '2']
        (out / (fn + '.command.txt')).write_text(shlex.join(cmd) + '\n')
        print(f'Proving {fn}; log: {out / (fn + ".log")}', flush=True)
        try:
            with (out / (fn + '.log')).open('w') as log:
                verify.run(cmd, cwd=ROOT, env=env, stdout=log, stderr=subprocess.STDOUT)
            if fn in EVA:
                results[fn] = check_eva(out / (fn + '.log'), report, fn, EVA[fn])
            else:
                counts, rte = verify.check_report(report, {fn})
                results[fn] = {'engine': 'WP', 'goals': counts[fn], 'rte_subgoals': rte[fn]}
            results[fn]['report_sha256'] = hashlib.sha256(report.read_bytes()).hexdigest()
            print(f'PASS {fn}: {results[fn]}', flush=True)
        except (RuntimeError, subprocess.CalledProcessError) as exc:
            failures.append(fn)
            print(f'FAIL {fn}: {exc}', flush=True)
    for name, digest in hashes.items():
        if hashlib.sha256((ROOT / name).read_bytes()).hexdigest() != digest:
            raise RuntimeError('Source changed during proof: ' + name)
    if failures:
        raise RuntimeError('Unproved functions: ' + ', '.join(failures))
    summary.write_text(json.dumps({
        'frama_c': version, 'cyclonetcp_base': verify.BASE, 'common_base': verify.COMMON_BASE,
        'machdep': 'x86_64', 'functions': results, 'sha256': hashes,
        'native_validation': native,
        'tools': {tool: verify.output([tool, '--version'], env=env).splitlines()[0]
                  for tool in ('gcc', 'why3', 'alt-ergo', 'z3', 'cvc5')},
        'complete_batch': set(args.functions) == set(FUNCTIONS),
        'complete_tcp_core': False,
        'configuration': {'TCP_SUPPORT': 'ENABLED', 'IPV4_SUPPORT': 'ENABLED',
                          'TCP_WINDOW_SCALE_SUPPORT': 'ENABLED', 'TCP_SACK_SUPPORT': 'ENABLED',
                          'TCP_CONGEST_CONTROL_SUPPORT': 'ENABLED', 'TCP_TRACE_LEVEL': 0}
    }, indent=2) + '\n')
    print(f'PASS: {len(results)}/{len(FUNCTIONS)} functions in the TCP proof batch')


if __name__ == '__main__':
    try:
        main()
    except (RuntimeError, subprocess.CalledProcessError, OSError, ValueError) as exc:
        print('FAIL: ' + str(exc), file=sys.stderr)
        sys.exit(1)
