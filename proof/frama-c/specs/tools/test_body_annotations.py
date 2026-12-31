"""Attachment regressions for canonical imported body/global annotations."""
import argparse
import json
from pathlib import Path
import subprocess
import tempfile
import unittest

import import_contracts as m
import body_annotations as b


FIXTURE = r'''/*@ logic integer identity(integer v) = v; */
/*@ requires 0 <= n <= 10; assigns \nothing; ensures \result == n; */
int f(int n) { int i=0;
 /*@ loop invariant 0 <= i <= n; loop assigns i; loop variant n-i; */
 for(i=0;i<n;++i) {
 /*@ assert identity(i) >= 0; */
 i+=0;
 }
 /*@ assert i==n; */
 return i; }
'''


class BodyAnnotationTests(unittest.TestCase):
    def test_comparison_rejects_duplicate_interfaces_on_either_side(self):
        one='/*@ requires x>0; */ int f(int x);\n'
        duplicate=one+'/*@ ensures \\result==x; */ int f(int x) {return x;}\n'
        changed=duplicate.replace('x>0','x>100')
        for before,after in [(duplicate,changed),(one,duplicate),(duplicate,one)]:
            with self.assertRaisesRegex(ValueError,'Duplicate normalized'):
                b.check_equivalent(m,before,after)

    def normalize(self, directory, source, name, sidecar):
        path=directory/(name+'.c');path.write_text(source)
        out=directory/(name+'.normalized.c')
        command=['frama-c',str(path),'-acsl-import-keep-unused-symbols',
                 '-acsl-import',str(sidecar),'-then','-print','-no-unicode','-ocode',str(out)]
        result=subprocess.run(command,capture_output=True,text=True)
        self.assertEqual(result.returncode,0,result.stdout+result.stderr)
        return out.read_text()

    def test_actual_import_and_wrong_attachment_control(self):
        with tempfile.TemporaryDirectory() as name:
            p=Path(name);noop=p/'noop.acsl';noop.write_text('// No annotations.\n')
            original=self.normalize(p,FIXTURE,'original',noop)
            labeled,sites=b.label_source(m,FIXTURE,'fixture.c')
            reference=self.normalize(p,labeled,'labeled',noop)
            b.check_equivalent(m,original,reference,labels=True)
            sidecar,metadata=b.resolve(m,reference,{'f'})
            self.assertEqual(metadata['global_blocks'],1)
            self.assertEqual(len(metadata['body_annotations']),3)
            self.assertIn('at loop 1:',sidecar)
            imported=p/'all.acsl';imported.write_text(sidecar)
            clean=b.strip_annotations(m,labeled)
            self.assertFalse(list(m.comments(clean)))
            actual=self.normalize(p,clean,'clean',imported)
            b.check_equivalent(m,reference,actual)
            # Move the first assertion to the later point. Both parse, but the
            # attachment comparison must reject this apparently valid import.
            imported.write_text(sidecar.replace('at '+sites[0]['label']+':','at '+sites[1]['label']+':'))
            wrong=self.normalize(p,clean,'wrong',imported)
            with self.assertRaisesRegex(ValueError,'attachment'):
                b.check_equivalent(m,reference,wrong)

    def test_unsafe_control_arm_insertion_rejected(self):
        source='int f(int x) { if (x) /*@ assert x>0; */ return 1; return 0; }\n'
        with tempfile.TemporaryDirectory() as name:
            p=Path(name);noop=p/'noop.acsl';noop.write_text('// empty\n')
            a=self.normalize(p,source,'original',noop)
            labeled,_=b.label_source(m,source,'fixture.c')
            z=self.normalize(p,labeled,'labeled',noop)
            with self.assertRaisesRegex(ValueError,'mismatch'):
                b.check_equivalent(m,a,z,labels=True)

    def test_reversible_layers_and_runtime_import(self):
        previous=m.ROOT
        try:
            with tempfile.TemporaryDirectory() as name:
                p=Path(name);root=p/'CycloneTCP';root.mkdir();m.ROOT=root
                source=root/'fixture.c';source.write_text(FIXTURE)
                m.export_catalog(argparse.Namespace(destination=p/'contracts'))
                catalog=p/'contracts/catalog.json'
                m.externalize_catalog(argparse.Namespace(catalog=catalog,out=p/'interfaces',resume=False))
                m.externalize_annotations(argparse.Namespace(catalog=catalog,out=p/'annotations',resume=False))
                self.assertFalse(list(m.comments(source.read_text())))
                data=json.loads(catalog.read_text());entry=data['entries'][0]
                sidecar=(catalog.parent/entry['template']).read_text()
                self.assertEqual(m.annotated_source(entry,source.read_text(),sidecar),FIXTURE)
                self.assertEqual(source.read_text().count('\n'),FIXTURE.count('\n'))
                # Recovery validates both source and changed template payloads.
                m.externalize_annotations(argparse.Namespace(catalog=catalog,out=p/'annotations',resume=True))
                m.run_imported(argparse.Namespace(out=p/'run',generated=False,catalog=catalog,
                    frontend_arg=[],source=[source],frama_c='frama-c',
                    analysis=['-wp','-wp-prover','qed','-wp-report-json','report.json']))
                self.assertTrue(json.loads((p/'run/resolved/attachment-check.json').read_text())['valid'])
                self.assertFalse(list(m.comments((p/'run/source-view/CycloneTCP/fixture.c').read_text())))
                self.assertIn('at loop 1:',(p/'run/resolved/project.acsl').read_text())
        finally:
            m.ROOT=previous

    def test_ghost_not_misreported_as_imported(self):
        text='int f(void) { /*@ ghost int x=0; */ /*@ assert x==0; */ return 0; }'
        clean=b.strip_annotations(m,text)
        self.assertIn('ghost int x=0',clean)
        self.assertNotIn('assert',clean)

    def test_inductive_logic_nested_loops_and_callback_target(self):
        source=r'''/*@ inductive nonnegative(integer x) {
          case zero: nonnegative(0);
          case next: \forall integer x; nonnegative(x) ==> nonnegative(x+1);
        } */
        /*@ predicate in_range(integer x, integer n) = 0 <= x <= n; */
        /*@ assigns \nothing; ensures \result == x; */
        int identity(int x) { return x; }
        /*@ requires 0 <= n <= 10; assigns \nothing; */
        int f(int (*p)(int), int n) { int i=0, j=0, v=0;
          /*@ loop invariant in_range(i,n); loop assigns i,j,v; loop variant n-i; */
          while (i<n) {
            j=0;
            /*@ loop invariant in_range(j,n); loop assigns j,v; loop variant n-j; */
            while (j<n) {
              /*@ calls identity; */
              v=p(j);
              j++;
            }
            i++;
          }
          return v;
        }'''
        with tempfile.TemporaryDirectory() as name:
            p=Path(name);noop=p/'noop.acsl';noop.write_text('// empty\n')
            original=self.normalize(p,source,'original',noop)
            labeled,_=b.label_source(m,source,'fixture.c')
            reference=self.normalize(p,labeled,'labeled',noop)
            b.check_equivalent(m,original,reference,labels=True)
            spec,meta=b.resolve(m,reference,{'f','identity'})
            self.assertEqual(meta['global_blocks'],2)
            self.assertIn('at loop 2:',spec)
            sidecar=p/'all.acsl';sidecar.write_text(spec)
            actual=self.normalize(p,b.strip_annotations(m,labeled),'imported',sidecar)
            b.check_equivalent(m,reference,actual)

    def test_body_only_source_and_changed_recovery_payload(self):
        previous=m.ROOT
        try:
            with tempfile.TemporaryDirectory() as name:
                p=Path(name);root=p/'CycloneTCP';root.mkdir();m.ROOT=root
                source=root/'fixture.c';source.write_text('int f(int x) { /*@ assert x==x; */ return x; }\n')
                # The prior interface catalog has no entry for this file.
                m.export_catalog(argparse.Namespace(destination=p/'contracts'))
                catalog=p/'contracts/catalog.json'
                args=argparse.Namespace(catalog=catalog,out=p/'migration',resume=False)
                m.externalize_annotations(args)
                entry=json.loads(catalog.read_text())['entries'][0]
                self.assertEqual(entry['annotation_layer']['sites'][0]['function'],'f')
                self.assertFalse(list(m.comments(source.read_text())))
                source.write_text(source.read_text().replace('return x','return 2'))
                args.resume=True
                with self.assertRaisesRegex(ValueError,'Concurrent source/template edit'):
                    m.externalize_annotations(args)
        finally:
            m.ROOT=previous


if __name__=='__main__':
    unittest.main()
