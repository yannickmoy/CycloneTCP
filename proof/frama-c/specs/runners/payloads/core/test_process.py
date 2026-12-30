import os
from pathlib import Path
import sys
import tempfile
import unittest
import verify_core

class ProcessGateTests(unittest.TestCase):
    def run_command(self, code, limit=2, fail_fast=True):
        with tempfile.TemporaryDirectory() as td:
            log=Path(td)/'proof.log'
            return verify_core.run_proof_process([sys.executable,'-c',code],Path(td),os.environ.copy(),log,limit,fail_fast)

    def test_missing_dependency_stops_without_acceptance(self):
        code="import time; print('Neither code nor specification for function callee',flush=True); time.sleep(10)"
        status,blocked,timed=self.run_command(code)
        self.assertNotEqual(status,0)
        self.assertEqual(blocked,['Neither code nor specification'])
        self.assertFalse(timed)

    def test_model_warning_stops_without_acceptance(self):
        code="import time; print('Accessing union fields might be unsound',flush=True); time.sleep(10)"
        status,blocked,timed=self.run_command(code)
        self.assertNotEqual(status,0)
        self.assertEqual(blocked,['might be unsound'])
        self.assertFalse(timed)

    def test_generated_assigns_continues_analysis_but_remains_an_acceptance_warning(self):
        code = "import time; print('Neither code nor explicit assigns for function callee, generating default clauses.', flush=True); time.sleep(0.2); print('report ready')"
        status, blocked, timed = self.run_command(code)
        self.assertEqual(status, 0)
        self.assertEqual(blocked, [])
        self.assertIn('Neither code nor explicit assigns', verify_core.BLOCKING_WARNINGS)
        self.assertFalse(timed)

    def test_clean_process_completes(self):
        self.assertEqual(self.run_command("print('report ready')"),(0,[],False))

    def test_not_implemented_warning_does_not_stop_analysis(self):
        code = "import time; print('alignment not yet implemented', flush=True); time.sleep(0.3); print('report ready')"
        self.assertEqual(self.run_command(code), (0, [], False))

    def test_limit_is_failure(self):
        status,blocked,timed=self.run_command('import time; time.sleep(10)',limit=0.1)
        self.assertNotEqual(status,0)
        self.assertEqual(blocked,[])
        self.assertTrue(timed)

    def test_degenerated_goal_finishes_report_without_becoming_acceptable(self):
        code = "import time; print('[wp] [Timeout] goal (Degenerated, 4 warnings)', flush=True); time.sleep(0.2); print('report ready')"
        self.assertEqual(self.run_command(code), (0, [], False))
        self.assertIn('Degenerated', verify_core.BLOCKING_WARNINGS)
