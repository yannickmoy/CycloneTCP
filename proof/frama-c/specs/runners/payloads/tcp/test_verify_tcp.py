#!/usr/bin/env python3
"""Regression tests for rejecting incomplete Eva proof reports."""
import csv
from pathlib import Path
import tempfile
import unittest
import verify_tcp as verify


class EvaGateTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.log = self.root / 'proof.log'
        self.report = self.root / 'proof.csv'
        self.text = '''Values at end of function tcpGetOption:
====== ANALYSIS SUMMARY ======
2 functions analyzed (out of 38): 5% coverage.
In these functions, 44 statements reached (out of 44): 100% coverage.
No errors or warnings raised during the analysis.
'''
        self.rows = []
        for kind in ['initialization'] * 24 + ['mem_access'] * 8 + [
                'signed_overflow', 'signed_overflow', 'pointer_alignment',
                'pointer_value', 'precondition', 'postcondition', 'loop invariant']:
            self.rows.append(dict(directory='core', file='tcp_misc.c', line='1',
                                  function='tcpGetOption', status='Valid',
                                  **{'property kind': kind, 'property': 'predicate'}))
        self.rows.append(dict(directory='proof', file='harness.c', line='1',
                              function='proofGetOption', status='Valid',
                              **{'property kind': 'precondition of tcpGetOption',
                                 'property': 'header'}))

    def check(self):
        self.log.write_text(self.text)
        with self.report.open('w') as stream:
            writer = csv.DictWriter(stream, fieldnames=list(self.rows[0]), delimiter='\t')
            writer.writeheader()
            writer.writerows(self.rows)
        return verify.check_eva(self.log, self.report, 'tcpGetOption', 'proofGetOption')

    def test_complete_report(self):
        self.assertEqual(self.check()['rte_properties'], 36)

    def test_unknown_rejected(self):
        self.rows[0]['status'] = 'Unknown'
        with self.assertRaises(RuntimeError): self.check()

    def test_assumed_safety_rejected(self):
        self.rows[0]['status'] = 'Considered valid'
        with self.assertRaises(RuntimeError): self.check()

    def test_dead_target_rejected(self):
        self.rows[0]['status'] = 'Dead'
        with self.assertRaises(RuntimeError): self.check()

    def test_missing_rte_rejected(self):
        self.rows.pop(0)
        with self.assertRaises(RuntimeError): self.check()

    def test_missing_call_precondition_rejected(self):
        self.rows.pop()
        with self.assertRaises(RuntimeError): self.check()

    def test_partial_coverage_rejected(self):
        self.text = self.text.replace('44 statements reached', '43 statements reached')
        with self.assertRaises(RuntimeError): self.check()

    def test_alarm_rejected_even_with_valid_report(self):
        self.text += '[eva:alarm] assertion got status unknown\n'
        with self.assertRaises(RuntimeError): self.check()

    def test_missing_summary_rejected(self):
        self.text = self.text.replace('====== ANALYSIS SUMMARY ======', '')
        with self.assertRaises(RuntimeError): self.check()

    def test_extra_analysis_rejected(self):
        self.text += '====== ANALYSIS SUMMARY ======\n'
        with self.assertRaises(RuntimeError): self.check()

    def test_missing_target_rejected(self):
        self.text = self.text.replace('tcpGetOption:', 'anotherFunction:')
        with self.assertRaises(RuntimeError): self.check()


if __name__ == '__main__':
    unittest.main()
