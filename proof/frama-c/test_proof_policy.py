import argparse
import csv
import json
from types import SimpleNamespace
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import proof_policy as policy


class PolicyTests(unittest.TestCase):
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
            (None, None, True, True, 'unproved'),
        ]
        for kind, status, wp_valid, reachable, expected in cases:
            with self.subTest(case=(kind, status, wp_valid, reachable)), tempfile.TemporaryDirectory() as temporary:
                folder = Path(temporary)
                (folder / 'eva.sav').write_text('snapshot')
                (folder / 'proof.log').write_text('Values at end of function f:' if reachable else '')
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
        _, text = self.wrap('void f(void) { }')
        self.assertIn('{ f(); }', text)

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
