#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-2.0-or-later
"""Check every core translation unit and compare compiled function presence."""
import argparse
import concurrent.futures
import hashlib
import json
from pathlib import Path
import shlex
import subprocess
import sys
from inventory import source_inventory, definitions, ROOT

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import verify


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--common', type=Path, default=ROOT.parent / 'Common')
    ap.add_argument('--out', type=Path, default=Path(__file__).resolve().parent / 'out-profile')
    args = ap.parse_args()
    common, out = args.common.resolve(), args.out.resolve()
    out.mkdir(parents=True, exist_ok=True)
    summary = out / 'summary.json'
    summary.unlink(missing_ok=True)
    verify.check_source(common)
    inv = source_inventory()
    extra = ['proof/frama-c/core/config/net_config.h',
             'proof/frama-c/tcp/config/net_config.h',
             'proof/frama-c/config/net_config.h',
             'proof/frama-c/config/os_port_config.h',
             'proof/frama-c/core/check_profile.py',
             'proof/frama-c/core/inventory.py', 'proof/frama-c/verify.py'] + verify.approved_baseline.INPUTS
    hashes = {name: hashlib.sha256((ROOT / name).read_bytes()).hexdigest()
              for name in list(inv['sources']) + extra}
    tools = {name: verify.output([name, flag]) for name, flag in
             [('frama-c', '-version'), ('gcc', '-dumpfullversion')]}
    if tools['frama-c'] != '33.0 (Arsenic)':
        raise ValueError('Expected Frama-C 33.0 (Arsenic)')
    flags = ['-U__linux__', '-U__FreeBSD__', '-I' + str(common), '-I.',
             '-Iproof/frama-c/core/config', '-Iproof/frama-c/config']
    cpp = shlex.join(['-D__GNUC__=' + verify.output(['gcc', '-dumpversion']).split('.')[0],
                     *flags, '-include', str(common / 'error.h'), '-include', 'strings.h'])

    def run(file):
        stem = Path(file).stem
        baseline = out / ('baseline-' + Path(file).name)
        baseline.write_text(verify.approved_baseline.expected_source(ROOT, file))
        parsed = out / (stem + '.parsed.c')
        cmd = ['frama-c', '-machdep', 'x86_64', '-cpp-extra-args=' + cpp, file,
               '-print', '-ocode', str(parsed)]
        (out / (stem + '.command.txt')).write_text(shlex.join(cmd) + '\n')
        with (out / (stem + '.log')).open('w') as stream:
            old = subprocess.check_output(['gcc', '-std=c11', *flags, '-E', '-P', str(baseline)], cwd=ROOT, stderr=stream)
            new = subprocess.check_output(['gcc', '-std=c11', *flags, '-E', '-P', file], cwd=ROOT, stderr=stream)
            if old != new: raise ValueError('Executable preprocessing changed: ' + file)
            subprocess.run(['gcc', '-std=c11', *flags, '-fsyntax-only', file], cwd=ROOT, stderr=stream, check=True)
            subprocess.run(cmd, cwd=ROOT, stdout=stream, stderr=subprocess.STDOUT, check=True)
        present = {f['name'] for f in definitions(parsed.read_text())}
        expected = {f['name'] for f in inv['functions'] if f['file'] == file}
        return file, {'functions': sorted(expected), 'compiled_functions': sorted(expected & present),
                      'excluded_functions': sorted(expected - present), 'native_byte_identical': True, 'baseline': 'upstream plus authorized implementation-fixes.patch',
                      'native_preprocessed_sha256': hashlib.sha256(new).hexdigest()}

    with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
        results = dict(pool.map(run, sorted(f for f in inv['sources'] if f.endswith('.c'))))
    for file, old in hashes.items():
        if hashlib.sha256((ROOT / file).read_bytes()).hexdigest() != old:
            raise ValueError('Input changed during profile check: ' + file)
    verify.check_source(common)
    absent = [fn for data in results.values() for fn in data['excluded_functions']]
    result = {'configuration': {'machdep': 'x86_64', 'cpp_extra_args': cpp},
               'common_base': verify.COMMON_BASE, 'tools': tools, 'sha256': hashes,
               'source_function_count': inv['function_count'], 'excluded_functions': absent,
               'all_functions_present': not absent, 'sources': inv['sources'], 'units': results}
    summary.write_text(json.dumps(result, indent=2) + '\n')
    print(f'{len(results)} units passed native equivalence/syntax and Frama-C parsing; {len(absent)} functions excluded')
    return bool(absent)


if __name__ == '__main__':
    sys.exit(main())
