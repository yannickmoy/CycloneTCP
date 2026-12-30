#!/usr/bin/env python3
"""Read-only validation of saved conditional Modbus cleanup results; no prover run."""
import argparse
import csv
import hashlib
import json
from pathlib import Path
import re
import sys

sys.dont_write_bytecode = True
ORIGIN = Path('/home/moy/framac_modbus_deinit_contract_20261228')
ROOT = Path(__file__).resolve().parents[4]
TARGET = 'modbusClientDeinit'


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_json(path):
    return json.loads(path.read_text())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source', type=Path, default=Path(__file__).parent / 'evidence')
    args = parser.parse_args()
    source = args.source.resolve()
    sys.path[:0] = [str(ROOT / 'proof/frama-c'), str(ROOT / 'proof/frama-c/codebase')]
    import inventory
    import verify

    schedules = {}
    cases = [
        ('typed-run/independent', 'Typed', 100, 107),
        ('typed-run/combined', 'Typed', 12, 12),
        ('bytes-run/independent', 'Bytes', 107, 107),
        ('bytes-run/combined', 'Bytes', 11, 12),
        ('bytes-combined-longer', 'Bytes', 11, 12),
        ('false-control/independent', 'Bytes', 0, 1),
    ]
    for relative, model, passed, total in cases:
        directory = source / relative
        goals = read_json(directory / 'report.json')
        log = (directory / 'command.log').read_text()
        command = read_json(directory / 'command.json')
        assert goals and len(goals) == total, relative
        assert re.findall(r'\[wp\] (\d+) goals? scheduled', log) == [str(total)], relative
        assert len({(g['goal'], g.get('behavior')) for g in goals}) == total, relative
        assert len({(g['file'], g['function'], g['goal'], g.get('behavior'))
                    for g in goals}) == total, relative
        assert all(type(g['passed']) is bool and g['passed'] == (g['verdict'] == 'valid')
                   for g in goals), relative
        assert sum(g['passed'] for g in goals) == passed, relative
        assert command[command.index('-wp-model') + 1] == model, relative
        assert command[command.index('-inline-calls') + 1] == 'modbusClientCloseConnection,tlsFreeSessionState'
        assert all(g['function'] in (TARGET, 'proofEvaGeneratedEntry') for g in goals)
        if '-eva' in command:
            assert command[command.index('-eva-use-spec') + 1] == 'cryptoZeroizeMem'
        open_goals = [g for g in goals if not g['passed']]
        if relative in ('bytes-run/combined', 'bytes-combined-longer'):
            assert [g['property'] for g in open_goals] == ['proofEvaGeneratedEntry_assert_embedded_0']
        schedules[relative] = {
            'model': model, 'passed': passed, 'total': total, 'open_goals': open_goals,
            'report_sha256': digest(directory / 'report.json'),
            'log_sha256': digest(directory / 'command.log'),
            'argv_sha256': digest(directory / 'command.json'),
            'classification': ('negative_control_unproved' if relative.startswith('false-control')
                               else 'conditional_independent' if relative.endswith('/independent')
                               else 'conditional_recorded_caller'),
        }

    generated_inputs = {}
    contracts = {}
    source_file = ROOT / 'modbus/modbus_client.c'
    current_source = source_file.read_text()
    original_function = next(f for f in inventory.definitions(current_source) if f['name'] == TARGET)
    current_tokens = verify.tokens(current_source[original_function['start']:original_function['end']])
    csv_statuses = {}
    for run in ('typed-run', 'bytes-run'):
        manifest = read_json(source / run / 'generated-inputs-before.json')
        assert len(manifest) == 8
        for path, expected in manifest.items():
            assert digest(source / Path(path).relative_to(ORIGIN)) == expected, path
        assert read_json(source / run / 'results.json')['generated_inputs_unchanged'] is True
        generated_inputs[run] = {
            'count': len(manifest), 'current_hashes_match_saved_before': True,
            'original_completion_flag': True,
            'qualification': 'Eight generated files only; no saved complete external/tool/model after-manifest.',
        }
        view = (source / run / 'view/modbus/modbus_client.c').read_text()
        function = next(f for f in inventory.definitions(view) if f['name'] == TARGET)
        assert verify.tokens(view[function['start']:function['end']]) == current_tokens
        for extension in ('c', 'h'):
            text = (source / run / ('view/modbus/modbus_client.' + extension)).read_text()
            start = text.index('void ' + TARGET + '(')
            begin = text.rfind('/*@', 0, start)
            end = text.index('*/', begin) + 2
            assert not text[end:start].strip()
            contracts[run + '/' + extension] = text[begin:end]
        assert digest(source / run / 'view/crypto-zeroize-contract.h') == digest(source / 'crypto-zeroize-contract.h')
        for phase in ('eva', 'combined'):
            with (source / run / phase / 'properties.csv').open(newline='') as stream:
                rows = list(csv.DictReader(stream, delimiter='\t'))
            assert rows and all(None not in row for row in rows)
            selected = [row for row in rows if row['function'] in (TARGET, 'proofEvaGeneratedEntry')]
            entry_lines = (source / run / 'entry.c').read_text().splitlines()
            false_line = next(i for i, line in enumerate(entry_lines, 1)
                              if r'assert deliberately_false: \false;' in line)
            false_rows = [row for row in selected if row['function'] == 'proofEvaGeneratedEntry'
                          and row['file'] == 'entry.c' and row['line'] == str(false_line)
                          and row['property kind'] == 'user assertion' and row['property'] == r'\false']
            assert len(false_rows) == 1 and false_rows[0]['status'] == 'Invalid or unreachable'
            csv_statuses[run + '/' + phase] = selected
    assert len(set(contracts.values())) == 1
    baseline_header = ROOT / 'proof/frama-c/codebase/out-modbus-client-deinit-next/general-weak/view/modbus/modbus_client.h'
    assert next(iter(contracts.values())) in baseline_header.read_text()

    record = {
        'schema_version': 1,
        'identity': 'modbus/modbus_client.c:modbusClientDeinit:1',
        'reviewed': False, 'accepted': False, 'certified': False,
        'classification': 'resource_free_contract_proved_conditionally_on_assumed_zeroizer',
        'general_API_proved': False, 'zeroizer_implementation_proved': False,
        'scope': 'NULL, or writable context with initialized NULL socket, TLS context, ticket, ticket ALPN and server-name pointers; other bytes may be uninitialized. No live-resource cleanup theorem.',
        'assumptions': ['cryptoZeroizeMem contract is assumed, including termination, bounded writes, zeroed and initialized bytes.',
                        'Existing libc models, generated safe clauses, feature configuration and WP memory-model hypotheses remain applicable.'],
        'schedules': schedules,
        'generated_input_checks': generated_inputs,
        'current_source_check': {'file': str(source_file), 'sha256': digest(source_file),
                                 'target_executable_tokens_match_both_saved_views': True,
                                 'target_C_H_contracts_match_existing_resource_free_contract': True},
        'selected_csv_rows': csv_statuses,
        'helper_contract_sha256': digest(source / 'crypto-zeroize-contract.h'),
        'provenance': {'original_directory': str(ORIGIN),
                       'checked_directory': str(source),
                       'validation': 'Read-only inspection of existing raw reports and current hashes; no analysis replay.',
                       'historical_capture_limit': 'Original driver recorded eight generated inputs before each successful run and an unchanged completion flag. It did not capture the full contemporaneous external source/header/tool/model closure required by the parallel workflow. This import cannot recreate that capture.',
                       'exit_status_limit': 'Original replay.py raises on nonzero subprocess exit and produces results.json on completion; separate per-phase exit-status receipts were not saved.'},
        'limitations': ['Independent Bytes and recorded-caller Typed results remain separate; no cross-model union of goal counts.',
                        'Typed independent remains 100/107; Bytes caller remains 11/12 at three and ten seconds.',
                        'Unsupported alignment/function-pointer checks and implicit model hypotheses remain in the original logs; generated goal counts do not cover omitted checks.',
                        'False postcondition remains unproved; this is a negative control, not a proof of model consistency.',
                        'Historical original-body/volatile-dispatch investigation remains unresolved and is preserved separately.'],
        'recommended_main_action': 'Attach this supplement to the existing investigation without promoting the general API or accepting the zeroizer implementation; keep the existing investigated stage and reviewed=false.',
    }
    print(json.dumps(record, indent=2))


if __name__ == '__main__':
    main()
