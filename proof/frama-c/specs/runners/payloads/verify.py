#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-2.0-or-later
"""Replay the HTTP utility proof; reject missing or unproved obligations."""
import argparse
import collections
import hashlib
import json
import os
from pathlib import Path
import re
import shlex
import shutil
import subprocess
import sys
import approved_baseline
import proof_policy as policy

ROOT = Path(__file__).resolve().parents[2]
BASE = '28b61194d167b9abc157fdcb62e0adb4c5b36db5'
COMMON_BASE = '83ff49c7ae34bc1a55aaec05e77e764015a0ace9'
WP_PROVERS = 'tip,alt-ergo,z3,cvc5'
FUNCTIONS = ('httpCheckCharset', 'httpParseParam', 'httpCompareParamName',
             'httpCompareParamValue', 'httpCopyParamValue', 'httpEncodeHexString')


def run(cmd, **kwargs):
    return subprocess.run(cmd, check=True, text=True, **kwargs)


def output(cmd, **kwargs):
    return run(cmd, stdout=subprocess.PIPE, **kwargs).stdout.strip()


def tokens(text):
    # These narrowly recognized directives wrap only an ACSL comment (or the
    # empty space left by sidecar externalization). Removing
    # them cannot discard a declaration, statement, or executable conditional.
    hook = (r'!defined\((?:ARP_CHANGE_STATE_HOOK|NDP_CHANGE_STATE_HOOK|'
            r'IPV6_CHANGE_ADDR_STATE_HOOK)\)')
    port = r'defined\(_OS_PORT_NONE_H\)'
    ethernet = r'\(ETH_SUPPORT[ \t]*==[ \t]*ENABLED\)'
    trace = r'TRACE_LEVEL[ \t]*<[ \t]*TRACE_LEVEL_(?:DEBUG|INFO|WARNING)'
    condition = (r'(?:' + trace + '|' + hook + '|' + port
                 + r'(?:[ \t]+&&[ \t]+(?:' + hook + '|' + ethernet + r'))?)')
    guard = (r'^[ \t]*#if[ \t]+' + condition + r'[ \t]*\r?\n'
             r'(?:[ \t]*\r?\n)*(?:[ \t]*/\*@(?:(?!\*/)[\s\S])*\*/[ \t]*\r?\n)?(?:[ \t]*\r?\n)*'
             r'[ \t]*#endif[ \t]*(?=\r?$)')
    text = re.sub(guard, '', text, flags=re.M)
    # NDP and LLC contracts have feature-specific frames or fallback results.
    # Both branches must consist solely of one ACSL comment; never strip code.
    comment = r'(?:[ \t]*\r?\n)*(?:[ \t]*/\*@(?:(?!\*/)[\s\S])*\*/[ \t]*\r?\n)?(?:[ \t]*\r?\n)*'
    feature_contract = (r'^[ \t]*#if[ \t]+\((?:NDP_SUPPORT|ETH_LLC_SUPPORT)[ \t]*==[ \t]*ENABLED\)[ \t]*\r?\n'
                    + comment + r'[ \t]*#else[ \t]*\r?\n' + comment
                    + r'[ \t]*#endif[ \t]*(?=\r?$)')
    text = re.sub(feature_contract, '', text, flags=re.M)
    # Recognize literals before comments, so comment-like text inside a C
    # string remains significant. Includes multi-character C punctuators.
    pattern = r'''"(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*'|/\*[\s\S]*?\*/|//[^\n]*|\s+|[A-Za-z_][A-Za-z_0-9]*|(?:\d[\w.]*|\.\d[\w.]*)(?:[+-]\d+)?|>>=|<<=|\.\.\.|->|\+\+|--|<<|>>|<=|>=|==|!=|&&|\|\||\*=|/=|%=|\+=|-=|&=|\^=|\|=|\#\#|.'''
    return [t for t in re.findall(pattern, text)
            if not t.isspace() and not t.startswith(('/*', '//'))]


def check_common_source(common):
    if output(['git', '-C', str(common), 'rev-parse', 'HEAD']) != COMMON_BASE:
        raise RuntimeError('Common revision differs from the pinned proof dependency')
    if not output(['git', '-C', str(common), 'status', '--porcelain', '--untracked-files=no']):
        return
    # Endian changes remain annotation-only; debug.c has a pinned authorized repair.
    # Check both index and worktree changes; a staged edit may be absent from
    # the worktree diff, and other tracked dependency files remain pinned.
    changed = set()
    for cached in ([], ['--cached']):
        names = output(['git', '-C', str(common), 'diff', *cached,
                        '--name-only', '-z', COMMON_BASE, '--'])
        changed.update(name for name in names.split('\0') if name)
    if not changed or changed - {'cpu_endian.c', 'cpu_endian.h', 'debug.c'}:
        raise RuntimeError('Common has modified tracked files outside approved dependencies')
    for name in sorted(changed):
        path = common / name
        if path.is_symlink() or not path.is_file():
            raise RuntimeError(f'Common dependency file replaced or removed: {name}')
        original = (approved_baseline.expected_dependency_source(ROOT, '../Common/debug.c')
                    if name == 'debug.c' else
                    output(['git', '-C', str(common), 'show', COMMON_BASE + ':' + name]))
        if tokens(original) != tokens(path.read_text(errors='surrogateescape')):
            raise RuntimeError(f'Executable tokens changed in Common/{name}')


def check_source(common):
    check_common_source(common)
    for name in approved_baseline.DEPENDENCY_SOURCES:
        source = ROOT / name
        if source.is_symlink() or not source.is_file():
            raise RuntimeError('Approved dependency replaced or removed: ' + name)
        expected = approved_baseline.expected_dependency_source(ROOT, name)
        if tokens(expected) != tokens(source.read_text(errors='surrogateescape')):
            raise RuntimeError('Executable tokens changed in dependency: ' + name)
    # Fix records contain historical source copies and regression fixtures;
    # they are not production files from the pinned upstream tree.
    changed = output(['git', 'diff', '--name-only', BASE, '--', '*.c', '*.h',
                      ':(exclude)proof/**', ':(exclude)fixes/**'], cwd=ROOT)
    # Further proof batches may annotate other production files. Every changed
    # C/header file must still have exactly the upstream tokens plus the pinned, authorized fixes.
    checked = {'http/http_common.c', 'http/http_common.h'} | set(changed.splitlines())
    for name in sorted(checked):
        original = approved_baseline.expected_source(ROOT, name)
        current = (ROOT / name).read_text(errors='surrogateescape')
        if tokens(original) != tokens(current):
            raise RuntimeError(f'Executable tokens changed in {name}')
    print('PASS: production C tokens match upstream plus pinned fixes and annotation-only guards', flush=True)


def common_snapshot(common):
    names = output(['git', '-C', str(common), 'ls-files', '--cached', '--others',
                    '-z', '--', '*.c', '*.h']).split('\0')
    return {name: hashlib.sha256((common / name).read_bytes()).hexdigest()
            for name in sorted(set(names)) if name}


def check_common_snapshot(common, expected):
    if common_snapshot(common) != expected:
        raise RuntimeError('Common source inputs changed during proof')
    check_source(common)


def check_report(path, expected):
    goals = json.loads(path.read_text())
    if not isinstance(goals, list) or not goals:
        raise RuntimeError(f'Empty or invalid WP report: {path}')
    proved = collections.Counter()
    rte = collections.Counter()
    failures = []
    for goal in goals:
        if goal.get('smoke'):
            if goal.get('passed') is not True:
                failures.append(goal.get('goal', '<unnamed smoke failure>'))
            continue
        fn = goal.get('function')
        if fn not in expected:
            raise RuntimeError(f'Unexpected function in report: {fn}')
        if goal.get('passed') is not True or goal.get('verdict') != 'valid':
            failures.append(goal.get('goal', '<unnamed>'))
        proved[fn] += 1
        if '_assert_rte_' in goal.get('goal', ''):
            rte[fn] += 1
    for fn in expected:
        if not proved[fn] or not rte[fn]:
            raise RuntimeError(f'Missing function or RTE coverage: {fn}')
    if failures:
        raise RuntimeError(f'{len(failures)} unproved obligations in {path.name}:\n' +
                           '\n'.join(failures))
    return dict(proved), dict(rte)



def merge_retry(initial, retry):
    """Combine proofs of the same obligations; never drop unrelated failures."""
    if not isinstance(initial, list) or not initial or not isinstance(retry, list) or not retry:
        raise RuntimeError('Empty or invalid retry report')
    keys = ('goal', 'property', 'function', 'file', 'line')
    originals = {}
    for goal in initial:
        if 'goal' not in goal or goal['goal'] in originals:
            raise RuntimeError('Missing or duplicate initial goal ID')
        originals[goal['goal']] = goal
    replacements = {}
    for goal in retry:
        name = goal.get('goal')
        if name not in originals or name in replacements:
            raise RuntimeError('Unexpected or duplicate retry goal ID')
        old = originals[name]
        if any(key not in goal or key not in old or goal[key] != old[key] for key in keys):
            raise RuntimeError('Retry obligation metadata differs')
        if old.get('smoke') or goal.get('smoke'):
            raise RuntimeError('Cannot replace smoke-test results')
        if goal.get('passed') is not True or goal.get('verdict') != 'valid':
            raise RuntimeError('Retry did not prove its obligation')
        replacements[name] = goal
    return [replacements.get(goal['goal'], goal) for goal in initial]



def retry_parser(cmd, report, out, env, timeout, smoke=False):
    """Retry only standard string preconditions, retaining the complete report."""
    fn = 'httpParseParam'
    initial = json.loads(report.read_text())
    if not any(not g.get('smoke') and g.get('verdict') != 'valid' for g in initial):
        return False
    # Select the same library preconditions with a longer prover budget.
    # This changes proof scheduling only, not the C program or assumptions.
    retry_report = out / f'{fn}.retry.json'
    if retry_report.exists():
        retry_report.unlink()
    retry_cmd = list(cmd)
    retry_cmd[retry_cmd.index('-wp-prover') + 1] = 'z3,cvc5'
    retry_cmd[retry_cmd.index('-wp-timeout') + 1] = str(max(30, timeout))
    retry_cmd[retry_cmd.index('-wp-report-json') + 1] = str(retry_report)
    if smoke:
        retry_cmd.remove('-wp-smoke-tests')
        at = retry_cmd.index('-wp-smoke-timeout')
        del retry_cmd[at:at + 2]
    retry_cmd += ['-wp-prop', 'valid_string_s', '-wp-no-strategy-engine']
    (out / f'{fn}.retry.command.txt').write_text(shlex.join(retry_cmd) + '\n')
    print('Retrying parser string preconditions with Z3/CVC5 (at least 30 seconds)', flush=True)
    with (out / f'{fn}.retry.log').open('w') as log:
        run(retry_cmd, cwd=ROOT, env=env, stdout=log, stderr=subprocess.STDOUT)
    merged = merge_retry(initial, json.loads(retry_report.read_text()))
    shutil.copyfile(report, out / f'{fn}.initial.json')
    report.write_text(json.dumps(merged, indent=2) + '\n')
    return True


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--common', type=Path, default=ROOT.parent / 'Common')
    ap.add_argument('--out', type=Path, default=ROOT / 'proof/frama-c/out')
    ap.add_argument('--functions', nargs='+', choices=FUNCTIONS, default=list(FUNCTIONS))
    ap.add_argument('--timeout', type=int, default=10)
    ap.add_argument('--machdep', choices=('x86_64', 'x86_32'), default='x86_64')
    ap.add_argument('--smoke', action='store_true', help='also run diagnostic smoke tests')
    policy.add_arguments(ap)
    args = ap.parse_args()
    common, out = args.common.resolve(), args.out.resolve()
    check_source(common)
    out.mkdir(parents=True, exist_ok=True)
    summary_path = out / 'summary.json'
    if summary_path.exists():
        summary_path.unlink()
    env = os.environ.copy()
    extra = [ROOT.parent / '.proof-tools/bin', Path.home() / '.opam/default/bin']
    env['PATH'] = os.pathsep.join(str(p) for p in extra if p.is_dir()) + os.pathsep + env['PATH']
    for tool in ('frama-c', 'why3', 'alt-ergo', 'z3', 'cvc5', 'gcc'):
        if not shutil.which(tool, path=env['PATH']):
            raise RuntimeError(f'Missing tool: {tool}')
    version = output(['frama-c', '-version'], env=env)
    if version != '33.0 (Arsenic)':
        raise RuntimeError(f'Expected Frama-C 33.0 (Arsenic), got {version}')
    config = out / 'why3.conf'
    config.write_text('[main]\nmagic = 14\n')
    with (out / 'prover-detection.log').open('w') as log:
        run(['why3', 'config', 'detect', '-C', str(config)], env=env, stdout=log)
    gcc_major = output(['gcc', '-dumpversion'], env=env).split('.')[0]
    cpp = shlex.join([f'-D__GNUC__={gcc_major}', '-I' + str(common), '-I.',
                      '-Iproof/frama-c/config', '-include', str(common / 'error.h'),
                      '-include', 'strings.h'])
    string_model = policy.model(args, env)
    cpp = policy.cpp_arguments(cpp, args)
    source_paths = [ROOT / 'http/http_common.c', ROOT / 'http/http_common.h',
                    ROOT / 'proof/frama-c/strategies.c', ROOT / 'proof/frama-c/strlen.c',
                    ROOT / 'proof/frama-c/config/net_config.h',
                    ROOT / 'proof/frama-c/config/os_port_config.h']
    source_paths += [ROOT / name for name in approved_baseline.INPUTS + policy.INPUTS]
    sources = {str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest()
               for p in source_paths}
    results = {}
    for fn in args.functions:
        targets = [fn]
        if fn in ('httpCompareParamName', 'httpCompareParamValue'):
            targets.append('strlen')
        report = out / f'{fn}.json'
        # Avoid accepting a stale successful report after a failed run.
        if report.exists():
            report.unlink()
        cmd = ['frama-c', '-wp-why3-config', str(config), '-machdep', args.machdep,
               '-cpp-extra-args=' + cpp, 'proof/frama-c/strategies.c',
               'proof/frama-c/strlen.c', 'http/http_common.c', '-inline-calls', 'strlen', '-inline-stmt-contracts',
               '-then', '-wp', '-wp-rte', '-wp-fct', ','.join(targets),
               '-warn-invalid-pointer', '-rte-initialized', ','.join(targets),
               '-wp-literals',
               '-wp-no-init-summarize-array',
               '-wp-split',
               '-wp-prover', WP_PROVERS, '-wp-strategy',
               'HexBounds' if fn == 'httpEncodeHexString' else 'Memory',
               '-wp-script', 'dry', '-wp-session', str(out / 'session'), '-wp-cache', 'none', '-wp-par', str(args.prover_jobs),
               '-wp-timeout', str(args.timeout), '-wp-report-json', str(report)]
        if fn == 'httpParseParam':
            cmd += ['-wp-no-pruning']
        if args.smoke:
            cmd += ['-wp-smoke-tests', '-wp-smoke-timeout', '2']
        (out / f'{fn}.command.txt').write_text(shlex.join(cmd) + '\n')
        print(f'Proving {fn}; log: {out / (fn + ".log")}', flush=True)
        eva = policy.run_eva(cmd, 'http/http_common.c', fn, out / (fn + '.eva'), args, env, policy.run_process)
        code, _, timed_out = policy.run_process(cmd, ROOT, env, out / f'{fn}.log', 300)
        context = policy.context_wp(cmd, fn, out / (fn + '.eva'), args, env, policy.run_process,
            lambda text: [w for w in policy.BLOCKING_WARNINGS if w in text], policy.check_wp_report)
        if code or timed_out: raise RuntimeError(f'WP process failed for {fn}: exit={code}, timeout={timed_out}')
        retried = (fn == 'httpParseParam' and
                   retry_parser(cmd, report, out, env, args.timeout, args.smoke))
        counts, rte = check_report(report, set(targets))
        warnings = [w for w in policy.BLOCKING_WARNINGS if w in (out / f'{fn}.log').read_text()]
        if warnings: raise RuntimeError('Blocking model warnings: ' + ', '.join(warnings))
        results[fn] = {'goals': counts, 'rte_goals': rte, 'retried': retried, 'eva': eva,
                       'proof_scope': 'full-contract-WP-independent-of-Eva', 'context_proof': context}
        print(f'PASS {fn}: {sum(counts.values())} obligations', flush=True)
    for p in source_paths:
        if hashlib.sha256(p.read_bytes()).hexdigest() != sources[str(p.relative_to(ROOT))]:
            raise RuntimeError(f'Source changed during proof: {p}')
    if policy.model(args, env) != string_model: raise ValueError('String model changed during proof')
    summary = {'string_model': string_model, 'eva_before_wp': args.eva_before_wp, 'frama_c': version, 'cyclonetcp_base': BASE, 'common_base': COMMON_BASE,
               'machdep': args.machdep, 'functions': results, 'sha256': sources,
               'provers': WP_PROVERS,
               'cvc5': output(['cvc5', '--version'], env=env).splitlines()[0],
               'complete_module': set(args.functions) == set(FUNCTIONS)}
    summary_path.write_text(json.dumps(summary, indent=2) + '\n')
    print(f'PASS: {len(args.functions)}/{len(FUNCTIONS)} selected utility functions verified')


if __name__ == '__main__':
    try:
        main()
    except (RuntimeError, subprocess.CalledProcessError, OSError, ValueError) as exc:
        print(f'FAIL: {exc}', file=sys.stderr)
        sys.exit(1)
