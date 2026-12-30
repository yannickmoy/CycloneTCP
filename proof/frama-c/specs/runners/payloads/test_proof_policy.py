import argparse
import csv
import json
import io
import os
import sys
from types import SimpleNamespace
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import proof_policy as policy


class PolicyTests(unittest.TestCase):
    def test_scoped_initialization_filter_preserves_default_and_validates_boolean(self):
        for target in [None, {}, {'filter_init': True}]:
            self.assertEqual(policy.initialization_filter_options(target), [])
        self.assertEqual(policy.initialization_filter_options({'filter_init': False}),
                         ['-wp-no-filter-init'])
        for value in [None, 0, 1, 'false', []]:
            with self.subTest(value=value), self.assertRaises(ValueError):
                policy.initialization_filter_options({'filter_init': value})

    def test_scoped_recursive_unrolling_rejects_invalid_depths(self):
        self.assertEqual(policy.eva_context_precision_options({'unroll_recursive_calls': 5}),
                         ['-eva-unroll-recursive-calls', '5'])
        self.assertEqual(policy.eva_context_precision_options({}), [])
        for value in [-1, True, '5']:
            with self.subTest(value=value), self.assertRaises(ValueError):
                policy.eva_context_precision_options({'unroll_recursive_calls': value})

    def test_scoped_eva_partitions_validate_options_and_follow_precision_preset(self):
        self.assertEqual(policy.eva_context_precision_options(None), [])
        self.assertEqual(policy.eva_context_precision_options({'coverage': 'unchanged'}), [])
        context = {'split_return': {'readEntry': '0'}, 'partition_history': 2,
                   'interprocedural_history': True}
        options = policy.eva_context_precision_options(context)
        self.assertEqual(options, ['-eva-split-return-function', 'readEntry:0',
                                   '-eva-partition-history', '2', '-eva-interprocedural-history'])
        for invalid in [{'split_return': []}, {'split_return': {'bad,name': '0'}},
                        {'split_return': {'readEntry': '0,other:full'}},
                        {'partition_history': True}, {'partition_history': -1},
                        {'interprocedural_history': 'yes'}]:
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                policy.eva_context_precision_options(invalid)
        with tempfile.TemporaryDirectory(dir=policy.ROOT) as temporary:
            folder = Path(temporary)
            source = folder / 'sample.c'
            source.write_text('void proofEvaGeneratedEntry(void) {}')
            key = (str(source.relative_to(policy.ROOT)), 'target')
            context.update(path=key[0], units=[], lib_entry=False)
            command = ['frama-c', key[0], '-then', '-wp', '-wp-fct', 'target',
                       '-rte-initialized', 'target']
            parser = argparse.ArgumentParser(); policy.add_arguments(parser)
            def inspect(cmd, cwd, env, log, limit):
                self.assertLess(cmd.index('-eva-precision'), cmd.index('-eva-partition-history'))
                self.assertLess(cmd.index('-eva-partition-history'), cmd.index('-report'))
                self.assertIn('readEntry:0', cmd)
                log.write_text('timeout')
                return -9, [], True
            with patch.dict(policy.EVA_CONTEXTS, {key: context}):
                result = policy.run_eva(command, *key, folder / 'eva',
                                        parser.parse_args([]), {}, inspect)
            self.assertEqual(result['entry_context']['partition_history'], 2)

    def test_string_model_pins_both_headers_and_only_changes_narrow_strncmp(self):
        axioms = policy.STRING_AXIOMATIC_MODEL.read_text()
        guarded = ('  @         || (strlen(s1) >= n\n'
                   r'  @             && \forall ℤ i; 0 <= i < n ==> s1[i] == s2[i]));')
        original = r'  @         || \forall ℤ i; 0 <= i < n ==> s1[i] == s2[i]);'
        self.assertEqual(axioms.count(guarded), 1)
        standard_axioms = axioms.replace(guarded, original)
        self.assertEqual(policy.refine_strncmp_zero(standard_axioms), axioms)
        with self.assertRaises(ValueError):
            policy.refine_strncmp_zero(axioms)
        standard_string = ('/*@ predicate non_escaping{L}(int *p) = \\true; */\n'
                           + '  @ requires danglingness: non_escaping(p);\n' * 4
                           + '  @ ensures acsl_c_equiv: memset((char*)s,c,n);\n')
        with tempfile.TemporaryDirectory(dir=policy.ROOT) as temporary:
            folder = Path(temporary)
            for name in ['standard', 'local']:
                (folder / name).mkdir()
            standard = folder / 'standard/string.h'
            local = folder / 'local/string.h'
            standard.write_text(standard_string)
            standard.with_name('__fc_string_axiomatic.h').write_text(standard_axioms)
            local.write_text(policy.refine_memset_initialization(
                '  @ ensures acsl_c_equiv: memset((char*)s,c,n);\n'))
            companion = local.with_name('__fc_string_axiomatic.h')
            companion.write_text(axioms)
            with patch.object(policy, 'STANDARD_STRING_SHA256', policy.digest(standard)), \
                 patch.object(policy, 'STANDARD_STRING_AXIOMATIC_SHA256',
                              policy.digest(standard.with_name('__fc_string_axiomatic.h'))):
                metadata = policy.check_local_string_model(standard, local)
                self.assertEqual(metadata['axiomatic']['sha256'], policy.digest(companion))
                original_local = local.read_text()
                local.write_text(original_local.replace('0..n-1', '0..n'))
                with self.assertRaisesRegex(ValueError, 'memset initialization'):
                    policy.check_local_string_model(standard, local)
                local.write_text(original_local)
                companion.write_text(axioms + '\n/* unintended edit */\n')
                with self.assertRaisesRegex(ValueError, 'only the strncmp_zero'):
                    policy.check_local_string_model(standard, local)
                companion.write_text(axioms)
                standard.with_name('__fc_string_axiomatic.h').write_text(standard_axioms + '\n')
                with self.assertRaisesRegex(ValueError, 'pinned Frama-C 33'):
                    policy.check_local_string_model(standard, local)

    def test_volatile_project_and_extra_units_survive_eva_command_composition(self):
        with tempfile.TemporaryDirectory(dir=policy.ROOT) as temporary:
            folder = Path(temporary)
            source = folder / 'sample.c'
            source.write_text('int f(int n) { return n; }')
            key = (str(source.relative_to(policy.ROOT)), 'f')
            transform = policy.volatile_transform_options({
                'volatile_functions': ['f'],
                'assumed_external_contracts': ['explicit per-access MMIO abstraction']})
            command = ['frama-c', key[0], *transform, '-then', '-wp',
                       '-wp-fct', 'f', '-rte-initialized', 'f']
            original = list(command)
            parser = argparse.ArgumentParser(); policy.add_arguments(parser)
            def inspect(cmd, cwd, env, log, limit):
                self.assertLess(cmd.index('access_model.c'), cmd.index('-volatile'))
                self.assertLess(cmd.index(str(folder / 'eva/entry.c')), cmd.index('-volatile'))
                self.assertLess(cmd.index('-set-project-as-default'), cmd.index('-then'))
                self.assertIn('-then-last', cmd)
                self.assertIn('-eva', cmd)
                self.assertNotIn('-wp', cmd)
                log.write_text('timeout')
                return -9, [], True
            with patch.dict(policy.EVA_EXTRA_UNITS, {key: ['access_model.c']}):
                result = policy.run_eva(command, *key, folder / 'eva',
                                        parser.parse_args([]), {}, inspect)
            self.assertEqual(result['status'], 'timeout')
            self.assertEqual(command, original)
        with self.assertRaisesRegex(ValueError, 'recorded environment'):
            policy.volatile_transform_options({'volatile_functions': ['f']})

    def test_qed_diagnostic_is_used_for_the_combined_attempt(self):
        with tempfile.TemporaryDirectory() as temporary:
            folder=Path(temporary)
            (folder/'eva.sav').write_text('state')
            command=['frama-c','-wp-why3-config','why3.conf','-then','-wp',
                     '-wp-fct','f','-wp-strategy','Memory','-wp-prover','tip,alt-ergo,z3,cvc5',
                     '-wp-report-json','old.json','-wp-session','old-session']
            seen=[]
            def no_report(cmd,cwd,env,log,limit,fail_fast):
                seen.extend(cmd)
                log.write_text('diagnostic')
                return 1,[],False
            args=SimpleNamespace(eva_before_wp=True,context_wp_timeout=2,diagnostic_qed=True,
                                 context_wp_strategy='Memory')
            result=policy.context_wp(command,'f',folder,args,{},no_report,lambda text:[],policy.check_wp_report)
            self.assertEqual(seen[seen.index('-wp-prover')+1],'qed')
            self.assertNotIn('-wp-strategy', seen)
            self.assertEqual(result['status'],'tool_error')

    def test_explicit_combined_strategy_is_recorded_and_replayable(self):
        with tempfile.TemporaryDirectory() as temporary:
            folder = Path(temporary)
            (folder/'eva.sav').write_text('state')
            command = ['frama-c','-wp-why3-config','why3.conf','-then','-wp',
                       '-wp-fct','f','-wp-strategy','SMT','-wp-prover','tip',
                       '-wp-report-json','old.json','-wp-session','old-session']
            original = list(command)
            seen = []
            def no_report(cmd, cwd, env, log, limit, fail_fast):
                seen.extend(cmd); log.write_text('control'); return 1, [], False
            args = SimpleNamespace(eva_before_wp=True, context_wp_timeout=2,
                                   context_wp_strategy='Memory')
            result = policy.context_wp(command, 'f', folder, args, {}, no_report,
                                       lambda text: [], policy.check_wp_report)
            self.assertEqual(seen[seen.index('-wp-strategy')+1], 'Memory')
            self.assertEqual(seen[seen.index('-wp-prover')+1], 'tip,alt-ergo,z3,cvc5')
            self.assertEqual(result['strategy'], 'Memory')
            self.assertEqual(command, original)

    def test_diagnostic_continuation_keeps_warnings_and_deadline(self):
        script = "import time; print('Unknown callee', flush=True); time.sleep(.5); print('report exported')"
        with tempfile.TemporaryDirectory() as temporary:
            log = Path(temporary) / 'proof.log'
            command = [sys.executable, '-c', script, '-wp']
            code, blocked, timeout = policy.run_process(command, temporary, os.environ.copy(), log, 5)
            self.assertNotEqual(code, 0)
            self.assertEqual(blocked, ['Unknown callee'])
            self.assertFalse(timeout)
            code, blocked, timeout = policy.run_process(command, temporary, os.environ.copy(), log, 5,
                                                        stop_on_model_warning=False)
            self.assertEqual((code, blocked, timeout), (0, [], False))
            self.assertIn('report exported', log.read_text())
            self.assertEqual(policy.scan_log(log, policy.BLOCKING_WARNINGS)[0], ['Unknown callee'])
            code, blocked, timeout = policy.run_process(command, temporary, os.environ.copy(), log, .2,
                                                        stop_on_model_warning=False)
            self.assertTrue(timeout)
            self.assertNotEqual(code, 0)

    def test_absolute_address_assumption_is_target_local_and_explicit(self):
        self.assertEqual(policy.absolute_address_options(None), [])
        self.assertEqual(policy.absolute_address_options({}), [])
        with self.assertRaisesRegex(ValueError, 'recorded environment'):
            policy.absolute_address_options({'absolute_valid_range': '0x1000-0x101f'})
        target = {'absolute_valid_range': '0x1000-0x101f',
                  'assumed_external_contracts': ['Explicit device register mapping']}
        self.assertEqual(policy.absolute_address_options(target),
                         ['-absolute-valid-range', '0x1000-0x101f'])
        result = {'status': 'proved', 'context_proof': {'status': 'context_proved'}}
        policy.mark_external_model(result, target['assumed_external_contracts'])
        self.assertEqual(result['status'], 'external_model_conditional')
        self.assertEqual(result['context_proof']['status'], 'external_model_context_conditional')

    def test_absolute_address_range_validation(self):
        for value in ('0x2000-0x1000', '0-18446744073709551616', '-1-100', 'all'):
            with self.subTest(value=value), self.assertRaises(ValueError):
                policy.absolute_address_options({'absolute_valid_range': value,
                                                'assumed_external_contracts': ['mapping']})

    def test_log_scan_matches_full_text_across_chunk_boundaries(self):
        marker = 'Values at end of function f:'
        cases = [
            '', marker, marker + '\n' * 200,
            marker + '\n  NON TERMINATING FUNCTION\n',
            marker + '\n  NON TERMINATING FUNCTION\n' + marker + '\nx = 1',
            marker + '\n\u2003\t x = 1\n' + marker + '\nNON TERMINATING FUNCTION',
            'Values at end of function other:\nx = 1\n',
            'Neither code nor explicit assigns\n' + marker + '\n' * 200 + 'x = 1',
            marker + '\nx = 1\n' + 'z' * 200 + 'might be unsound',
        ]
        with tempfile.TemporaryDirectory() as temporary:
            path = Path(temporary) / 'log'
            for content in cases:
                path.write_text(content)
                expected = ([w for w in policy.BLOCKING_WARNINGS if w in content],
                            policy.eva_has_return_state(content, 'f'))
                for size in (1, 2, 7, 23, 64, 65536):
                    with self.subTest(content=content, chunk_size=size):
                        self.assertEqual(policy.scan_log(path, policy.BLOCKING_WARNINGS,
                                                         'f', chunk_size=size), expected)

    def test_log_scan_never_requests_an_unbounded_read(self):
        class BoundedReads(io.StringIO):
            def read(self, size=-1):
                if not 0 < size <= 65536:
                    raise AssertionError('Unbounded log read')
                return super().read(size)
        stream = BoundedReads('x' * 150000 + 'might be unsound\n'
                              'Values at end of function f:\nNON TERMINATING FUNCTION')
        with patch.object(Path, 'open', return_value=stream):
            self.assertEqual(policy.scan_log(Path('unused'), policy.BLOCKING_WARNINGS, 'f'),
                             (['might be unsound'], False))

    def test_eva_gate_defers_tool_and_environment_errors_but_not_ordinary_alarms(self):
        with tempfile.TemporaryDirectory() as temporary:
            folder = Path(temporary)
            (folder / 'eva.sav').write_text('saved state')
            (folder / 'report.csv').write_text('report')
            log = folder / 'proof.log'
            log.write_text('Values at end of function f:\nnot yet implemented\nassert Unknown\n')
            completed = {'status': 'completed', 'unproved_target_properties': [{'status': 'Unknown'}]}
            self.assertEqual(policy.eva_preflight_blockers(completed, 'f', folder), [])
            log.write_text('Values at end of function f:\nNeither code nor specification for callee\n')
            self.assertIn('eva_warning:Neither code nor specification',
                          policy.eva_preflight_blockers(completed, 'f', folder))
            log.write_text('NON TERMINATING FUNCTION\n')
            self.assertIn('target_end_state_not_observed',
                          policy.eva_preflight_blockers(completed, 'f', folder))
            log.write_text('[eva:final-states] Values at end of function f:\n'
                           '  NON TERMINATING FUNCTION\n'
                           '[eva:final-states] Values at end of function g:\n x = 1\n')
            self.assertIn('target_end_state_not_observed',
                          policy.eva_preflight_blockers(completed, 'f', folder))
            self.assertTrue(policy.eva_has_return_state(log.read_text(), 'g'))
            (folder / 'eva.sav').unlink()
            reasons = policy.eva_preflight_blockers({'status': 'tool_error'}, 'f', folder)
            self.assertIn('eva_status:tool_error', reasons)
            self.assertIn('missing_eva_artifact:eva.sav', reasons)

    def test_call_point_names_may_repeat_only_in_distinct_behaviors(self):
        with tempfile.TemporaryDirectory() as temporary:
            path = Path(temporary) / 'report.json'
            goal = {'goal': 'typed_f_call_point_callback', 'function': 'f',
                    'passed': True, 'verdict': 'valid'}
            goals = [goal, dict(goal, behavior='callback'), dict(goal, behavior='no_callback')]
            path.write_text(json.dumps(goals))
            counts, _, failures = policy.check_wp_report(path, {'f'}, {'f'}, 3)
            self.assertEqual(counts, {'f': 3})
            self.assertEqual(failures, [])
            path.write_text(json.dumps(goals + [dict(goal, behavior='callback')]))
            with self.assertRaisesRegex(ValueError, 'duplicate goal'):
                policy.check_wp_report(path, {'f'}, {'f'}, 4)
            path.write_text(json.dumps(goals))
            with self.assertRaisesRegex(ValueError, 'every scheduled goal'):
                policy.check_wp_report(path, {'f'}, {'f'}, 4)

    def test_external_model_success_is_conditional_and_failures_are_preserved(self):
        for independent, combined, expected_independent, expected_combined in [
            ('proved', 'context_proved', 'external_model_conditional', 'external_model_context_conditional'),
            ('unproved', 'context_proved', 'unproved', 'external_model_context_conditional'),
            ('blocked', 'unproved', 'blocked', 'unproved'),
        ]:
            with self.subTest(independent=independent, combined=combined):
                result = {'status': independent, 'context_proof': {'status': combined}}
                policy.mark_external_model(result, ['assumed callback contract'])
                self.assertEqual(result['status'], expected_independent)
                self.assertEqual(result['context_proof']['status'], expected_combined)
                self.assertEqual(result['context_proof']['assumed_external_contracts'],
                                 ['assumed callback contract'])
        result = {'status': 'proved'}
        policy.mark_external_model(result, [])
        self.assertEqual(result, {'status': 'proved'})

    def test_context_proof_separates_entry_assumptions_but_keeps_body_checks(self):
        # A caller's unknown requires must not mask either a successful body
        # proof or a real unproved call/assertion inside the target.
        cases = [
            ('pointer_alignment', 'Valid', True, True, 'context_proved'),
            ('pointer_alignment', 'Unknown', True, True, 'unproved'),
            ('precondition of memcpy', 'Unknown', True, True, 'unproved'),
            ('precondition of f', 'Unknown', True, True, 'unproved'),
            ('pointer_alignment', 'Valid', False, True, 'unproved'),
            ('pointer_alignment', 'Valid', True, False, 'unproved'),
            ('pointer_alignment', 'Valid', True, 'nonreturn', 'unproved'),
            (None, None, True, True, 'unproved'),
        ]
        for kind, status, wp_valid, reachable, expected in cases:
            with self.subTest(case=(kind, status, wp_valid, reachable)), tempfile.TemporaryDirectory() as temporary:
                folder = Path(temporary)
                (folder / 'eva.sav').write_text('snapshot')
                eva_log = 'Values at end of function f:' if reachable else ''
                if reachable == 'nonreturn':
                    eva_log += '\n  NON TERMINATING FUNCTION\n'
                (folder / 'proof.log').write_text(eva_log)
                command = ['frama-c', '-wp-why3-config', 'why3.conf', '-then', '-wp',
                           '-wp-rte', '-wp-fct', 'f', '-wp-strategy', 'Memory',
                           '-wp-prover', 'qed', '-wp-report-json', 'old.json', '-wp-session', 'session']
                def complete(cmd, cwd, env, log, limit, fail_fast):
                    log.write_text('[wp] Warning: alignment not yet implemented\n[wp] 1 goal scheduled\n')
                    (folder / 'combined/report.json').write_text(json.dumps([
                        {'goal': 'f_assert_rte_1', 'function': 'f', 'passed': wp_valid,
                         'verdict': 'valid' if wp_valid else 'unknown'}]))
                    with (folder / 'combined/properties.csv').open('w') as stream:
                        writer = csv.writer(stream, delimiter='\t')
                        writer.writerow(['function', 'property kind', 'status', 'property'])
                        writer.writerow(['f', 'precondition', 'Unknown', 'P'])
                        writer.writerow(['proofEvaGeneratedEntry', 'precondition of f', 'Unknown', 'P'])
                        if kind:
                            writer.writerow(['f', kind, status, 'Q'])
                    return 0, [], False
                result = policy.context_wp(command, 'f', folder,
                    SimpleNamespace(eva_before_wp=True, context_wp_timeout=1), {}, complete,
                    lambda text: [w for w in policy.BLOCKING_WARNINGS if w in text], policy.check_wp_report)
                self.assertEqual(result['status'], expected)
                self.assertEqual(result['entry_precondition_status_counts'], {'Unknown': 1})
                self.assertEqual(result['wrapper_call_precondition_status_counts'], {'Unknown': 1})
                self.assertEqual(result['target_properties'], 1 if kind else 0)
                self.assertFalse(result['full_contract_certificate'])

    def test_property_report_requires_kind_column(self):
        with tempfile.TemporaryDirectory() as temporary:
            path = Path(temporary) / 'report.csv'
            path.write_text('function\tstatus\nf\tValid\n')
            with self.assertRaises(ValueError):
                policy.context_properties(path, 'f')

    def test_default_and_explicit_historical_settings(self):
        parser = argparse.ArgumentParser()
        policy.add_arguments(parser)
        args = parser.parse_args([])
        self.assertEqual(args.string_model, 'local-no-non-escaping')
        self.assertTrue(args.eva_before_wp)
        args = parser.parse_args(['--string-model', 'standard', '--no-eva-before-wp'])
        self.assertEqual(args.string_model, 'standard')
        self.assertFalse(args.eva_before_wp)

    def wrap(self, text):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            source, destination = root / 'source.c', root / 'entry.c'
            source.write_text(text)
            result = policy.wrapper(source, 'f', destination)
            return result, destination.read_text()

    def test_wrapper_preserves_contract_and_callback_parameters(self):
        result, text = self.wrap('/*@ requires n > 0; assigns \\nothing; */\n'
                                'int f(int n, int (*callback)(int), char b[16]) { return n; }')
        self.assertTrue(result[1])
        self.assertIn('requires n > 0;', text)
        self.assertIn('return f(n, callback, b);', text)

    def test_void_entry_does_not_invent_a_return_value(self):
        for prefix in ('void', '__weak_func void', 'static inline void', '_Noreturn void'):
            with self.subTest(prefix=prefix):
                _, text = self.wrap(prefix + ' f(void) { }')
                self.assertIn('{ f(); }', text)
        _, text = self.wrap('__weak_func void *f(void) { return 0; }')
        self.assertIn('{ return f(); }', text)

    def test_ambiguous_definition_and_variadic_entry_rejected(self):
        for source in ['int f(int n) { return n; }\nint f(void) { return 0; }',
                       'int f(int n, ...) { return n; }']:
            with self.assertRaises(ValueError):
                self.wrap(source)

    def test_eva_does_not_mutate_or_supply_a_snapshot_to_full_wp(self):
        with tempfile.TemporaryDirectory(dir=policy.ROOT) as temporary:
            root = Path(temporary)
            source = root / 'sample.c'
            source.write_text('int f(int n) { return n; }')
            command = ['frama-c', str(source.relative_to(policy.ROOT)), '-then', '-wp',
                       '-wp-rte', '-wp-fct', 'f', '-rte-initialized', 'f']
            original = list(command)
            parser = argparse.ArgumentParser(); policy.add_arguments(parser)
            args = parser.parse_args([])
            def timeout(cmd, cwd, env, log, limit):
                self.assertIn('-eva', cmd)
                self.assertNotIn('-wp', cmd)
                log.write_text('timeout')
                return -9, [], True
            result = policy.run_eva(command, str(source.relative_to(policy.ROOT)), 'f',
                                    root / 'eva', args, {}, timeout)
            self.assertEqual(command, original)
            self.assertNotIn('-load', command)
            self.assertEqual(result['status'], 'timeout')
            self.assertFalse(result['full_contract_certificate'])

    def test_missing_eva_snapshot_cannot_be_a_context_proof(self):
        with tempfile.TemporaryDirectory() as temporary:
            result = policy.context_wp([], 'f', Path(temporary), None, {}, None, None, None)
            self.assertEqual(result['status'], 'unavailable')
            self.assertFalse(result['full_contract_certificate'])

    def test_constructed_context_keeps_extra_bodies_out_of_independent_wp(self):
        with tempfile.TemporaryDirectory() as temporary:
            folder = Path(temporary)
            command = ['frama-c', 'ipv4/ipv4_frag.c', '-then', '-wp',
                       '-wp-rte', '-wp-fct', 'ipv4FindHole',
                       '-rte-initialized', 'ipv4FindHole']
            original = list(command)
            parser = argparse.ArgumentParser(); policy.add_arguments(parser)
            args = parser.parse_args([])
            def inspect(cmd, cwd, env, log, limit):
                self.assertIn('core/net_mem.c', cmd)
                self.assertIn(str(folder / 'entry.c'), cmd)
                self.assertNotIn('-wp', cmd)
                log.write_text('timeout')
                return -9, [], True
            result = policy.run_eva(command, 'ipv4/ipv4_frag.c', 'ipv4FindHole',
                                    folder, args, {}, inspect)
            self.assertEqual(command, original)
            self.assertNotIn('core/net_mem.c', command)
            self.assertEqual(result['entry_kind'], 'constructed-storage')
            self.assertFalse(result['full_contract_certificate'])
            self.assertFalse(result['copied_entry_contract'])
            self.assertEqual(result['entry_context_sha256'], policy.digest(folder / 'entry.c'))

    def test_explicit_c_initial_context_is_opt_in_and_does_not_change_wp(self):
        for lib_entry in (True, False):
            with self.subTest(lib_entry=lib_entry), tempfile.TemporaryDirectory() as temporary:
                folder = Path(temporary)
                key = ('ipv4/ipv4_frag.c', 'ipv4FindHole')
                context = dict(policy.EVA_CONTEXTS[key], lib_entry=lib_entry)
                command = ['frama-c', key[0], '-then', '-wp', '-wp-fct', key[1],
                           '-rte-initialized', key[1]]
                original = list(command)
                parser = argparse.ArgumentParser(); policy.add_arguments(parser)
                def inspect(cmd, cwd, env, log, limit):
                    self.assertIn('-lib-entry' if lib_entry else '-no-lib-entry', cmd)
                    self.assertNotIn('-no-lib-entry' if lib_entry else '-lib-entry', cmd)
                    log.write_text('timeout')
                    return -9, [], True
                with patch.dict(policy.EVA_CONTEXTS, {key: context}):
                    result = policy.run_eva(command, *key, folder, parser.parse_args([]), {}, inspect)
                self.assertEqual(command, original)
                self.assertFalse(result['full_contract_certificate'])
                self.assertEqual(result['entry_context']['lib_entry'], lib_entry)

    def test_automatic_context_keeps_extra_bodies_out_of_independent_wp(self):
        with tempfile.TemporaryDirectory() as temporary:
            folder = Path(temporary)
            command = ['frama-c', 'coap/coap_message.c', '-then', '-wp',
                       '-wp-fct', 'coapGetPayload', '-rte-initialized', 'coapGetPayload']
            original = list(command)
            parser = argparse.ArgumentParser(); policy.add_arguments(parser)
            def inspect(cmd, cwd, env, log, limit):
                self.assertIn('coap/coap_option.c', cmd)
                self.assertNotIn('-wp', cmd)
                log.write_text('timeout')
                return -9, [], True
            with patch.dict(policy.EVA_CONTEXTS, {}, clear=True):
                result = policy.run_eva(command, 'coap/coap_message.c', 'coapGetPayload',
                                        folder, parser.parse_args([]), {}, inspect)
            self.assertEqual(command, original)
            self.assertEqual(result['extra_units'], ['coap/coap_option.c'])
            self.assertTrue(result['copied_entry_contract'])
            self.assertFalse(result['full_contract_certificate'])

    def test_failed_eva_rerun_cannot_reuse_previous_snapshot(self):
        with tempfile.TemporaryDirectory(dir=policy.ROOT) as temporary:
            root = Path(temporary)
            source = root / 'sample.c'
            source.write_text('int f(int n) { return n; }')
            folder = root / 'eva'; folder.mkdir()
            (folder / 'eva.sav').write_text('previous successful snapshot')
            (folder / 'report.csv').write_text('previous report')
            command = ['frama-c', str(source.relative_to(policy.ROOT)), '-then', '-wp',
                       '-wp-rte', '-wp-fct', 'f', '-rte-initialized', 'f']
            parser = argparse.ArgumentParser(); policy.add_arguments(parser)
            args = parser.parse_args([])
            def timeout(cmd, cwd, env, log, limit):
                log.write_text('timeout before saving new results')
                return -9, [], True
            eva = policy.run_eva(command, str(source.relative_to(policy.ROOT)), 'f',
                                 folder, args, {}, timeout)
            context = policy.context_wp([], 'f', folder, args, {}, None, None, None)
            self.assertEqual(eva['status'], 'timeout')
            self.assertEqual(context['status'], 'unavailable')
            self.assertNotIn('target_status_counts', eva)

    def test_interrupted_eva_save_is_quarantined(self):
        for exit_code, timed_out in [(-9, True), (1, False)]:
            with self.subTest(exit_code=exit_code), tempfile.TemporaryDirectory(dir=policy.ROOT) as temporary:
                root = Path(temporary)
                source = root / 'sample.c'
                source.write_text('int f(int n) { return n; }')
                folder = root / 'eva'
                command = ['frama-c', str(source.relative_to(policy.ROOT)), '-then', '-wp',
                           '-wp-fct', 'f', '-rte-initialized', 'f']
                parser = argparse.ArgumentParser(); policy.add_arguments(parser)
                args = parser.parse_args([])
                def interrupted(cmd, cwd, env, log, limit):
                    log.write_text('interrupted during save')
                    (folder / 'eva.sav').write_bytes(b'partial gzip state')
                    return exit_code, [], timed_out
                eva = policy.run_eva(command, str(source.relative_to(policy.ROOT)), 'f',
                                     folder, args, {}, interrupted)
                self.assertEqual(eva['status'], 'timeout' if timed_out else 'tool_error')
                self.assertFalse((folder / 'eva.sav').exists())
                self.assertEqual((folder / 'eva-incomplete.sav').read_bytes(), b'partial gzip state')
                context = policy.context_wp([], 'f', folder, args, {}, None, None, None)
                self.assertEqual(context['status'], 'unavailable')

    def test_legacy_partial_snapshot_is_not_loaded_after_eva_failure(self):
        with tempfile.TemporaryDirectory() as temporary:
            folder = Path(temporary)
            (folder / 'eva.sav').write_bytes(b'partial state')
            (folder / 'result.json').write_text(json.dumps({'status': 'timeout'}))
            result = policy.context_wp([], 'f', folder,
                SimpleNamespace(eva_before_wp=True), {}, None, None, None)
            self.assertEqual(result['status'], 'unavailable')
            self.assertIn('timeout', result['reason'])

    def test_disabled_eva_context_ignores_previous_snapshot(self):
        with tempfile.TemporaryDirectory() as temporary:
            folder = Path(temporary)
            (folder / 'eva.sav').write_text('old snapshot')
            result = policy.context_wp([], 'f', folder,
                SimpleNamespace(eva_before_wp=False), {}, None, None, None)
            self.assertEqual(result['status'], 'disabled')
            self.assertFalse(result['full_contract_certificate'])

    def test_combined_attempt_without_new_report_cannot_reuse_old_success(self):
        with tempfile.TemporaryDirectory() as temporary:
            folder = Path(temporary)
            (folder / 'eva.sav').write_text('snapshot')
            (folder / 'proof.log').write_text('Values at end of function f:')
            combined = folder / 'combined'; combined.mkdir()
            (combined / 'report.json').write_text(json.dumps([
                {'goal':'f_assert_rte_1', 'function':'f', 'passed':True, 'verdict':'valid'}]))
            (combined / 'properties.csv').write_text('function\tstatus\nf\tValid\n')
            command = ['frama-c', '-wp-why3-config', 'why3.conf', '-then', '-wp',
                       '-wp-rte', '-wp-fct', 'f', '-wp-strategy', 'Memory',
                       '-wp-prover', 'qed', '-wp-report-json', 'old.json', '-wp-session', 'session']
            def no_report(cmd, cwd, env, log, limit, fail_fast):
                log.write_text('[wp] 1 goal scheduled\n')
                return 0, [], False
            result = policy.context_wp(command, 'f', folder,
                SimpleNamespace(eva_before_wp=True, context_wp_timeout=1), {}, no_report,
                lambda text: [], policy.check_wp_report)
            self.assertEqual(result['status'], 'unproved')
            self.assertFalse(result['full_contract_certificate'])
