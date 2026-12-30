import importlib.util
from pathlib import Path
import tempfile
import unittest

HERE=Path(__file__).resolve().parent

class InventoryTests(unittest.TestCase):
    def module(self):
        self.assertTrue((HERE/'inventory.py').exists(), 'codebase inventory is not implemented')
        spec=importlib.util.spec_from_file_location('codebase_inventory',HERE/'inventory.py')
        m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
    def test_duplicates_variants_and_legacy_comments_preserved(self):
        m=self.module()
        with tempfile.TemporaryDirectory() as d:
            r=Path(d);(r/'ipv4').mkdir();(r/'ipv6').mkdir();(r/'proof').mkdir()
            (r/'ipv4/a.c').write_bytes(b'/* legacy \x96 */\n#if X\nint f(void){return 1;}\n#else\nint f(void){return 2;}\n#endif\n')
            (r/'ipv6/a.c').write_text('int f(void){return 3;}\n')
            (r/'proof/fake.c').write_text('int fake(void){return 0;}')
            (r/'fixes/before').mkdir(parents=True)
            (r/'fixes/before/a.c').write_text('int historical(void){return 0;}')
            (r/'fixes/regression.c').write_text('int fixture(void){return 0;}')
            inv=m.source_inventory(r)
            self.assertEqual(len(inv['functions']),3)
            self.assertEqual(len({f['id'] for f in inv['functions']}),3)
            self.assertEqual({f['file'] for f in inv['functions']},{'ipv4/a.c','ipv6/a.c'})
    def test_empty_scope_rejected(self):
        m=self.module()
        with tempfile.TemporaryDirectory() as d:
            with self.assertRaises(ValueError):m.source_inventory(Path(d))

if __name__=='__main__':unittest.main()

class AcceptanceTests(unittest.TestCase):
    def test_diagnostic_overrides_cannot_grant_review_or_escape_selection(self):
        m=self.module()
        declared={('a.c','f'):{'file':'a.c','name':'f','reviewed':True,'model':'Typed'}}
        selected=[{'file':'a.c','name':'f'}]
        result=m.diagnostic_targets(declared,[{'file':'a.c','name':'f','reviewed':True,'model':'Bytes'}],selected)
        self.assertFalse(result[('a.c','f')]['reviewed'])
        self.assertEqual(result[('a.c','f')]['model'],'Bytes')
        self.assertTrue(declared[('a.c','f')]['reviewed'])
        for overrides in ({},[{}],[{'file':'b.c','name':'g'}],
                          [{'file':'a.c','name':'f'},{'file':'a.c','name':'f'}]):
            with self.subTest(overrides=overrides),self.assertRaises(ValueError):
                m.diagnostic_targets(declared,overrides,selected)

    def module(self):
        self.assertTrue((HERE/'verify_codebase.py').exists(),'codebase proof driver is not implemented')
        import sys
        sys.path.insert(0,str(HERE))
        spec=importlib.util.spec_from_file_location('verify_codebase',HERE/'verify_codebase.py')
        m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
    def test_hash_change_rejected(self):
        m=self.module()
        with tempfile.TemporaryDirectory() as d:
            r=Path(d);(r/'a').write_text('before');h={'a':m.digest(r/'a')};(r/'a').write_text('after')
            with self.assertRaises(ValueError):m.check_hashes(r,h)
    def test_positive_requires_presence_unique_variant_and_review(self):
        m=self.module();good={'present':True,'variants_in_file':1,'reviewed':True}
        self.assertTrue(m.eligible(good))
        for k,v in [('present',False),('variants_in_file',2),('reviewed',False)]:
            self.assertFalse(m.eligible({**good,k:v}))
    def test_nonempty_exact_coverage_required(self):
        m=self.module()
        self.assertFalse(m.complete_scope([],{}))
        self.assertFalse(m.complete_scope(['a','b'],{'a':{'status':'proved'}}))
        self.assertFalse(m.complete_scope(['a'],{'a':{'status':'unreviewed_target'}}))
        self.assertTrue(m.complete_scope(['a'],{'a':{'status':'proved'}}))

class DiagnosticGateTests(unittest.TestCase):
    module=AcceptanceTests.module
    def test_unsupported_predicate_warning_is_not_a_blocker(self):
        m=self.module()
        self.assertEqual([],m.blocking_warnings('Allocation, initialization and danglingness not yet implemented'))
        self.assertIn('might be unsound',m.blocking_warnings('not yet implemented; might be unsound'))
    def test_generated_profile_change_rejected(self):
        m=self.module()
        self.assertTrue(hasattr(m,'check_profile_hashes'),'generated-profile hash check missing')
        with tempfile.TemporaryDirectory() as d:
            out=Path(d);cfg=out/'ipv4__a.c/config/net_config.h';cfg.parent.mkdir(parents=True);cfg.write_text('before')
            profiles={'ipv4/a.c':{'config_sha256':m.digest(cfg)}};cfg.write_text('after')
            with self.assertRaises(ValueError):m.check_profile_hashes(out,profiles)
