import copy
import unittest

import rerun_unresolved as replay


class ResumeTests(unittest.TestCase):
    def setUp(self):
        self.selected = ['unit.c:helper:1']
        self.hashes = {'unit.c': 'source-hash', 'proof/model.h': 'model-hash',
                       'proof/runner.py': 'runner-hash'}
        self.previous = {'selected': list(self.selected), 'sha256': dict(self.hashes),
                         'policy': copy.deepcopy(replay.POLICY)}

    def test_unchanged_inputs_and_settings_can_resume(self):
        replay.validate_resume(self.previous, self.selected, self.hashes)

    def test_changed_proof_inputs_are_rejected_even_with_unchanged_production(self):
        for path in ('proof/model.h', 'proof/runner.py', 'proof/new-model.h'):
            with self.subTest(path=path):
                hashes = dict(self.hashes, **{path: 'changed'})
                with self.assertRaisesRegex(ValueError, 'inputs changed'):
                    replay.validate_resume(self.previous, self.selected, hashes)

    def test_changed_analysis_settings_are_rejected(self):
        self.previous['policy']['eva_context_depth'] = 2
        with self.assertRaisesRegex(ValueError, 'settings differ'):
            replay.validate_resume(self.previous, self.selected, self.hashes)

    def test_different_selection_is_rejected(self):
        with self.assertRaisesRegex(ValueError, 'selection differs'):
            replay.validate_resume(self.previous, ['unit.c:other:1'], self.hashes)
