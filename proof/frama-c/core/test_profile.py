#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-2.0-or-later
"""Fail-closed profile-report regression tests; no prover execution needed."""
import hashlib
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch
import check_profile


class ProfileReportTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.out = self.root / 'out'
        self.out.mkdir()
        self.summary = self.out / 'summary.json'
        self.profile = self.root / 'proof/frama-c/core/config/net_config.h'
        for name in ['core/example.c', 'proof/frama-c/core/config/net_config.h',
                     'proof/frama-c/tcp/config/net_config.h', 'proof/frama-c/config/net_config.h',
                     'proof/frama-c/config/os_port_config.h', 'proof/frama-c/core/check_profile.py',
                     'proof/frama-c/core/inventory.py', 'proof/frama-c/verify.py',
                     *check_profile.verify.approved_baseline.INPUTS]:
            path = self.root / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text('/* fixture */\n')
        self.inv = {'function_count': 1, 'functions': [{'name': 'example', 'file': 'core/example.c'}],
                    'sources': {'core/example.c': {'sha256': hashlib.sha256((self.root / 'core/example.c').read_bytes()).hexdigest()}}}

    def run_profile(self, mutate=False, source_error=False):
        def completed(*args):
            if mutate: self.profile.write_text('#define FEATURE 0\n')
            return [('core/example.c', {'excluded_functions': [], 'functions': ['example'],
                                      'compiled_functions': ['example'], 'native_byte_identical': True})]
        with patch.object(sys, 'argv', ['check_profile.py', '--out', str(self.out)]), \
             patch.object(check_profile, 'ROOT', self.root), \
             patch.object(check_profile, 'source_inventory', return_value=self.inv), \
             patch.object(check_profile.verify, 'check_source', side_effect=ValueError('bad source') if source_error else None), \
             patch.object(check_profile.verify, 'output', side_effect=lambda cmd: '33.0 (Arsenic)' if cmd[0] == 'frama-c' else '14.2.0'), \
             patch.object(check_profile.concurrent.futures, 'ThreadPoolExecutor') as pool:
            pool.return_value.__enter__.return_value.map.side_effect = completed
            return check_profile.main()

    def test_failed_rerun_removes_old_success(self):
        self.summary.write_text('{"all_functions_present": true}')
        with self.assertRaises(ValueError): self.run_profile(source_error=True)
        self.assertFalse(self.summary.exists())

    def test_configuration_change_rejected_without_summary(self):
        self.summary.write_text('{"all_functions_present": true}')
        with self.assertRaisesRegex(ValueError, 'Input changed'):
            self.run_profile(mutate=True)
        self.assertFalse(self.summary.exists())

    def test_summary_binds_configuration_and_tools(self):
        import json
        self.assertFalse(self.run_profile())
        result = json.loads(self.summary.read_text())
        self.assertEqual(result['configuration']['machdep'], 'x86_64')
        self.assertIn('proof/frama-c/core/config/net_config.h', result['sha256'])
        for name in check_profile.verify.approved_baseline.INPUTS:
            self.assertIn(name, result['sha256'])
        self.assertEqual(result['common_base'], check_profile.verify.COMMON_BASE)
        self.assertEqual(result['tools']['frama-c'], '33.0 (Arsenic)')


if __name__ == '__main__':
    unittest.main()
