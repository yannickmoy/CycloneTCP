import importlib.util
import json
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import coordination_adapter as adapter


class AdapterTests(unittest.TestCase):
    def setUp(self):
        skill = Path(__file__).resolve().parents[5] / 'LEANin'
        self.c = adapter.load_helper(skill)
        self.tmp = tempfile.TemporaryDirectory(); self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.base = self.root / 'proof/frama-c/codebase'
        self.base.mkdir(parents=True)
        self.queue = self.c.Queue(self.root / 'external/queue.sqlite3')
        result = self.root / 'result.json'; result.write_text('{"status":"partial"}')
        handoff = self.root / 'HANDOFF.md'; handoff.write_text('Scoped, unreviewed.')
        self.entry = {'identities': ['f'], 'result': str(result), 'result_sha256': self.c.sha256(result),
                      'handoff': str(handoff), 'handoff_sha256': self.c.sha256(handoff)}
        self.write('continuous-dispatch-20261230.json', {'lanes': {'lane': {'reserved_identities': ['f'], 'state_file': 'lane.json'}}})
        self.write('lane.json', {'completed': [self.entry], 'status': 'active', 'active_pool': ['f'], 'next_pools': []})
        self.write('investigations/index.json', {'packages': []})
        self.write('eva-first-investigation-queue.json', {'items': [{'identity': 'f'}]})

    def write(self, name, data):
        path = self.base / name; path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(data)); return path

    def sync(self):
        return adapter.sync(self.root, self.queue, self.c)

    def test_sync_and_restart_are_idempotent_and_leave_sources_unchanged(self):
        original = {p: p.read_bytes() for p in self.base.rglob('*') if p.is_file()}
        first = self.sync(); revision = first['revision']
        self.assertEqual(first['pending_integration_count'], 1)
        self.queue = self.c.Queue(self.queue.path)
        self.assertEqual(self.sync()['revision'], revision)
        self.assertEqual(original, {p: p.read_bytes() for p in original})
        self.assertEqual(self.queue.verify()['submissions_checked'], 1)

    def test_declared_hash_mismatch_is_not_imported(self):
        Path(self.entry['result']).write_text('changed')
        with self.assertRaisesRegex(ValueError, 'hash mismatch'):
            self.sync()
        self.assertFalse(self.queue.snapshot()['submissions'])

    def test_hash_based_historical_path_resolution(self):
        entry = dict(self.entry, evidence=str(self.root)); del entry['result']; del entry['handoff']
        self.write('lane.json', {'completed': [entry]})
        self.assertEqual(self.sync()['pending_integration_count'], 1)
        (self.root / 'result-duplicate.json').write_bytes(Path(self.entry['result']).read_bytes())
        with self.assertRaisesRegex(ValueError, 'ambiguous'):
            self.sync()

    def register_fixture(self, identities=None):
        record = {'identities': identities or ['f'], 'result': self.c.bound(self.entry['result']),
                  'handoff': self.c.bound(self.entry['handoff']), 'reviewed': False, 'accepted': False, 'certified': False,
                  'local_handoff': 'proof/frama-c/codebase/investigations/package/HANDOFF.md'}
        copy_path = self.root / record['local_handoff']
        copy_path.parent.mkdir(parents=True, exist_ok=True)
        copy_path.write_bytes(Path(self.entry['handoff']).read_bytes())
        path = self.write('investigations/package/record.json', record)
        ref = self.c.bound(path)
        self.write('investigations/index.json', {'packages': [{'record': 'investigations/package/record.json',
                   'identities': record['identities'], 'sha256': ref['sha256']}]})
        self.write('eva-first-investigation-queue.json', {'items': [{'identity': i,
                   'review_record': 'investigations/package/record.json', 'review_record_sha256': ref['sha256']} for i in record['identities']]})

    def test_only_exact_registry_match_acknowledges_delivery_without_acceptance(self):
        self.sync(); self.register_fixture()
        out = self.sync()
        self.assertEqual((out['registered'], out['pending_integration_count'], out['accepted_current']), (1, 0, 0))
        self.assertEqual(self.sync()['revision'], out['revision'])

    def test_other_scope_not_acknowledged(self):
        self.register_fixture(['g'])
        self.assertEqual(self.sync()['pending_integration_count'], 1)

    def test_changed_registry_receipt_rejected(self):
        self.register_fixture()
        (self.base / 'investigations/package/record.json').write_text('{}')
        with self.assertRaises((ValueError, KeyError)):
            self.sync()

    def test_missing_registered_handoff_is_not_acknowledged(self):
        self.sync(); self.register_fixture()
        (self.base / 'investigations/package/HANDOFF.md').unlink()
        with self.assertRaises(OSError):
            self.sync()
        self.assertEqual(self.c.status(self.queue.snapshot())['registered'], 0)

    def test_corrupt_frozen_snapshot_rejected(self):
        self.sync()
        folder = self.queue.path.parent / (self.queue.path.name + '.snapshots')
        next(folder.glob('*.json')).write_text('tampered')
        with self.assertRaisesRegex(ValueError, 'immutable'):
            self.sync()


if __name__ == '__main__':
    unittest.main()
