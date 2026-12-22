#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-2.0-or-later
"""Run/resume a frozen sweep and collect its final, integrity-checked outcomes.

Intended to be owned by a systemd user service. A runner exit of 1 is normal
when proofs remain unresolved, but only a final checked summary marks completion.
"""
import argparse
import json
from pathlib import Path
import subprocess
import sys
import time

from checkpoints import atomic_json, digest, lock_output
from completion_progress import snapshot


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--run', type=Path, required=True)
    parser.add_argument('--selection', type=Path, required=True)
    parser.add_argument('--progress', type=Path, required=True)
    parser.add_argument('--completed-record', type=Path, required=True)
    parser.add_argument('runner_options', nargs=argparse.REMAINDER)
    args = parser.parse_args()
    run = args.run.resolve()
    run.mkdir(parents=True, exist_ok=True)
    # Separate controller lock; the child owns the runner's output lock.
    controller_dir = run / 'controller'
    controller_dir.mkdir(exist_ok=True)
    controller_lock = lock_output(controller_dir)
    selection = json.loads(args.selection.read_text())
    if not isinstance(selection, list) or len(selection) != len(set(selection)):
        raise ValueError('Selection must contain unique function IDs')
    options = args.runner_options
    if options[:1] == ['--']:
        options = options[1:]
    if any(v.split('=')[0] in {'--out', '--resume', '--selection-file'} for v in options):
        raise ValueError('Output, resume and selection are managed by this controller')
    command = [sys.executable, str(Path(__file__).with_name('verify_codebase.py')),
               '--out', str(run), '--selection-file', str(args.selection.resolve()), *options]
    if (run / 'run-inputs.json').exists():
        command.append('--resume')
    atomic_json(controller_dir / 'command.json', command)
    started = time.time()
    with (controller_dir / 'runner.log').open('a') as log:
        child = subprocess.Popen(command, stdout=log, stderr=subprocess.STDOUT)
        try:
            while child.poll() is None:
                current = snapshot(run, selection)
                current.update(run_directory=str(run), runner_pid=child.pid,
                               updated_unix=time.time())
                atomic_json(args.progress, current)
                time.sleep(30)
        except BaseException:
            child.terminate()
            raise
    current = snapshot(run, selection)
    code = child.returncode
    completed = current['phase'] == 'completed_integrity_checked_runner_summary'
    if completed:
        report = json.loads((run / 'summary.json').read_text())
        if report.get('run_inputs_sha256') != digest(run / 'run-inputs.json'):
            raise ValueError('Summary does not match the saved run inputs')
        # A previous summary must never conceal a failed resumed invocation.
        if code not in (0, 1) or not (run / 'summary.json').stat().st_mtime >= started:
            raise ValueError('Runner did not produce a new checked summary')
        atomic_json(args.completed_record, report)
        if digest(args.completed_record) != current['summary_sha256']:
            raise ValueError('Collected summary differs from runner summary')
    else:
        current['phase'] = 'runner_ended_without_final_summary'
    current.update(run_directory=str(run), runner_exit_code=code, updated_unix=time.time())
    atomic_json(args.progress, current)
    atomic_json(controller_dir / 'exit.json', {
        'runner_exit_code': code, 'completed': completed,
        'started_unix': started, 'ended_unix': time.time(),
        'completed_record': str(args.completed_record) if completed else None})
    print(json.dumps({k: v for k, v in current.items() if k != 'results'}), flush=True)
    return 0 if completed else 1


if __name__ == '__main__':
    sys.exit(main())
