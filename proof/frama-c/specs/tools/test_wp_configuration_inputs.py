"""Focused default/explicit/extra/list input binding tests; no proof schedules."""
import importlib.util
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

HERE=Path(__file__).parent
sp=importlib.util.spec_from_file_location('runtime_inputs',HERE/'runtime_inputs.py');m=importlib.util.module_from_spec(sp);sys.modules[sp.name]=m;sp.loader.exec_module(m)
sp=importlib.util.spec_from_file_location('candidate_importer',HERE/'import_contracts.py');imp=importlib.util.module_from_spec(sp);sp.loader.exec_module(imp)
sp=importlib.util.spec_from_file_location('candidate_output_paths',HERE/'output_paths.py');outputs=importlib.util.module_from_spec(sp);sp.loader.exec_module(outputs)

class Cases(unittest.TestCase):
 def setUp(self):
  self.t=tempfile.TemporaryDirectory();self.addCleanup(self.t.cleanup);self.p=Path(self.t.name)
  self.home=self.p/'home';self.home.mkdir();self.env={'HOME':str(self.home)}
 def file(self,name,body='[main]\nmagic = 14\n'):
  p=self.p/name;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(body);return p
 def test_home_default(self):
  p=self.file('home/.why3.conf');r=m.wp_file_inputs([],self.p,self.env)
  self.assertEqual(r['configurations'],[p]);self.assertEqual(r['metadata']['default_configuration']['origin'],'HOME')
 def test_environment_precedes_home(self):
  self.file('home/.why3.conf');p=self.file('other.conf')
  r=m.wp_file_inputs([],self.p,self.env|{'WHY3CONFIG':str(p)})
  self.assertEqual(r['configurations'],[p])
 def test_explicit_precedes_missing_environment(self):
  p=self.file('explicit.conf');r=m.wp_file_inputs(['-wp-why3-config',str(p)],self.p,self.env|{'WHY3CONFIG':'/absent'})
  self.assertEqual(r['configurations'],[p]);self.assertIsNone(r['metadata']['default_configuration'])
 def test_absent_ordinary_default_permitted_and_recorded(self):
  r=m.wp_file_inputs([],self.p,self.env)
  self.assertEqual(r['configurations'],[]);self.assertFalse(r['metadata']['default_configuration']['exists'])
 def test_extra_configuration_alongside_default(self):
  home=self.file('home/.why3.conf');a=self.file('a.conf');b=self.file('b.conf')
  r=m.wp_file_inputs(['-wp-why3-extra-config=a.conf,b.conf'],self.p,self.env)
  self.assertEqual(r['configurations'],[home,a,b])
 def test_explicit_and_extra_split_and_equals(self):
  a=self.file('a.conf');b=self.file('b.conf');c=self.file('c.conf')
  r=m.wp_file_inputs(['-wp-why3-config=a.conf','-wp-why3-extra-config','b.conf,c.conf'],self.p,self.env)
  self.assertEqual(r['configurations'],[a,b,c])
 def test_relative_driver_list_becomes_absolute_ordered(self):
  a=self.file('a.driver','');b=self.file('b.driver','')
  args=m.normalize_wp_file_options(['-wp-driver','a.driver,b.driver','-wp-prover=qed'],self.p)
  self.assertEqual(args,['-wp-driver='+str(a)+','+str(b),'-wp-prover=qed'])
  r=m.wp_file_inputs(args,self.p,self.env);self.assertEqual(r['drivers'],[a,b])
 def test_repeated_explicit_candidates_are_all_captured(self):
  a=self.file('a.conf');b=self.file('b.conf')
  r=m.wp_file_inputs(['-wp-why3-config=a.conf','-wp-why3-config=b.conf'],self.p,self.env)
  self.assertEqual(r['configurations'],[a,b])
 def test_declared_missing_files_rejected(self):
  for flag in ['-wp-why3-config','-wp-why3-extra-config','-wp-driver']:
   with self.subTest(flag=flag),self.assertRaises(m.DiscoveryError):m.wp_file_inputs([flag+'=missing'],self.p,self.env)
 def test_empty_missing_and_edit_selectors_rejected(self):
  for args in [['-wp-why3-config'],['-wp-driver='],['-wp-driver=+x'],['-wp-driver=-x'],['-wp-why3-extra-config=,x']]:
   with self.subTest(args=args),self.assertRaises(m.DiscoveryError):m.normalize_wp_file_options(args,self.p)
 def test_env_missing_relative_and_empty_rejected(self):
  for value in [str(self.p/'missing'),'relative.conf','']:
   with self.subTest(value=value),self.assertRaises(m.DiscoveryError):m.wp_file_inputs([],self.p,self.env|{'WHY3CONFIG':value})
 def test_config_appearance_changes_membership(self):
  a=m.wp_file_inputs([],self.p,self.env);p=self.file('home/.why3.conf');b=m.wp_file_inputs([],self.p,self.env)
  self.assertNotEqual(a['configurations'],b['configurations']);self.assertEqual(b['configurations'],[p])
 def test_implicit_default_records_prover_and_driver_dependencies(self):
  binary=self.file('bin/prover','#!/bin/sh\n');binary.chmod(0o755)
  driver=self.file('one.drv','import "extra.gen"\n');extra=self.file('extra.gen','')
  config=self.file('home/.why3.conf',f'[prover]\ncommand = "{binary} %f"\ndriver = "{driver}"\n')
  selected=m.wp_file_inputs([],self.p,self.env)['configurations']
  tools,_=m.configured_tool_inputs(selected,self.env);files,_=m.why3_driver_inputs(selected,[])
  self.assertEqual(tools,{binary});self.assertEqual(files,{config,driver,extra})
 def test_input_snapshot_forwards_defaults_extra_and_driver_list(self):
  default=self.file('home/.why3.conf');extra=self.file('extra.conf');a=self.file('a.driver','');b=self.file('b.driver','');source=self.file('CycloneTCP/x.c','int x;')
  calls=[]
  class Fake:
   def __init__(self,kw):self.files=tuple(kw['configurations']+kw['driver_files']);self.metadata={}
   def hashes(self):return {str(p):'sample' for p in self.files}
  def fake(executable,**kw):calls.append(kw);return Fake(kw)
  with patch.object(imp,'ROOT',source.parent),patch.dict(m.os.environ,self.env,clear=True),patch.object(m,'discover',side_effect=fake),patch.object(imp.shutil,'which',return_value=None):
   metadata={};snap=imp.input_snapshot(['-wp-why3-extra-config='+str(extra),'-wp-driver='+str(a)+','+str(b)],[source],'frama-c',runtime_metadata=metadata)
  self.assertEqual(calls[0]['configurations'],[default,extra]);self.assertEqual(calls[0]['driver_files'],[a,b])
  self.assertTrue(all(str(p) in snap for p in [default,extra,a,b]));self.assertIn('wp_file_inputs',metadata)
 def test_runtime_metadata_paths_reserved(self):
  specs=self.p/'specs';out=self.p/'out'
  for name in ['runtime-before.json','runtime-after.json']:
   with self.subTest(name=name),self.assertRaises(ValueError):outputs.rewrite(['-report-csv',name],out,specs)

if __name__=='__main__':unittest.main()
