"""Focused compatibility tests; no Frama-C, prover or network execution."""
import importlib.util
import inspect
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
import hashlib

HERE=Path(__file__).resolve().parent

class MigrationTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory();self.root=Path(self.temp.name);self.proof=self.root/'proof/frama-c'
        for name in ['codebase','core','tcp','config']:(self.proof/name).mkdir(parents=True,exist_ok=True)
        self.payload='''"""Original payload docstring."""
from pathlib import Path
import json,sys
from dataclasses import dataclass
HERE=Path(__file__).resolve().parent
ROOT=HERE.parent.parent.parent
@dataclass
class Sample:
    value:int=7
def answer():
    return Sample().value
if __name__=='__main__':
    if '--exit-nine' in sys.argv:sys.exit(9)
    print(json.dumps({'file':__file__,'name':__name__,'argv':sys.argv,'here':str(HERE),'value':answer(),'data':json.loads((HERE/'demo-selection.json').read_text())}))
'''
        (self.proof/'codebase/probe.py').write_text(self.payload)
        (self.proof/'codebase/demo-selection.json').write_text('["tftp/tftp_client.c:tftpClientInit:1"]\n')
        (self.proof/'codebase/demo-profiles.json').write_text('{"scope":"historical result"}\n')
        (self.proof/'core/helper.py').write_text('VALUE=13\n')
        (self.proof/'core/read_helper.py').write_text("from pathlib import Path\nbase=Path(__file__).with_name('helper.py')\ntext=base.read_text().replace('13','17')\nexec(text)\nprint(VALUE)\n")
        (self.proof/'codebase/self_digest.py').write_text("from pathlib import Path\nimport hashlib\nprint(hashlib.sha256(Path(__file__).read_bytes()).hexdigest())\n")
        (self.proof/'config/net_config.h').write_text('#define DEMO 1\n')
        (self.proof/'codebase/out-frozen').mkdir();(self.proof/'codebase/out-frozen/old.py').write_text('raise RuntimeError("immutable")\n')
        self.call('plan',out='plan');self.plan=self.root/'plan/plan.json';self.call('apply',out='apply',extra=['--plan',str(self.plan),'--tools',str(HERE)])
        self.runners=self.proof/'specs/runners'
    def tearDown(self):self.temp.cleanup()
    def call(self,action,out,extra=()):
        result=subprocess.run([sys.executable,str(HERE/'migrate.py'),action,'--proof-root',str(self.proof),'--out',str(self.root/out),*extra],text=True,capture_output=True)
        self.assertEqual(result.returncode,0,result.stderr+result.stdout);return result
    def load(self,name,path):
        spec=importlib.util.spec_from_file_location(name,path);module=importlib.util.module_from_spec(spec);sys.modules[name]=module;spec.loader.exec_module(module);return module
    def command(self,new=False,extra=()):
        cmd=[sys.executable,str(self.runners/'run.py'),'codebase/probe.py','--']if new else[sys.executable,str(self.proof/'codebase/probe.py')]
        return subprocess.run(cmd+list(extra),cwd=self.root,text=True,capture_output=True)
    def test_exact_payload_and_import_identity(self):
        self.assertEqual((self.runners/'payloads/codebase/probe.py').read_text(),self.payload)
        m=self.load('migration_probe',self.proof/'codebase/probe.py')
        self.assertEqual(m.__name__,'migration_probe');self.assertEqual(m.__file__,str(self.proof/'codebase/probe.py'));self.assertEqual(m.HERE,self.proof/'codebase');self.assertEqual(m.answer(),7);self.assertEqual(m.__doc__,'Original payload docstring.')
    def test_legacy_and_canonical_cli_same_arguments(self):
        old=self.command(extra=['abc']);new=self.command(True,['abc']);self.assertEqual(old.returncode,0,old.stderr);self.assertEqual(new.returncode,0,new.stderr);self.assertEqual(json.loads(old.stdout),json.loads(new.stdout))
    def test_source_inspection_resolution(self):
        m=self.load('migration_probe_source',self.proof/'codebase/probe.py');loader=self.load('migration_loader',self.runners/'loader.py')
        self.assertIn('return Sample().value',inspect.getsource(m.answer));self.assertIn('Compatibility entry point',inspect.getsource(m));self.assertEqual(loader.source_text(m),self.payload);self.assertEqual(loader.provenance(m)['payload_sha256'],hashlib.sha256(self.payload.encode()).hexdigest())
    def test_data_alias_and_exclusions(self):
        self.assertTrue((self.proof/'codebase/demo-selection.json').is_symlink());self.assertEqual(json.loads((self.proof/'codebase/demo-selection.json').read_text()),['tftp/tftp_client.c:tftpClientInit:1']);self.assertFalse((self.proof/'codebase/demo-profiles.json').is_symlink());self.assertEqual((self.proof/'codebase/out-frozen/old.py').read_text(),'raise RuntimeError("immutable")\n')
    def test_output_guard_and_input_allowance(self):
        for new in [False,True]:self.assertNotEqual(self.command(new,['--out',str(self.runners/'bad')]).returncode,0)
        self.assertEqual(self.command(True,['--selection-file',str(self.runners/'assets/codebase/demo-selection.json')]).returncode,0)
    def test_generator_reads_canonical_payload(self):
        q=subprocess.run([sys.executable,str(self.proof/'core/read_helper.py')],capture_output=True,text=True)
        self.assertEqual(q.returncode,0,q.stderr);self.assertEqual(q.stdout.strip(),'17')
        manifest=json.loads((self.runners/'manifest.json').read_text());self.assertEqual(len(manifest['assets']['core/read_helper.py']['source_read_edits']),1)
        self.assertTrue((self.runners/'originals/core/read_helper.py').exists())
    def test_self_hash_reads_canonical_payload(self):
        q=subprocess.run([sys.executable,str(self.proof/'codebase/self_digest.py')],capture_output=True,text=True)
        self.assertEqual(q.returncode,0,q.stderr);self.assertEqual(q.stdout.strip(),hashlib.sha256((self.runners/'payloads/codebase/self_digest.py').read_bytes()).hexdigest())
    def test_runtime_does_not_depend_on_manifest(self):
        (self.runners/'manifest.json').unlink()
        self.assertEqual(self.command().returncode,0)
        self.assertEqual(self.command(True).returncode,0)
        loader=self.load('migration_loader_manifest_free',self.runners/'loader.py')
        self.assertEqual(loader.source_text('codebase/probe.py'),self.payload)
    def test_exit_status(self):
        self.assertEqual(self.command(extra=['--exit-nine']).returncode,9);self.assertEqual(self.command(True,['--exit-nine']).returncode,9)
    def test_verify_and_rollback(self):
        self.call('verify','verify');self.call('rollback','rollback');self.assertEqual((self.proof/'codebase/probe.py').read_text(),self.payload);self.assertFalse((self.proof/'codebase/demo-selection.json').is_symlink());self.assertTrue((self.runners/'manifest.json').exists())
    def test_rollback_refuses_edits(self):
        (self.runners/'payloads/codebase/probe.py').write_text('changed\n')
        result=subprocess.run([sys.executable,str(HERE/'migrate.py'),'rollback','--proof-root',str(self.proof),'--out',str(self.root/'reject')],capture_output=True);self.assertNotEqual(result.returncode,0);self.assertIn('Compatibility entry point',(self.proof/'codebase/probe.py').read_text())

if __name__=='__main__':unittest.main()
