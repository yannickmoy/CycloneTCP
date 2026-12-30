#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-2.0-or-later
import json
from pathlib import Path
import tempfile
import unittest
from inventory import definitions, source_inventory
from verify_core import check_report, coverage_complete, discharged_status


class InventoryTests(unittest.TestCase):
    def test_definitions_include_disabled_and_inline(self):
        code = '''
int declaration(void);
#if FEATURE
static inline int function(int a) { if(a) { return a; } return 0; }
#else
const char *
alternative(void) { return "{fake_function()}"; }
#endif
/* int ignored(void) { return 1; } */
'''
        self.assertEqual([x['name'] for x in definitions(code)], ['function', 'alternative'])

    def test_absent_directory_rejected(self):
        with tempfile.TemporaryDirectory() as td:
            with self.assertRaises(ValueError): source_inventory(Path(td))

    def test_current_inventory_includes_all_source_files(self):
        inv = source_inventory()
        self.assertEqual(len(inv['sources']), 39)
        self.assertEqual(inv['function_count'], 395)
        self.assertEqual(len({f['name'] for f in inv['functions']}), 395)


class ProofGateTests(unittest.TestCase):
    def test_pending_repair_review_cannot_become_accepted_by_goal_count(self):
        self.assertEqual(discharged_status(False, True, {}), 'proved')
        self.assertEqual(discharged_status(False, True, {'reviewed': False}), 'unreviewed_target')
        self.assertEqual(discharged_status(True, True, {'reviewed': True}), 'audit_discharged')
        self.assertEqual(discharged_status(False, False, {'reviewed': True}), 'unreviewed_target')

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.path = Path(self.tmp.name) / 'report.json'
        self.goal = {'function': 'f', 'goal': 'typed_f_assert_rte_mem_access',
                     'passed': True, 'verdict': 'valid', 'smoke': False}

    def check(self, goals, expected=None, allow=()):
        self.path.write_text(json.dumps(goals))
        return check_report(self.path, {'f'} if expected is None else expected, allow)

    def test_valid(self):
        self.assertEqual(self.check([self.goal]), ({'f': 1}, {'f': 1}, []))

    def test_unknown_is_failure(self):
        self.goal.update(passed=False, verdict='unknown')
        self.assertEqual(len(self.check([self.goal])[2]), 1)

    def test_partial_report_rejected(self):
        with self.assertRaises(ValueError): self.check([self.goal], {'f', 'g'})

    def test_empty_rejected(self):
        with self.assertRaises(ValueError): self.check([])

    def test_duplicate_goal_rejected(self):
        with self.assertRaises(ValueError): self.check([self.goal, self.goal])

    def test_truncated_scheduled_report_rejected(self):
        self.path.write_text(json.dumps([self.goal]))
        with self.assertRaises(ValueError):
            check_report(self.path, {'f'}, scheduled=2)

    def test_unexpected_function_rejected(self):
        self.goal['function'] = 'another'
        with self.assertRaises(ValueError): self.check([self.goal])

    def test_missing_rte_rejected_without_explicit_exception(self):
        self.goal['goal'] = 'typed_f_ensures'
        with self.assertRaises(ValueError): self.check([self.goal])
        self.assertEqual(self.check([self.goal], allow={'f'})[2], [])

    def test_smoke_failure_retained(self):
        smoke = dict(self.goal, goal='typed_f_smoke', smoke=True, passed=False)
        self.assertEqual(len(self.check([self.goal, smoke])[2]), 1)

    def test_directory_gate_rejects_subset(self):
        inv = {'functions': [{'name': 'f'}, {'name': 'g'}]}
        self.assertFalse(coverage_complete(inv, {'f': {'status': 'proved'}}))

    def test_directory_gate_rejects_audit_results(self):
        inv = {'functions': [{'name': 'f'}]}
        self.assertFalse(coverage_complete(inv, {'f': {'status': 'audit_discharged'}}))

    def test_directory_gate_rejects_unproved(self):
        inv = {'functions': [{'name': 'f'}, {'name': 'g'}]}
        self.assertFalse(coverage_complete(inv, {'f': {'status': 'proved'}, 'g': {'status': 'unproved'}}))

    def test_directory_gate_accepts_exact_complete_set(self):
        inv = {'functions': [{'name': 'f'}]}
        self.assertTrue(coverage_complete(inv, {'f': {'status': 'proved'}}))


if __name__ == '__main__':
    unittest.main()
