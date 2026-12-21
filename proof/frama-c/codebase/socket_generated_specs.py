#!/usr/bin/env python3
"""Replay body-refined socket contracts and caller diagnostics; never certify."""
import argparse
from collections import Counter
import hashlib
import json
import os
from pathlib import Path
import re
import shlex
import signal
import subprocess
import time

ROOT = Path(__file__).resolve().parents[3]
CALLER = 'ipv6/ipv6_multicast.c'
HERE = Path(__file__).resolve().parent


def replace_option(command, option, value):
    i = command.index(option)
    command[i + 1] = str(value)


def run(command, folder, limit, env):
    folder.mkdir()
    command = list(command)
    for option, name in [('-wp-report-json', 'report.json'), ('-wp-session', 'session'),
                         ('-ocode', 'generated.c')]:
        if option in command:
            replace_option(command, option, folder / name)
    (folder / 'command.txt').write_text(shlex.join(command) + '\n')
    start = time.monotonic()
    timed_out = False
    with (folder / 'proof.log').open('w') as stream:
        process = subprocess.Popen(command, cwd=ROOT, env=env, stdout=stream,
                                   stderr=subprocess.STDOUT, start_new_session=True)
        try:
            code = process.wait(timeout=limit)
        except subprocess.TimeoutExpired:
            os.killpg(process.pid, signal.SIGKILL)
            code = process.wait()
            timed_out = True
    log = (folder / 'proof.log').read_text()
    result = {'full_contract_certificate': False, 'exit_code': code,
              'wall_timeout': timed_out, 'seconds': time.monotonic() - start,
              'missing_callee_diagnostic': 'Neither code nor specification' in log,
              'missing_loop_frames': log.count('Missing assigns clause'),
              'command': str((folder / 'command.txt').relative_to(ROOT)),
              'log_sha256': hashlib.sha256(log.encode()).hexdigest()}
    report = folder / 'report.json'
    if report.exists():
        goals = json.loads(report.read_text())
        result['goals'] = len(goals)
        result['verdicts'] = dict(Counter(g['verdict'] for g in goals))
        result['by_function'] = {name: dict(Counter(g['verdict'] for g in goals
            if g['function'] == name)) for name in sorted({g['function'] for g in goals})}
        result['unproved_goals'] = [g['goal'] for g in goals if g['verdict'] != 'valid']
        result['report_sha256'] = hashlib.sha256(report.read_bytes()).hexdigest()
    (folder / 'result.json').write_text(json.dumps(result, indent=2) + '\n')
    print(folder.name, json.dumps({k: result[k] for k in
          ('exit_code', 'wall_timeout', 'missing_callee_diagnostic')}), flush=True)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--command', type=Path, required=True,
                        help='Saved independent ipv6DeriveInterfaceState command')
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--wall-timeout', type=int, default=90)
    args = parser.parse_args()
    original = shlex.split(args.command.read_text())
    if CALLER not in original or original[original.index('-wp-fct') + 1] != 'ipv6DeriveInterfaceState':
        parser.error('Expected an independent ipv6DeriveInterfaceState source command')
    out = args.out.resolve()
    out.mkdir(parents=True, exist_ok=False)
    env = dict(os.environ)
    env['PATH'] = str(ROOT.parent / '.proof-tools/bin') + ':' + str(Path.home() / '.opam/default/bin') + ':' + env['PATH']
    paths = [ROOT / 'core/socket_misc.h', ROOT / 'core/socket_misc.c', ROOT / CALLER,
             ROOT / 'core/ip.c', ROOT / 'core/net.c', Path(__file__)]
    hashes = lambda: {str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}
    before = hashes()
    frontend = original[:original.index(CALLER)]
    results = {}
    functions = ['socketUnregisterEvents', 'socketGetEvents', 'socketMulticastFilter',
        'socketCreateMulticastGroupEntry', 'socketFindMulticastGroupEntry',
        'socketDeleteMulticastGroupEntry', 'socketAddMulticastSrcAddr',
        'socketRemoveMulticastSrcAddr', 'socketFindMulticastSrcAddr']
    body = frontend + ['core/socket_misc.c', 'core/ip.c', 'core/net.c',
        str(ROOT.parent / 'Common/os_port_none.c'), 'proof/frama-c/strategies.c',
        'proof/frama-c/core/strategies.c', '-inline-calls',
        'ipCompAddr,netLock,netUnlock,osAcquireMutex,osReleaseMutex',
        '-inline-stmt-contracts'] + original[original.index('-then'):]
    replace_option(body, '-wp-fct', ','.join(functions))
    replace_option(body, '-rte-initialized', ','.join(functions +
        ['ipCompAddr', 'netLock', 'netUnlock', 'osAcquireMutex', 'osReleaseMutex']))
    # Do not let absent frames silently become guessed pointer-parameter effects.
    body[1:1] = ['-generated-spec-custom', 'assigns:safe']
    qed = list(body)
    replace_option(qed, '-wp-prover', 'qed')
    i = qed.index('-wp-strategy')
    del qed[i:i + 2]
    results['body-frames'] = run(qed + ['-wp-prop', '@assigns,@exits'],
        out / 'body-frames', 60, env)
    results['body-rte-qed'] = run(qed, out / 'body-rte-qed', 60, env)
    caller = list(original)
    replace_option(caller, '-wp-prover', 'qed')
    i = caller.index('-wp-strategy')
    del caller[i:i + 2]
    caller[1:1] = ['-generated-spec-custom', 'assigns:safe']
    results['caller-qed'] = run(caller, out / 'caller-qed', 60, env)
    lookup = list(body)
    replace_option(lookup, '-wp-fct', 'socketFindMulticastSrcAddr')
    replace_option(lookup, '-wp-prover', 'qed,alt-ergo,z3,cvc5')
    i = lookup.index('-wp-strategy')
    del lookup[i:i + 2]
    results['lookup-portfolio'] = run(lookup, out / 'lookup-portfolio', 60, env)
    caller = list(original)
    caller[1:1] = ['-generated-spec-custom', 'assigns:safe']
    results['caller-portfolio'] = run(caller, out / 'caller-portfolio', args.wall_timeout, env)
    if hashes() != before:
        raise RuntimeError('Experiment inputs changed while running')
    summary = {'scope': 'Diagnostic only: body-refined contracts; selected frame checks are not complete RTE proofs',
               'full_contract_certificate': False, 'input_sha256': before,
               'reference_command_sha256': hashlib.sha256(args.command.read_bytes()).hexdigest(),
               'frama_c': subprocess.check_output(['frama-c', '-version'], env=env, text=True).strip(),
               'results': results}
    (out / 'summary.json').write_text(json.dumps(summary, indent=2) + '\n')


if __name__ == '__main__':
    main()
