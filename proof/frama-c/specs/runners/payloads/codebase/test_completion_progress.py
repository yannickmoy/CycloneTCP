import json
from pathlib import Path
import tempfile
import unittest

from completion_progress import snapshot


class ProgressTests(unittest.TestCase):
    def test_partial_success_remains_diagnostic(self):
        with tempfile.TemporaryDirectory() as temporary:
            run = Path(temporary)
            folder = run / 'a.c/f'
            folder.mkdir(parents=True)
            (folder / 'result.json').write_text('{"status":"proved"}')
            result = snapshot(run, ['a.c:f:1'])
            self.assertEqual(result['phase'], 'partial_diagnostics_not_certificates')
            self.assertEqual(result['recorded_count'], 1)
            self.assertNotIn('summary_sha256', result)

    def test_incomplete_json_is_not_a_completed_attempt(self):
        with tempfile.TemporaryDirectory() as temporary:
            run = Path(temporary)
            folder = run / 'a.c/f'
            folder.mkdir(parents=True)
            (folder / 'result.json').write_text('{')
            (folder.parent / 'profile.json').write_text('{')
            self.assertEqual(snapshot(run, ['a.c:f:1'])['recorded_count'], 0)

    def test_build_failure_accounts_for_every_selected_function(self):
        with tempfile.TemporaryDirectory() as temporary:
            run = Path(temporary)
            (run / 'a.c').mkdir()
            (run / 'a.c/profile.json').write_text(json.dumps({
                'file': 'a.c', 'status': 'native_compile_error'}))
            result = snapshot(run, ['a.c:f:1', 'a.c:g:1'])
            self.assertEqual(result['status_counts'], {'native_compile_error': 2})
            self.assertEqual(result['context_candidate_count'], 0)

    def test_final_summary_requires_exact_selection_and_counts(self):
        with tempfile.TemporaryDirectory() as temporary:
            run = Path(temporary)
            report = {'selected_count': 1, 'results': {'a.c:f:1': {'status': 'proved'}},
                      'status_counts': {'proved': 1}}
            path = run / 'summary.json'
            path.write_text(json.dumps(report))
            with self.assertRaises(ValueError):
                snapshot(run, ['a.c:g:1'])
            report['status_counts'] = {'proved': 2}
            path.write_text(json.dumps(report))
            with self.assertRaises(ValueError):
                snapshot(run, ['a.c:f:1'])

    def test_completed_context_is_still_a_review_candidate(self):
        with tempfile.TemporaryDirectory() as temporary:
            run = Path(temporary)
            report = {'selected_count': 1,
                      'results': {'a.c:f:1': {'status': 'unproved',
                          'context_proof': {'status': 'context_proved'}}},
                      'status_counts': {'unproved': 1}}
            (run / 'summary.json').write_text(json.dumps(report))
            result = snapshot(run, ['a.c:f:1'])
            self.assertTrue(result['phase'].startswith('completed'))
            self.assertEqual(result['context_candidate_count'], 1)
            self.assertIn('require review', result['scope'])
