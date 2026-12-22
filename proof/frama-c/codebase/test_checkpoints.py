import json
from pathlib import Path
import tempfile
import unittest
from checkpoints import Checkpoints, atomic_json, lock_output, check_rebuilt_profile


class CheckpointTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.out = Path(self.tmp.name)
        self.units = {'a.c': [{'id': 'a.c:f:1'}, {'id': 'a.c:g:1'}]}
        self.saved = Checkpoints(self.out, {'inputs': 'original'}, self.units)

    def test_resume_requires_identical_inputs(self):
        Checkpoints(self.out, {'inputs': 'original'}, self.units, True)
        with self.assertRaises(ValueError):
            Checkpoints(self.out, {'inputs': 'changed'}, self.units, True)
        with self.assertRaises(ValueError):
            Checkpoints(self.out, {'inputs': 'original'}, self.units)

    def test_legacy_results_are_not_resumable(self):
        self.saved.manifest.unlink()
        with self.assertRaises(ValueError):
            Checkpoints(self.out, {}, self.units, True)

    def test_partial_checkpoint_and_tampered_evidence(self):
        evidence = self.out / 'log'
        evidence.write_text('evidence')
        self.saved.save('a.c', {}, {'a.c:f:1': {'status': 'unproved'},
                                  'a.c:g:1': {'status': 'not_attempted'}},
                        self.saved.evidence([evidence]))
        self.assertEqual(set(self.saved.load('a.c')['results']), {'a.c:f:1'})
        with self.assertRaises(ValueError):
            self.saved.check({'a.c': {}}, {'a.c:f:1': {'status': 'unproved'}})
        evidence.write_text('changed')
        with self.assertRaises(ValueError):
            self.saved.load('a.c')

    def test_complete_aggregation_and_foreign_identity(self):
        results = {f['id']: {'status': 'unproved'} for f in self.units['a.c']}
        self.saved.save('a.c', {'status': 'parsed'}, results, {})
        self.saved.check({'a.c': {'status': 'parsed'}}, results)
        with self.assertRaises(ValueError):
            self.saved.check({'a.c': {'status': 'changed'}}, results)
        with self.assertRaises(ValueError):
            self.saved.save('a.c', {}, {'foreign': {'status': 'proved'}}, {})

    def test_output_lock(self):
        with lock_output(self.out):
            with self.assertRaises(ValueError):
                lock_output(self.out)

    def test_atomic_failure_preserves_previous_document(self):
        path = self.out / 'data.json'
        atomic_json(path, {'original': True})
        with self.assertRaises(TypeError):
            atomic_json(path, {'invalid': object()})
        self.assertEqual(json.loads(path.read_text()), {'original': True})
        self.assertEqual(list(self.out.glob('.data.json.*')), [])

    def test_rebuilt_profile_checks_configuration(self):
        check_rebuilt_profile({'status': 'parsed', 'contract_interfaces': [1]}, {'status': 'parsed'})
        with self.assertRaises(ValueError):
            check_rebuilt_profile({'status': 'parsed'}, {'status': 'native_compile_error'})
