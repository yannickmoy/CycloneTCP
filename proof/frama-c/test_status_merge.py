import unittest
from summarize_status import merge_broad_outcomes


class BroadMergeTests(unittest.TestCase):
    def baseline(self, status='unproved', context=None):
        r={'status':status,'summary_record':'earlier.json','summary_section':'results'}
        if context:r['context_proof']={'status':context}
        return {'f':r}

    def review(self, independent=(), contexts=()):
        return {'accepted_independent_ids':independent,'accepted_context_ids':contexts,
                'conditional_independent':{'f':['callee']},
                'conditional_contexts':{'f':'unproved callee'}}

    def test_raw_success_is_conditional_without_review(self):
        state=self.baseline()
        merge_broad_outcomes(state,{'results':{'f':{'status':'proved','context_proof':{'status':'context_proved'}}}},self.review())
        self.assertEqual(state['f']['status'],'conditional_callee_proof')
        self.assertEqual(state['f']['context_proof']['status'],'conditional_callee_proof')

    def test_reviewed_context_updates_diagnostics(self):
        state=self.baseline()
        merge_broad_outcomes(state,{'results':{'f':{'status':'wall_timeout','context_proof':{'status':'context_proved'}}}},self.review(contexts=['f']))
        self.assertEqual(state['f']['status'],'wall_timeout')
        self.assertEqual(state['f']['context_proof']['status'],'context_proved')
        self.assertEqual(state['f']['summary_record'],'completion-broad-results.json')

    def test_historical_context_keeps_its_provenance(self):
        state=self.baseline(context='context_proved')
        merge_broad_outcomes(state,{'results':{'f':{'status':'wall_timeout'}}},self.review())
        self.assertEqual(state['f']['context_proof']['status'],'context_proved')
        self.assertEqual(state['f']['context_summary_record'],'earlier.json')
        self.assertEqual(state['f']['summary_record'],'completion-broad-results.json')

    def test_timeout_does_not_erase_independent_history(self):
        state=self.baseline(status='proved')
        merge_broad_outcomes(state,{'results':{'f':{'status':'wall_timeout'}}},self.review())
        self.assertEqual(state['f']['status'],'proved')
        self.assertEqual(state['f']['summary_record'],'earlier.json')
        self.assertEqual(state['f']['latest_broad_status'],'wall_timeout')

    def test_reviewed_independent_replay_replaces_record(self):
        state=self.baseline(status='proved')
        merge_broad_outcomes(state,{'results':{'f':{'status':'proved'}}},self.review(independent=['f']))
        self.assertEqual(state['f']['status'],'proved')
        self.assertEqual(state['f']['summary_record'],'completion-broad-results.json')
