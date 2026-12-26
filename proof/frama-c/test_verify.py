#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-2.0-or-later
"""Regression checks for the proof result gate, not the C implementation."""
import copy
import json
from pathlib import Path
import tempfile
import unittest
import verify


class ReportGate(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.path = Path(self.tmp.name) / 'wp.json'
        self.valid = [{'goal': 'typed_f_assert_rte_mem_access', 'function': 'f',
                       'passed': True, 'verdict': 'valid', 'smoke': False}]

    def check(self, report, expected={'f'}):
        self.path.write_text(json.dumps(report))
        return verify.check_report(self.path, expected)

    def test_accepts_valid_report(self):
        self.assertEqual(self.check(self.valid), ({'f': 1}, {'f': 1}))

    def test_rejects_empty_report(self):
        with self.assertRaises(RuntimeError):
            self.check([])

    def test_rejects_unknown_even_with_passed_flag(self):
        report = copy.deepcopy(self.valid)
        report[0]['verdict'] = 'unknown'
        with self.assertRaises(RuntimeError):
            self.check(report)

    def test_rejects_missing_function(self):
        with self.assertRaises(RuntimeError):
            self.check(self.valid, {'f', 'g'})

    def test_rejects_no_rte_obligations(self):
        report = copy.deepcopy(self.valid)
        report[0]['goal'] = 'typed_f_ensures'
        with self.assertRaises(RuntimeError):
            self.check(report)

    def test_rejects_smoke_failure(self):
        report = self.valid + [{'goal': 'contradictory_requires', 'function': 'f',
                               'smoke': True, 'passed': False, 'verdict': 'valid'}]
        with self.assertRaises(RuntimeError):
            self.check(report)

    def test_accepts_surviving_smoke(self):
        report = self.valid + [{'goal': 'smoke', 'function': 'f',
                               'smoke': True, 'passed': True, 'verdict': 'timeout'}]
        self.assertEqual(self.check(report), ({'f': 1}, {'f': 1}))

    def test_comment_comparison_keeps_literal_contents(self):
        self.assertEqual(verify.tokens('int x;'), verify.tokens('/*@ assigns x; */ int x;'))
        self.assertNotEqual(verify.tokens('puts("/* a */");'),
                            verify.tokens('puts("/* b */");'))
        self.assertNotEqual(verify.tokens('x++;'), verify.tokens('x--;'))

    def test_feature_contract_guards_strip_comments_only(self):
        for feature in ['NDP_SUPPORT', 'ETH_LLC_SUPPORT']:
            guard = ('#if (' + feature + ' == ENABLED)\n'
                     '/*@ assigns x; */\n#else\n'
                     '/*@ assigns \\nothing; */\n#endif\n')
            self.assertEqual(verify.tokens(guard + 'int x;'),
                             verify.tokens('int x;'))

    def test_feature_contract_guards_keep_executable_and_unknown_branches(self):
        guard = ('#if (ETH_LLC_SUPPORT == ENABLED)\n'
                 '/*@ assigns x; */\n#else\n'
                 '/*@ assigns \\nothing; */\n#endif\n')
        for changed in [guard.replace('#else\n', '#else\nx++;\n'),
                        guard.replace('/*@ assigns x; */', 'int x;'),
                        guard.replace('ETH_LLC_SUPPORT', 'UNKNOWN_SUPPORT')]:
            self.assertNotEqual(verify.tokens(changed), [])

    def test_no_rtos_ethernet_guard_strips_only_its_annotation(self):
        guard = ('#if defined(_OS_PORT_NONE_H) && (ETH_SUPPORT == ENABLED)\n'
                 '/*@ requires x != 0; assigns *x; */\n#endif\n')
        self.assertEqual(verify.tokens(guard + 'void f(int *x) { *x = 1; }'),
                         verify.tokens('void f(int *x) { *x = 1; }'))
        for changed in [guard.replace('#endif', '*x = 2;\n#endif'),
                        guard.replace('/*@', 'int changed;\n/*@'),
                        guard.replace('#endif', '#else\nint changed;\n#endif'),
                        guard.replace('ETH_SUPPORT', 'UNKNOWN_SUPPORT')]:
            with self.subTest(changed=changed):
                self.assertNotEqual(verify.tokens(changed), [])


class RetryGate(unittest.TestCase):
    def setUp(self):
        self.old = {'goal': 'f_call_requires', 'property': 'requires', 'function': 'f',
                    'file': 'f.c', 'line': 10, 'passed': False, 'verdict': 'unknown'}
        self.proved = dict(self.old, passed=True, verdict='valid')

    def test_merges_matching_proof(self):
        self.assertEqual(verify.merge_retry([self.old], [self.proved]), [self.proved])

    def test_retains_unrelated_failure(self):
        other = dict(self.old, goal='f_other')
        merged = verify.merge_retry([self.old, other], [self.proved])
        self.assertIs(merged[1], other)
        self.assertFalse(merged[1]['passed'])

    def test_rejects_unknown_goal(self):
        with self.assertRaises(RuntimeError):
            verify.merge_retry([self.old], [dict(self.proved, goal='different')])

    def test_rejects_changed_metadata(self):
        with self.assertRaises(RuntimeError):
            verify.merge_retry([self.old], [dict(self.proved, line=11)])

    def test_rejects_unproved_retry(self):
        with self.assertRaises(RuntimeError):
            verify.merge_retry([self.old], [self.old])

    def test_rejects_duplicate_retry(self):
        with self.assertRaises(RuntimeError):
            verify.merge_retry([self.old], [self.proved, self.proved])

    def test_rejects_replacing_smoke(self):
        with self.assertRaises(RuntimeError):
            verify.merge_retry([dict(self.old, smoke=True)], [self.proved])


if __name__ == '__main__':
    unittest.main()
