#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-2.0-or-later
"""Replay annotated core functions or audit every function; incomplete means failure."""
import argparse
import collections
import concurrent.futures
import hashlib
import json
import os
from pathlib import Path
import re
import shlex
import signal
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import verify
from inventory import source_inventory, definitions
sys.path.insert(0, str(HERE.parent / 'tcp'))
import verify_tcp

ROOT = verify.ROOT


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def check_report(path, expected, allow_no_rte=(), scheduled=None):
    goals = json.loads(path.read_text())
    if not isinstance(goals, list) or not goals:
        raise ValueError('Missing proof obligations')
    ids = [g.get('goal') for g in goals]
    if any(not isinstance(key, str) for key in ids) or len(set(ids)) != len(ids):
        raise ValueError('Missing or duplicate goal identifier')
    if scheduled is not None and len(goals) != scheduled:
        raise ValueError('Report does not contain every scheduled goal')
    counts, rte, failures = collections.Counter(), collections.Counter(), []
    for goal in goals:
        if goal.get('smoke'):
            if goal.get('passed') is not True: failures.append(goal.get('goal'))
            continue
        name = goal.get('function')
        if name not in expected: raise ValueError('Unexpected function: ' + str(name))
        counts[name] += 1
        rte[name] += '_assert_rte_' in goal.get('goal', '')
        if goal.get('passed') is not True or goal.get('verdict') != 'valid':
            failures.append(goal.get('goal', '<unnamed>'))
    for name in expected:
        if not counts[name] or (not rte[name] and name not in allow_no_rte):
            raise ValueError('Missing function/RTE coverage: ' + name)
    return dict(counts), dict(rte), failures


def coverage_complete(inventory, results):
    expected = {f['name'] for f in inventory['functions']}
    return (set(results) == expected and
            all(r.get('status') == 'proved' for r in results.values()))


BLOCKING_WARNINGS = ['might be unsound', 'Degenerated', "Neither code nor specification",
                     "No 'assigns' specification", 'Memory model hypotheses']


def run_proof_process(cmd, root, env, log, limit, fail_fast=False):
    """Stop only our own process group; categorical blockers can never pass."""
    with log.open('w') as stream:
        proc = subprocess.Popen(cmd, cwd=root, env=env, stdout=stream,
                                stderr=subprocess.STDOUT, start_new_session=True)
        deadline = time.monotonic() + limit
        blocked, timed_out = [], False
        try:
            while proc.poll() is None:
                if fail_fast:
                    text = log.read_text(errors='replace')
                    blocked = [needle for needle in BLOCKING_WARNINGS if needle in text]
                timed_out = time.monotonic() >= deadline
                if blocked or timed_out:
                    try: os.killpg(proc.pid, signal.SIGKILL)
                    except ProcessLookupError: pass
                    proc.wait()
                    break
                time.sleep(0.1)
            return proc.returncode, blocked, timed_out
        finally:
            if proc.poll() is None:
                try: os.killpg(proc.pid, signal.SIGKILL)
                except ProcessLookupError: pass
                proc.wait()


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--common', type=Path, default=ROOT.parent / 'Common')
    ap.add_argument('--out', type=Path, default=HERE / 'out')
    ap.add_argument('--functions', nargs='+')
    ap.add_argument('--retry-all', action='store_true', help='retry every core function with SMT, retaining every failure')
    ap.add_argument('--audit-all', action='store_true', help='attempt every core function with Qed; not a positive proof certificate')
    ap.add_argument('--jobs', type=int, default=2)
    ap.add_argument('--timeout', type=int, default=5)
    ap.add_argument('--wall-timeout', type=int, default=90)
    args = ap.parse_args()
    out, common = args.out.resolve(), args.common.resolve()
    out.mkdir(parents=True, exist_ok=True)
    summary = out / 'summary.json'
    summary.unlink(missing_ok=True)
    verify.check_source(common)
    common_hashes = verify.common_snapshot(common)
    env = os.environ.copy()
    env['PATH'] = os.pathsep.join(map(str, [ROOT.parent / '.proof-tools/bin', Path.home() / '.opam/default/bin'])) + os.pathsep + env['PATH']
    if verify.output(['frama-c', '-version'], env=env) != '33.0 (Arsenic)':
        raise ValueError('Expected Frama-C 33.0 (Arsenic)')
    cvc5_version = verify.output(['cvc5', '--version'], env=env).splitlines()[0]
    inv = source_inventory()
    declared = {t['name']: t for t in json.loads((HERE / 'targets.json').read_text())}
    all_names = {f['name']: f for f in inv['functions']}
    selected = args.functions or (list(all_names) if (args.audit_all or args.retry_all) else list(declared))
    if not set(selected) <= all_names.keys(): raise ValueError('Unknown core function')
    if not (args.audit_all or args.retry_all) and not set(selected) <= declared.keys(): raise ValueError('Function has no annotated proof target; use --audit-all')
    config = out / 'why3.conf'
    config.write_text('[main]\nmagic = 14\n')
    with (out / 'prover-detection.log').open('w') as stream:
        verify.run(['why3', 'config', 'detect', '-C', str(config)], env=env, stdout=stream)
    cpp = shlex.join(['-D__GNUC__=' + verify.output(['gcc', '-dumpversion'], env=env).split('.')[0],
                     '-U__linux__', '-U__FreeBSD__', '-I' + str(common), '-I.',
                     '-Iproof/frama-c/core/config', '-Iproof/frama-c/config',
                     '-include', str(common / 'error.h'), '-include', 'strings.h'])
    inputs = list(inv['sources']) + [str(p.relative_to(ROOT)) for p in HERE.rglob('*')
               if p.is_file() and p.suffix in {'.py', '.c', '.h'}
               and not any(part.startswith('out') or part == '__pycache__' for part in p.relative_to(HERE).parts)]
    inputs += ['proof/frama-c/core/targets.json', 'proof/frama-c/strategies.c',
               'proof/frama-c/config/net_config.h', 'proof/frama-c/config/os_port_config.h',
               'proof/frama-c/tcp/config/net_config.h', 'proof/frama-c/verify.py',
               'proof/frama-c/tcp/harness.c', 'proof/frama-c/tcp/verify_tcp.py']
    inputs += verify.approved_baseline.INPUTS
    hashes = {name: digest(ROOT / name) for name in inputs}
    (out / 'inventory.json').write_text(json.dumps(inv, indent=2) + '\n')

    def run_one(name):
        item = declared.get(name, {'file': all_names[name]['file'], 'units': [], 'inline': []})
        folder = out / name
        folder.mkdir(exist_ok=True)
        eva = item.get('engine') == 'Eva' and not args.audit_all
        report, log = folder / ('report.csv' if eva else 'report.json'), folder / 'proof.log'
        report.unlink(missing_ok=True)
        units = [item['file']] + item['units']
        units = list(dict.fromkeys(str(common / Path(u).name) if u.startswith('../Common/') else u for u in units))
        cmd = ['frama-c', '-wp-why3-config', str(config), '-machdep', 'x86_64',
               '-cpp-extra-args=' + cpp, *units, 'proof/frama-c/strategies.c',
               'proof/frama-c/core/strategies.c']
        if item['inline']:
            cmd += ['-inline-calls', ','.join(item['inline']), '-inline-stmt-contracts']
        cmd += ['-then', '-wp', '-wp-rte', '-wp-fct', name, '-rte-initialized',
                ','.join([name] + item['inline']), '-warn-invalid-pointer',
                '-wp-no-init-const', '-wp-no-init-summarize-array', '-wp-literals',
                '-wp-split', '-wp-no-pruning', '-wp-cache', 'none', '-wp-par', '2',
                '-wp-timeout', str(args.timeout), '-wp-report-json', str(report),
                '-wp-session', str(folder / 'session'), '-wp-script', 'dry',
                '-wp-prover', 'qed' if args.audit_all else verify.WP_PROVERS,
                '-wp-strategy', item.get('strategy', 'Memory')]
        if item.get('model'): cmd += ['-wp-model', item['model']]
        if eva:
            cmd = ['frama-c', '-machdep', 'x86_64', '-cpp-extra-args=' + cpp,
                   item['file'], 'proof/frama-c/tcp/harness.c',
                   '-then', '-warn-invalid-pointer', '-rte', '-rte-select', name,
                   '-rte-initialized', name, '-then', '-no-rte', '-main', item['entry'],
                   '-eva', '-eva-precision', '4', '-eva-slevel', '20000',
                   '-eva-domains', 'cvalue,equality,symbolic-locations,octagon',
                   '-eva-split-limit', '1000', '-eva-alloc-builtin', 'fresh',
                   '-report', '-report-csv', str(report)]
        (folder / 'command.txt').write_text(shlex.join(cmd) + '\n')
        result = {'file': item['file'], 'mode': 'audit' if args.audit_all else 'proof',
                  'status': 'unproved', 'report': str(report.relative_to(out))}
        start = time.monotonic()
        try:
            code, blockers, timed_out = run_proof_process(
                cmd, ROOT, env, log, args.wall_timeout, args.retry_all and name not in declared)
            result['exit_code'] = code
            if blockers:
                result.update(status='blocked', model_or_dependency_warnings=blockers)
            elif timed_out: result['status'] = 'wall_timeout'
            elif code: result['status'] = 'tool_error'
            elif eva:
                result.update(verify_tcp.check_eva(log, report, name, item['entry']))
                result.update(status='proved', report_sha256=digest(report))
            elif report.exists():
                text = log.read_text()
                scheduled = re.findall(r'\[wp\] (\d+) goals? scheduled', text)
                if len(scheduled) != 1: raise ValueError('Missing or repeated WP schedule')
                counts, rte, failures = check_report(report, {name}, {name} if item.get('allow_no_rte') else set(), int(scheduled[0]))
                result.update(goals=counts[name], rte_subgoals=rte.get(name, 0), unproved_goals=failures,
                              report_sha256=digest(report))
                unsafe = [needle for needle in BLOCKING_WARNINGS if needle in text]
                result['model_or_dependency_warnings'] = unsafe
                if not failures and not unsafe:
                    result['status'] = ('audit_discharged' if args.audit_all else
                                        'proved' if name in declared else 'unreviewed_target')
            else: result['status'] = 'missing_report'
        except subprocess.TimeoutExpired:
            result['status'] = 'wall_timeout'
        except (ValueError, RuntimeError, KeyError) as error:
            result['status'] = 'invalid_report'; result['error'] = str(error)
        result['seconds'] = round(time.monotonic() - start, 2)
        (folder / 'result.json').write_text(json.dumps(result, indent=2) + '\n')
        print(name + ': ' + result['status'], flush=True)
        return name, result

    with concurrent.futures.ThreadPoolExecutor(max_workers=args.jobs) as pool:
        results = dict(pool.map(run_one, selected))
    for name, old in hashes.items():
        if digest(ROOT / name) != old: raise ValueError('Source changed during proof: ' + name)
    verify.check_common_snapshot(common, common_hashes)
    complete = coverage_complete(inv, results)
    result = {'frama_c': '33.0 (Arsenic)', 'common_base': verify.COMMON_BASE,
              'provers': 'qed' if args.audit_all else verify.WP_PROVERS, 'cvc5': cvc5_version,
              'common_sha256': common_hashes, 'configuration': 'feature-enabled x86_64/no-RTOS bare-metal clock',
              'function_count': inv['function_count'], 'selected_count': len(selected),
              'complete_core': complete, 'sha256': hashes, 'results': results,
              'unselected': sorted(set(all_names) - set(selected))}
    summary.write_text(json.dumps(result, indent=2) + '\n')
    print('Complete core proof: ' + str(complete), flush=True)
    # A default subset or an audit never masquerades as directory completion.
    return 0 if complete else 1


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (ValueError, RuntimeError, subprocess.CalledProcessError, OSError) as exc:
        print('FAIL: ' + str(exc), file=sys.stderr)
        sys.exit(1)
