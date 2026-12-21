#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-2.0-or-later
"""Replay compilation prerequisites with real dependencies; never claim proofs."""
import argparse
import collections
import concurrent.futures
import json
import os
from pathlib import Path
import shlex
from types import SimpleNamespace

import verify_codebase as driver

HERE = Path(__file__).resolve().parent
ROOT = driver.ROOT
SNMP_FILES = [
    'mibs/snmp_community_mib_impl.c',
    'mibs/snmp_framework_mib_impl.c',
    'mibs/snmp_usm_mib_impl.c',
    'mibs/snmp_vacm_mib_impl.c',
    'snmp/snmp_agent_vacm.c',
]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    selection = parser.add_mutually_exclusive_group()
    selection.add_argument('--files', nargs='+', help='repository-relative C files')
    selection.add_argument('--all-previous-failures', action='store_true',
                           help='retry the 217 native failures recorded in eva-local-results.json')
    parser.add_argument('--frama-c', action='store_true', help='also parse successful files in Frama-C')
    parser.add_argument('--out', type=Path, default=HERE / 'out-compile-env')
    parser.add_argument('--jobs', type=int, default=2)
    args = parser.parse_args()
    if args.jobs < 1:
        parser.error('--jobs must be positive')
    inventory = driver.invmod.source_inventory()
    if args.all_previous_failures:
        prior = json.loads((HERE / 'eva-local-results.json').read_text())
        files = sorted({key.split(':')[0] for key, row in prior['results'].items()
                        if row['status'] == 'native_compile_error'})
    else:
        files = args.files or SNMP_FILES
    if len(set(files)) != len(files) or not set(files).issubset(inventory['c_units']):
        parser.error('select unique C files from the production inventory')
    selected = {file: [f for f in inventory['functions'] if f['file'] == file] for file in files}
    if not all(selected.values()):
        parser.error('each selected file must contain inventoried functions')
    out = args.out.resolve()
    out.mkdir(parents=True, exist_ok=False)
    common = ROOT.parent / 'Common'
    driver.verify.check_source(common)
    hashes = driver.source_hashes(inventory)
    common_hashes = driver.verify.common_snapshot(common)
    env = os.environ.copy()
    env['PATH'] = os.pathsep.join((str(ROOT.parent / '.proof-tools/bin'),
                                 str(Path.home() / '.opam/default/bin'), env.get('PATH', '')))
    gcc = driver.verify.output(['gcc', '-dumpfullversion'], env=env)
    string_args = SimpleNamespace(string_model='local-no-non-escaping')
    string_model = driver.policy.model(string_args, env) if args.frama_c else None

    def run(file):
        folder = out / file.replace('/', '__')
        config = folder / 'config'
        config.mkdir(parents=True)
        functions = selected[file]
        source = driver.invmod.read_source(ROOT / file)
        overrides = driver.entry_overrides(file, source, min(f['start'] for f in functions))
        config_text = '#include "' + str(HERE / 'config/net_config.h') + '"\n'
        config_text += ''.join('#undef ' + key + '\n#define ' + key + ' ' + value + '\n'
                               for key, value in overrides.items())
        (config / 'net_config.h').write_text(config_text)
        flags = driver.native_flags(file, common, config)
        command = ['gcc', '-std=c11', *flags, '-fsyntax-only', file]
        (folder / 'native-command.txt').write_text(shlex.join(command) + '\n')
        code, _, timeout = driver.gates.run_proof_process(command, ROOT, env, folder / 'native.log', 45)
        errors = [line for line in (folder / 'native.log').read_text(errors='replace').splitlines()
                  if 'error:' in line]
        result = {'status': 'compiled' if code == 0 and not timeout else 'native_compile_error',
                  'exit_code': code, 'timeout': timeout, 'first_error': errors[0] if errors else None,
                  'inventory_functions': len(functions), 'feature_overrides': overrides,
                  'config_sha256': driver.digest(config / 'net_config.h'),
                  'native_command': command, 'full_contract_certificate': False}
        if result['status'] == 'compiled' and args.frama_c:
            cpp = shlex.join(['-D__GNUC__=' + gcc.split('.')[0], *flags,
                             '-include', str(common / 'error.h'), '-include', 'strings.h'])
            cpp = driver.policy.cpp_arguments(cpp, string_args)
            command = ['frama-c', '-machdep', 'x86_64', '-cpp-extra-args=' + cpp,
                       file, '-print', '-ocode', str(folder / 'parsed.c')]
            (folder / 'parse-command.txt').write_text(shlex.join(command) + '\n')
            code, _, timeout = driver.gates.run_proof_process(command, ROOT, env, folder / 'parse.log', 45)
            result['parse_exit_code'] = code
            result['parse_timeout'] = timeout
            if code == 0 and not timeout:
                result['status'] = 'parsed'
                present = {f['name'] for f in driver.invmod.definitions((folder / 'parsed.c').read_text())}
                result['present_function_names'] = sorted({f['name'] for f in functions} & present)
                result['excluded_function_ids'] = [f['id'] for f in functions if f['name'] not in present]
            else:
                result['status'] = 'frama_parse_error'
        (folder / 'result.json').write_text(json.dumps(result, indent=2) + '\n')
        return file, result

    with concurrent.futures.ThreadPoolExecutor(max_workers=args.jobs) as pool:
        results = dict(pool.map(run, files))
    current = driver.source_hashes(driver.invmod.source_inventory())
    driver.check_input_set(hashes, current)
    driver.check_hashes(ROOT, hashes)
    driver.verify.check_common_snapshot(common, common_hashes)
    driver.check_profile_hashes(out, results)
    if args.frama_c and driver.policy.model(string_args, env) != string_model:
        raise ValueError('String model changed during compilation checks')
    counts = dict(collections.Counter(row['status'] for row in results.values()))
    function_counts = collections.Counter()
    for row in results.values():
        function_counts[row['status']] += row['inventory_functions']
    record = {'scope': 'Native syntax checks and optional Frama-C parsing; no linking or Eva/WP proofs',
              'gcc': gcc, 'frama_c': driver.verify.output(['frama-c', '-version'], env=env) if args.frama_c else None,
              'string_model': string_model, 'units': len(results),
              'inventory_functions': sum(len(f) for f in selected.values()),
              'unit_status_counts': counts, 'inventory_function_status_counts': dict(function_counts),
              'dependency_include_dirs': [str(p) for p in driver.dependency_include_dirs()],
              'sha256': hashes, 'common_sha256': common_hashes, 'results': results,
              'full_contract_certificate': False}
    (out / 'summary.json').write_text(json.dumps(record, indent=2) + '\n')
    print(json.dumps({key: record[key] for key in ('units', 'inventory_functions',
                                                 'unit_status_counts', 'inventory_function_status_counts')}, indent=2))
    return 0 if all(row['status'] == ('parsed' if args.frama_c else 'compiled') for row in results.values()) else 1


if __name__ == '__main__':
    raise SystemExit(main())
