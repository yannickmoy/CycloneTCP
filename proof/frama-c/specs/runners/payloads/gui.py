#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-2.0-or-later
"""Open a saved proof command in Frama-C 33's GUI, preserving proof outputs."""
import argparse
import json
import os
from pathlib import Path
import shlex
import shutil
import sys
import tempfile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OUTPUT_OPTIONS = {
    '-wp-report-json': 'report.json',
    '-report-csv': 'report.csv',
    '-wp-session': 'session',
    '-save': 'analysis.sav',
    '-ocode': 'parsed.c',
}


def analysis_arguments(command, destination):
    """Keep every analysis argument except paths used for writing results."""
    argv = shlex.split(command)
    if not argv or Path(argv[0]).name != 'frama-c':
        raise ValueError('Expected a saved command beginning with frama-c')
    args = argv[1:]
    for index, arg in enumerate(args):
        if arg in OUTPUT_OPTIONS:
            if index + 1 == len(args) or args[index + 1].startswith('-'):
                raise ValueError('Missing output path after ' + arg)
            args[index + 1] = str(destination / OUTPUT_OPTIONS[arg])
        else:
            option, separator, _ = arg.partition('=')
            if separator and option in OUTPUT_OPTIONS:
                args[index] = option + '=' + str(destination / OUTPUT_OPTIONS[option])
    return args


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('command_file', type=Path, help='command.txt or FUNCTION.command.txt from a proof run')
    parser.add_argument('--print', dest='print_only', action='store_true',
                        help='prepare and print the launch command without opening a window')
    parser.add_argument('--out', type=Path, help='new directory for GUI reports/settings; must not exist')
    options = parser.parse_args(argv)
    command_file = options.command_file.resolve()
    command = command_file.read_text()
    # Validate before creating output directories.
    analysis_arguments(command, Path('/unused'))
    env = os.environ.copy()
    env['PATH'] = os.pathsep.join((str(ROOT.parent / '.proof-tools/bin'),
                                  str(Path.home() / '.opam/default/bin'), env.get('PATH', '')))
    backend = shutil.which('frama-c', path=env['PATH'])
    gui = shutil.which('frama-c-gui', path=env['PATH'])
    if not backend or not gui:
        raise ValueError('Both frama-c and frama-c-gui must be installed on PATH')
    if options.out:
        destination = options.out.resolve()
        destination.mkdir(parents=True, exist_ok=False)
    else:
        destination = Path(tempfile.mkdtemp(prefix='out-gui-', dir=HERE))
    args = analysis_arguments(command, destination)
    settings = destination / 'settings.json'
    settings.write_text('{}\n')
    # Frama-C 33 GUI (Ivette): select the backend and working directory explicitly.
    launch = [gui, '-B', backend, '-C', str(ROOT), '--settings', str(settings), *args]
    (destination / 'launch.json').write_text(json.dumps({
        'recorded_command': str(command_file), 'cwd': str(ROOT),
        'path': env['PATH'], 'argv': launch,
    }, indent=2) + '\n')
    print('GUI output directory: ' + str(destination), file=sys.stderr, flush=True)
    if options.print_only:
        print('cd ' + shlex.quote(str(ROOT)))
        print(shlex.join(['env', 'PATH=' + env['PATH'], *launch]))
        return 0
    os.chdir(ROOT)
    os.execvpe(gui, launch, env)


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (OSError, ValueError) as error:
        print('Error: ' + str(error), file=sys.stderr)
        sys.exit(2)
