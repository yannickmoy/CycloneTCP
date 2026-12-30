import json
from pathlib import Path
import tempfile
import unittest

import integrate_submissions as m


class RegistrationTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.base = Path(self.tmp.name)
        self.root = self.base / 'project'
        self.root.mkdir()
        self.identity = 'api.c:api:1'
        (self.root / 'api.c').write_text('void api(void) {}\n')
        self.queue = self.root / 'proof/frama-c/codebase/eva-first-investigation-queue.json'
        m.write(self.queue, {'items': [{'identity': self.identity, 'function': 'api', 'stage': 'investigate',
                                      'reviewed': False, 'review_record': 'old.json',
                                      'current_source_revalidation_required': True}],
                             'stage_counts': {'investigate': 1}})
        self.campaign = self.base / 'workers'
        self.worker = self.campaign / 'worker-dhcp'
        self.worker.mkdir(parents=True)
        self.result = self.worker / 'result-api.json'
        m.write(self.result, {'targets': [{'identity': self.identity}], 'reviewed': False,
                              'accepted': False, 'certified': False, 'helper': 'not_a_primary'})
        (self.worker / 'HANDOFF_API.md').write_text('Partial proof; model gap remains.\n')
        self.plan = self.base / 'plan.json'

    def test_registration_preserves_history_and_revalidation_without_acceptance(self):
        m.build(self.root, self.campaign, self.plan)
        m.apply(self.root, self.plan)
        self.assertEqual(m.verify(self.root)['proofs_accepted'], 0)
        row = json.loads(self.queue.read_text())['items'][0]
        self.assertEqual(row['stage'], 'investigated_parallel_qualified')
        self.assertTrue(row['current_source_revalidation_required'])
        self.assertEqual(row['integration_history'][0]['previous']['review_record'], 'old.json')
        self.assertFalse(row['reviewed'])

    def test_changed_result_rejected_before_publication(self):
        m.build(self.root, self.campaign, self.plan)
        self.result.write_text('{}\n')
        with self.assertRaisesRegex(ValueError, 'changed bound evidence'):
            m.apply(self.root, self.plan)
        self.assertFalse((self.queue.parent / 'investigations').exists())

    def test_concurrent_queue_edit_rejected(self):
        m.build(self.root, self.campaign, self.plan)
        self.queue.write_text(self.queue.read_text() + ' ')
        with self.assertRaisesRegex(ValueError, 'Queue changed'):
            m.apply(self.root, self.plan)

    def test_ambiguous_names_rejected_and_helpers_excluded(self):
        row = {'identity': self.identity, 'function': 'api'}
        self.assertEqual(m.primary_ids({'target': 'api', 'support': ['helper']}, {self.identity: row}), [self.identity])
        with self.assertRaisesRegex(ValueError, 'ambiguous'):
            m.primary_ids({'target': 'api'}, {'a': row, 'b': dict(row, identity='other.c:api:1')})
        self.assertEqual(m.primary_ids({'targets': {'role': {'identity': self.identity}}}, {self.identity: row}), [self.identity])
        self.assertEqual(m.primary_ids({'target': self.identity, 'identity': {'source_audit': 'not a primary'}}, {self.identity: row}), [self.identity])

    def test_duplicate_primary_packages_rejected(self):
        m.write(self.worker / 'result-other.json', {'target': self.identity})
        (self.worker / 'HANDOFF_OTHER.md').write_text('Duplicate\n')
        m.build(self.root, self.campaign, self.plan)
        with self.assertRaisesRegex(ValueError, 'Multiple packages'):
            m.apply(self.root, self.plan)

    def test_external_tampering_detected_and_local_mode_explicit(self):
        m.build(self.root, self.campaign, self.plan)
        m.apply(self.root, self.plan)
        self.result.write_text('{}\n')
        with self.assertRaisesRegex(ValueError, 'changed bound evidence'):
            m.verify(self.root)
        self.assertFalse(m.verify(self.root, external=False)['external_results_rehashed'])

    def test_followup_plan_skips_unchanged_registered_package(self):
        m.build(self.root, self.campaign, self.plan)
        m.apply(self.root, self.plan)
        followup = self.base / 'followup.json'
        counts = m.build(self.root, self.campaign, followup)
        self.assertEqual(counts, {'packages': 0, 'functions': 0})
        self.assertEqual(json.loads(followup.read_text())['already_registered'], ['dhcp-api'])
        m.apply(self.root, followup)
        self.assertEqual(m.verify(self.root)['functions_checked'], 1)

    def test_historical_overlap_does_not_replace_newer_record(self):
        m.build(self.root, self.campaign, self.plan)
        original_plan = json.loads(self.plan.read_text())
        m.apply(self.root, self.plan)
        before = json.loads(self.queue.read_text())['items'][0]['review_record']
        entry = original_plan['packages'][0]
        entry['id'] = 'legacy-dhcp-api'
        entry['relationship'] = 'historical_supplement'
        historical = self.base / 'historical.json'
        m.write(historical, {'queue_before': m.ref(self.queue), 'packages': [entry]})
        m.apply(self.root, historical)
        row = json.loads(self.queue.read_text())['items'][0]
        self.assertEqual(row['review_record'], before)
        self.assertEqual(len(row['historical_investigation_supplements']), 1)
        self.assertEqual(m.verify(self.root)['packages_checked'], 2)
        self.assertEqual(m.verify(self.root)['functions_checked'], 1)


if __name__ == '__main__':
    unittest.main()
