import json
from pathlib import Path
import tempfile
import unittest

import investigation_contracts as m


class CandidateCatalogTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        (self.root / 'contracts/packages/example/v1').mkdir(parents=True)
        (self.root / 'contracts/catalog.json').write_text(json.dumps({'entries': [{
            'repository': 'CycloneTCP', 'source': 'api.c',
            'contracts': [{'function': 'api', 'definition': True}],
        }]}))
        self.sidecar = self.root / 'contracts/packages/example/v1/api.acsl.in'
        self.sidecar.write_text('function api:\n  contract:\n  requires condition;\n')

    def test_multiple_variants_remain_explicit_alternatives(self):
        other = self.sidecar.parent.parent / 'v2/api.acsl'
        other.parent.mkdir()
        other.write_text('function api:\n  contract:\n  requires different;\n')
        data = m.build(self.root)
        self.assertEqual(data['variant_count'], 2)
        self.assertEqual(data['function_name_count'], 1)
        self.assertEqual(m.verify(self.root, data)['proofs_accepted'], 0)
        self.assertEqual(data['entries'][0]['kind'], 'profile_resolved_importer_template')

    def test_changed_sidecar_fails(self):
        data = m.build(self.root)
        self.sidecar.write_text('function api:\n contract:\n requires stronger;\n')
        with self.assertRaisesRegex(ValueError, 'Changed candidate'):
            m.verify(self.root, data)

    def test_missing_source_binding_is_visible_not_invented(self):
        self.sidecar.write_text('function private_api:\n  contract:\n  assigns \\nothing;\n')
        data = m.build(self.root)
        self.assertEqual(data['entries'][0]['definition_lookup_candidates']['private_api'], [])

    def test_body_annotations_not_mislabeled_as_importer_contracts(self):
        self.sidecar.unlink()
        (self.sidecar.parent / 'loop.acsl').write_text('/*@ loop invariant i >= 0; */\n')
        entry = m.build(self.root)['entries'][0]
        self.assertEqual(entry['functions'], [])
        self.assertEqual(entry['kind'], 'retained_logic_or_body_annotations')


if __name__ == '__main__':
    unittest.main()
