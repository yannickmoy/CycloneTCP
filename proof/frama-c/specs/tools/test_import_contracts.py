"""Semantic migration checks, not new certificates for production functions."""
import importlib.util
import json
from pathlib import Path
import subprocess
import tempfile
import argparse
import unittest

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('import_contracts', HERE/'import_contracts.py')
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)


class MigrationTests(unittest.TestCase):
    def test_function_attributes_do_not_become_function_names(self):
        examples=[('extern __attribute__((__noreturn__)) void exit(int n);','exit'),
                  ('int f(int n) __attribute__((unused));','f'),
                  ('extern __attribute__((annotate("left)right"))) int f(int n);','f')]
        for declaration,name in examples:
            entry=m.extract('/*@ assigns \\nothing; */ '+declaration)[0]
            self.assertEqual(entry['function'],name)
            self.assertEqual(entry['signature'],declaration[:-1])

    def test_only_active_models_suppress_imported_production_contracts(self):
        entries=[dict(repository='CycloneTCP',source='proof/frama-c/models/endian.h',
                      contracts=[dict(function='swapInt16')])]
        view=Path('/temporary/view')
        self.assertEqual(m.retained_model_names(entries,view,set()),set())
        model=m.ROOT/'proof/frama-c/models/endian.h'
        self.assertEqual(m.retained_model_names(entries,view,{model}),{'swapInt16'})
        copy=view/'CycloneTCP/proof/frama-c/models/endian.h'
        self.assertEqual(m.retained_model_names(entries,view,{copy}),{'swapInt16'})

    def test_executable_token_boundaries_and_literal_prefixes(self):
        self.assertNotEqual(m.c_tokens('return a++ + b;'), m.c_tokens('return a + ++b;'))
        self.assertNotEqual(m.c_tokens('int ab;'), m.c_tokens('int a b;'))
        self.assertNotEqual(m.c_tokens('L"x"'), m.c_tokens('L "x"'))
        self.assertNotEqual(m.c_tokens('1e+2'), m.c_tokens('1e + 2'))
        self.assertEqual(m.c_tokens('int /* comment */ x;'), m.c_tokens('int x;'))
        self.assertNotEqual(m.c_tokens('"/*@ contract */"'), m.c_tokens('""'))

    def test_sidecar_only_reconstruction_preserves_guards_and_body_annotations(self):
        original='''#define LIMIT 10
#if ENABLED
/*@ requires x < LIMIT; */
#endif
/*@ ensures \\result == x; */
int f(int x) { /*@ assert x < LIMIT; */ return x; }
//@ assigns \\nothing;
int g(void) { return 1; }
'''
        contracts=m.extract(original)
        sidecar=m.template(contracts)
        entry=dict(source='api.c',template='api.acsl.in',source_sha256=m.sha(m.encoded(original)),
                   template_sha256=m.sha(m.encoded(sidecar)),contracts=[{k:v for k,v in c.items() if k not in ('body','raw')} for c in contracts])
        clean,updated=m.externalized_source(entry,original,sidecar)
        self.assertFalse(m.extract(clean))
        self.assertIn('/*@ assert x < LIMIT; */',clean)
        self.assertRegex(clean,r'#if ENABLED\n+\#endif')
        self.assertEqual(original.count('\n'),clean.count('\n'))
        self.assertEqual(m.annotated_source(updated,clean,sidecar),original)
        self.assertEqual(m.c_tokens(clean),m.c_tokens(original))
        broken=dict(updated,anchors=[dict(a) for a in updated['anchors']])
        broken['anchors'][0]['start']+=1
        with self.assertRaises(ValueError):
            m.annotated_source(broken,clean,sidecar)
        with self.assertRaisesRegex(ValueError,'Stale source'):
            m.annotated_source(updated,clean+' ',sidecar)
        with self.assertRaisesRegex(ValueError,'Unpublished template'):
            m.annotated_source(updated,clean,sidecar+' ')

    def test_externalization_preserves_native_line_numbers_and_rejects_macro_sites(self):
        def convert(original):
            contracts=m.extract(original);sidecar=m.template(contracts)
            entry=dict(source='api.c',template='api.acsl.in',source_sha256=m.sha(m.encoded(original)),
                template_sha256=m.sha(m.encoded(sidecar)),contracts=[{k:v for k,v in c.items() if k not in ('body','raw')} for c in contracts])
            return m.externalized_source(entry,original,sidecar)[0]
        original='/*@ assigns \\nothing;\n ensures \\result > 0; */\nint f(void) {return __LINE__;}\n'
        clean=convert(original)
        def cpp(text):
            return subprocess.check_output(['gcc','-E','-P','-x','c','-'],input=m.encoded(text))
        self.assertEqual(cpp(original),cpp(clean))
        qualified='#define QUAL\nQUAL /*@ assigns \\nothing;\n ensures \\true; */\nint f(void) {return __LINE__;}\n'
        clean_qualified=convert(qualified)
        self.assertEqual(cpp(qualified),cpp(clean_qualified))
        self.assertTrue(all(line == line.rstrip(' \t') for line in clean_qualified.splitlines()))
        for original in ['#define X /*@ assigns \\nothing; */\nint f(void) {return 1;}\n',
                         '#define X 0\\\n/*@ assigns \\nothing; */\nint f(void) {return 1;}\n']:
            with self.assertRaisesRegex(ValueError,'preprocessor directive'):
                convert(original)

    def test_externalization_recovery_and_fresh_import(self):
        old_root=m.ROOT
        try:
            with tempfile.TemporaryDirectory(prefix='acsl-sidecar-only-') as name:
                p=Path(name);root=p/'CycloneTCP';root.mkdir();m.ROOT=root
                original='#include "api.h"\n/*@ ensures \\result == n; */\nint f(int n) {return n;}\n'
                (root/'api.c').write_text(original)
                (root/'api.h').write_text('/*@ requires declaration_name < 10; assigns \\nothing; */\nint f(int declaration_name);\n')
                destination=p/'contracts';m.export_catalog(argparse.Namespace(destination=destination))
                catalog=destination/'catalog.json'
                sidecar=(destination/'CycloneTCP/api.c.acsl.in').read_bytes()
                args=argparse.Namespace(catalog=catalog,out=p/'migration',resume=False)
                m.externalize_catalog(args)
                self.assertNotIn('/*@',(root/'api.c').read_text())
                self.assertEqual(sidecar,(destination/'CycloneTCP/api.c.acsl.in').read_bytes())
                # Simulate interruption after some sources but before catalog replacement.
                (root/'api.c').write_text(original)
                catalog.write_bytes((p/'migration/catalog-before.json').read_bytes())
                args.resume=True;m.externalize_catalog(args)
                m.check_catalog(argparse.Namespace(catalog=catalog))
                with self.assertRaisesRegex(ValueError,'sidecar-only'):
                    m.export_catalog(argparse.Namespace(destination=destination))
                m.run_imported(argparse.Namespace(out=p/'run',generated=False,catalog=catalog,
                    frontend_arg=[],source=[root/'api.c'],frama_c='frama-c',
                    analysis=['-wp','-wp-prover','qed','-wp-report-json','report.json']))
                imported=(p/'run/resolved/project.acsl').read_text()
                self.assertIn('requires n < 10',imported)
                self.assertIn('ensures \\result == \\old(n)',imported)
                self.assertNotIn('/*@',(p/'run/source-view/CycloneTCP/api.c').read_text())
                report=json.loads((p/'run/report.json').read_text())
                self.assertTrue(report)
                self.assertTrue(all(g['passed'] for g in report))
        finally:
            m.ROOT=old_root

    def test_externalization_refuses_concurrent_edits_on_resume(self):
        old_root=m.ROOT
        try:
            with tempfile.TemporaryDirectory() as name:
                p=Path(name);root=p/'CycloneTCP';root.mkdir();m.ROOT=root
                source=root/'x.c';source.write_text('/*@ assigns \\nothing; */ int f(void) {return 1;}')
                m.export_catalog(argparse.Namespace(destination=p/'contracts'))
                args=argparse.Namespace(catalog=p/'contracts/catalog.json',out=p/'migration',resume=False)
                m.externalize_catalog(args)
                source.write_text(source.read_text().replace('return 1','return 2'))
                args.resume=True
                with self.assertRaisesRegex(ValueError,'Concurrent source edit'):
                    m.externalize_catalog(args)
                self.assertIn('return 2',source.read_text())
        finally:
            m.ROOT=old_root

    def test_externalized_model_override_detected_in_reconstructed_source(self):
        old_root=m.ROOT
        try:
            with tempfile.TemporaryDirectory() as name:
                p=Path(name);root=p/'CycloneTCP';root.mkdir();m.ROOT=root
                source=root/'x.c';source.write_text('/*@ assigns \\nothing; */ int f(void) {return 1;}')
                m.export_catalog(argparse.Namespace(destination=p/'contracts'))
                catalog=p/'contracts/catalog.json'
                m.externalize_catalog(argparse.Namespace(catalog=catalog,out=p/'migration',resume=False))
                m.materialize_catalog(catalog,p/'view')
                self.assertEqual(m.model_overrides([source],{'f'}),set())
                self.assertEqual(m.model_overrides([p/'view/CycloneTCP/x.c'],{'f'}),{'f'})
        finally:
            m.ROOT=old_root

    def test_lossless_templates_and_literal_comments(self):
        text = 'char *s="/*@ requires \\false; */";\n/*@ requires x>0;\n assigns \\nothing; */\nint f(int x);\n'
        contracts = m.extract(text)
        self.assertEqual(len(contracts), 1)
        self.assertEqual(m.template_bodies(m.template(contracts), contracts), [contracts[0]['body']])

    def test_preserve_loop_and_ghost_annotations(self):
        text = '/*@ assigns \\nothing; */\nint f(int x) {\n/*@ loop invariant x>=0; */\nwhile(x>0) --x;\n/*@ assert x==0; */ return x; }\n'
        with tempfile.TemporaryDirectory() as name:
            p=Path(name); (p/'source.c').write_text(text)
            m.resolve_normalized(p/'source.c', p/'resolved')
            stripped=(p/'resolved/translation.c').read_text()
            self.assertIn('loop invariant', stripped)
            self.assertIn('assert x==0', stripped)
            self.assertNotIn('assigns \\nothing', stripped)

    def test_statement_call_contract_not_a_function_interface(self):
        text='void caller(void) { /*@ requires \\true; */ callee(); }'
        self.assertEqual(m.extract(text), [])

    def test_unresolved_conditions_rejected(self):
        with tempfile.TemporaryDirectory() as name:
            p=Path(name); (p/'source.c').write_text('/*@\n#if X\nassigns \\nothing;\n#endif\n*/ int f(void);')
            with self.assertRaisesRegex(ValueError, 'Unresolved'):
                m.resolve_normalized(p/'source.c', p/'resolved')

    def test_duplicate_names_rejected(self):
        with tempfile.TemporaryDirectory() as name:
            p=Path(name); (p/'source.c').write_text('/*@ assigns \\nothing; */ int f(void);\n/*@ assigns \\nothing; */ int f(void) {return 1;}')
            with self.assertRaisesRegex(ValueError, 'Multiple'):
                m.resolve_normalized(p/'source.c', p/'resolved')

    def test_output_guard(self):
        with self.assertRaises(ValueError):
            m.external_output(m.SPECS/'logs')

    def test_catalog_rejects_duplicate_bindings_and_wrong_span(self):
        old_root=m.ROOT
        try:
            with tempfile.TemporaryDirectory() as name:
                p=Path(name);root=p/'CycloneTCP';root.mkdir();m.ROOT=root
                (root/'x.c').write_text('/*@ assigns \\nothing; */ int f(void) {return 1;}')
                m.export_catalog(argparse.Namespace(destination=p/'contracts'))
                catalog=p/'contracts/catalog.json';original=json.loads(catalog.read_text())
                duplicate=json.loads(catalog.read_text());duplicate['entries']*=2
                duplicate['source_count']=2;duplicate['contract_site_count']=2
                catalog.write_text(json.dumps(duplicate))
                with self.assertRaisesRegex(ValueError,'Duplicate'):
                    m.check_catalog(argparse.Namespace(catalog=catalog))
                original['entries'][0]['contracts'][0]['end']+=5
                catalog.write_text(json.dumps(original))
                with self.assertRaisesRegex(ValueError,'Contract mismatch'):
                    m.check_catalog(argparse.Namespace(catalog=catalog))
        finally:
            m.ROOT=old_root

    def test_catalog_rejects_unconsumed_sidecar_and_added_source(self):
        old_root=m.ROOT
        try:
            with tempfile.TemporaryDirectory() as name:
                p=Path(name);root=p/'CycloneTCP';root.mkdir();m.ROOT=root
                (root/'x.c').write_text('/*@ assigns \\nothing; */ int f(void) {return 1;}')
                m.export_catalog(argparse.Namespace(destination=p/'contracts'))
                catalog=p/'contracts/catalog.json';data=json.loads(catalog.read_text());entry=data['entries'][0]
                sidecar=catalog.parent/entry['template'];old=sidecar.read_bytes()
                sidecar.write_bytes(old+b'function ignored: contract: ensures \\false;\n')
                entry['template_sha256']=m.sha(sidecar.read_bytes());catalog.write_text(json.dumps(data))
                with self.assertRaisesRegex(ValueError,'Unconsumed'):
                    m.check_catalog(argparse.Namespace(catalog=catalog))
                sidecar.write_bytes(old);entry['template_sha256']=m.sha(old);catalog.write_text(json.dumps(data))
                (root/'new.c').write_text('/*@ assigns \\nothing; */ int g(void) {return 2;}')
                with self.assertRaisesRegex(ValueError,'Uncatalogued'):
                    m.check_catalog(argparse.Namespace(catalog=catalog))
        finally:
            m.ROOT=old_root

    def test_profile_macro_and_parameter_merge_roundtrip(self):
        with tempfile.TemporaryDirectory(prefix='acsl-import-regression-') as name:
            p=Path(name)
            (p/'api.h').write_text('/*@ requires declaration_name < LIMIT; assigns \\nothing; */\nint f(int declaration_name);\n')
            (p/'api.c').write_text('#define LIMIT 10\n#include "api.h"\n/*@ ensures \\result == x; */\nint f(int x) { return x; }\n')
            command=['python3',str(HERE/'import_contracts.py'),'run','--generated',
                     '--source',str(p/'api.c'),'--out',str(p/'evidence'),
                     '--','-wp','-wp-prover','qed','-wp-report-json','report.json']
            run=subprocess.run(command,capture_output=True,text=True)
            self.assertEqual(run.returncode,0,run.stdout+run.stderr)
            imported=(p/'evidence/resolved/contracts.acsl').read_text()
            self.assertNotIn('LIMIT',imported)
            self.assertNotIn('declaration_name',imported)
            self.assertIn('requires x < 10',imported)
            report=json.loads((p/'evidence/report.json').read_text())
            self.assertTrue(report)
            self.assertTrue(all(g['passed'] for g in report))

    def test_catalog_sidecars_consumed_into_original_body(self):
        old_root=m.ROOT
        try:
            with tempfile.TemporaryDirectory(prefix='acsl-import-original-') as name:
                p=Path(name);root=p/'CycloneTCP';root.mkdir();m.ROOT=root
                (root/'api.h').write_text('/*@ requires old_name < 10; assigns \\nothing; */\nint f(int old_name);\n')
                (root/'api.c').write_text('#include "api.h"\n/*@ ensures \\result == n; */\nint f(int n) {return n;}\n')
                catalog=p/'contracts';m.export_catalog(argparse.Namespace(destination=catalog))
                m.run_imported(argparse.Namespace(out=p/'run',generated=False,
                    catalog=catalog/'catalog.json',frontend_arg=[],source=[root/'api.c'],
                    frama_c='frama-c',analysis=['-wp','-wp-prover','qed','-wp-report-json','report.json']))
                resolved=(p/'run/resolved/project.acsl').read_text()
                self.assertIn('requires n < 10',resolved)
                source=(p/'run/source-view/CycloneTCP/api.c').read_text()
                self.assertIn('int f(int n) {return n;}',source)
                self.assertNotIn('/*@',source)
                self.assertNotIn('/*@',(p/'run/source-view/CycloneTCP/api.h').read_text())
                self.assertEqual((root/'api.c').read_text().count('/*@'),1)
                self.assertTrue(all(g['passed'] for g in json.loads((p/'run/report.json').read_text())))
        finally:
            m.ROOT=old_root

    def test_conditional_contract_is_not_conjoined(self):
        with tempfile.TemporaryDirectory(prefix='acsl-import-conditional-') as name:
            p=Path(name)
            (p/'api.c').write_text('/*@\n#if 0\n ensures \\false;\n#else\n ensures \\result==42;\n#endif\n*/\nint f(void) {return 42;}\n')
            run=subprocess.run(['python3',str(HERE/'import_contracts.py'),'run','--generated',
                '--source',str(p/'api.c'),'--out',str(p/'evidence'),'--',
                '-wp','-wp-prover','qed','-wp-report-json','report.json'],capture_output=True,text=True)
            self.assertEqual(run.returncode,0,run.stdout+run.stderr)
            imported=(p/'evidence/resolved/contracts.acsl').read_text()
            self.assertNotIn('\\false',imported)
            self.assertTrue(all(g['passed'] for g in json.loads((p/'evidence/report.json').read_text())))


if __name__ == '__main__':
    unittest.main()
