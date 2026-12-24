#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Compare bundled and explicitly case-split strncmp axioms in an isolated header."""
import argparse
import hashlib
import json
from pathlib import Path
import shlex
import shutil
import subprocess

HERE = Path(__file__).resolve().parent


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--frama-c', default=shutil.which('frama-c') or '/opt/frama-c/bin/frama-c')
    parser.add_argument('--why3-config', type=Path)
    parser.add_argument('--provers', default='qed,alt-ergo,z3,cvc5')
    parser.add_argument('--timeout', type=int, default=3)
    parser.add_argument('--out', type=Path, default=HERE / 'out-reproduction')
    args = parser.parse_args()
    out = args.out.resolve()
    out.mkdir(parents=True, exist_ok=False)
    version = subprocess.check_output([args.frama_c, '-version'], text=True).strip()
    share = Path(subprocess.check_output([args.frama_c, '-print-share-path'], text=True).strip())
    source_axioms = share / 'libc/__fc_string_axiomatic.h'
    text = source_axioms.read_text()
    start = text.index('/*@ axiomatic StrNCmp {')
    end = text.index('/*@ axiomatic StrChr {', start)
    before = r'  @         || \forall ℤ i; 0 <= i < n ==> s1[i] == s2[i]);'
    after = ('  @         || (strlen(s1) >= n\n'
             r'  @             && \forall ℤ i; 0 <= i < n ==> s1[i] == s2[i]));')
    if text[start:end].count(before) != 1:
        raise SystemExit('Bundled axiom has changed: review the comparison before running it.')
    patched = out / '__fc_string_axiomatic.h'
    patched.write_text(text[:start] + text[start:end].replace(before, after) + text[end:])
    cases = []
    for model in ['original', 'guarded']:
        for function, init_const in [('prefix_length', False),
                                     ('literal_prefix_length', False),
                                     ('literal_prefix_length', True)]:
            suffix = '-init-const' if init_const else '-no-init-const'
            folder = out / (model + '-' + function + suffix)
            folder.mkdir()
            command = [args.frama_c, str(HERE / 'repro.c'), '-machdep', 'x86_64']
            if model == 'guarded':
                # Import the companion before the bundled string.h. Its guard
                # prevents a second definition; the installed libc stays intact.
                command += ['-cpp-extra-args=' + shlex.join(['-I' + str(share / 'libc'), '-include', str(patched)])]
            if args.why3_config:
                command += ['-wp-why3-config', str(args.why3_config.resolve())]
            command += ['-wp', '-wp-model', 'Bytes', '-wp-fct', function,
                        '-wp-prop', '@assert', '-wp-prover', args.provers,
                        '-wp-timeout', str(args.timeout), '-wp-cache', 'none',
                        '-wp-par', '1', '-wp-literals', '-wp-pruning',
                        '-wp-init-const' if init_const else '-wp-no-init-const',
                        '-wp-no-init-summarize-array',
                        '-wp-report-json', str(folder / 'report.json')]
            (folder / 'argv.json').write_text(json.dumps(command, indent=2) + '\n')
            (folder / 'command.txt').write_text(shlex.join(command) + '\n')
            with (folder / 'proof.log').open('w') as stream:
                result = subprocess.run(command, cwd=HERE, stdout=stream, stderr=subprocess.STDOUT, timeout=90)
            report = folder / 'report.json'
            goals = json.loads(report.read_text()) if report.exists() else []
            case = {'model': model, 'function': function, 'exit_code': result.returncode,
                    'init_const': init_const,
                    'goals': len(goals), 'valid': sum(g['passed'] is True for g in goals),
                    'failed': [g['goal'] for g in goals if not g['passed']]}
            cases.append(case)
            print(case, flush=True)
    (out / 'results.json').write_text(json.dumps({
        'frama_c': version, 'source_sha256': sha(HERE / 'repro.c'),
        'bundled_axioms_sha256': sha(source_axioms), 'guarded_axioms_sha256': sha(patched),
        'scope': 'Selected assertions only; no claim of a complete RTE proof or an unsound original axiom.',
        'provers': args.provers, 'timeout_seconds': args.timeout, 'cases': cases}, indent=2) + '\n')


if __name__ == '__main__':
    main()
