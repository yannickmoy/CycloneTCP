"""Accounting guard regressions; synthetic files are reader tests, never proof evidence."""
import unittest,tempfile,json
from pathlib import Path
from read_reports import read_stage,csv_rows,H
class ReaderGuards(unittest.TestCase):
 def fixture(self,root,goals,scheduled=None):
  p=root/'independent-slaacDumpConfig';p.mkdir();(p/'report.json').write_text(json.dumps(goals));(p/'analysis.log').write_text('[wp] %d goals scheduled\n'%(len(goals) if scheduled is None else scheduled));(p/'analysis.status.json').write_text('{"returncode":0}');(p/'reuse-run.json').write_text(json.dumps({'mode':'verified-original-body-materialization-reuse','catalog_normalization_rerun':False,'saved_state_loaded':False,'reviewed':False,'accepted':False,'certified':False,'analysis':{'returncode':0},'dependencies_equal':True}));(p/'analysis.argv.json').write_text(json.dumps({'argv':['frama-c','-wp','-wp-fct','slaacDumpConfig'],'cwd':str(root)}))
  for stem in ['reuse-inputs']:
   for when in ['before','after']:(p/(stem+'-'+when+'.json')).write_text('{}')
  return p
 def goal(self):return dict(goal='typed_slaacDumpConfig_ensures',behavior='present',property='ensures',function='slaacDumpConfig',verdict='valid',passed=True)
 def rejected(self,goals,scheduled=None):
  with tempfile.TemporaryDirectory() as t:
   p=self.fixture(Path(t),goals,scheduled)
   with self.assertRaises(AssertionError):read_stage(p,{'wrapper_exit':0,'argv':['-wp']})
 def test_boolean_and_verdict(self):
  g=self.goal();g['passed']=1;self.rejected([g]);g=self.goal();g['verdict']='unknown';self.rejected([g])
 def test_duplicate_goal_behavior(self):self.rejected([self.goal(),self.goal()])
 def test_schedule_mismatch(self):self.rejected([self.goal()],scheduled=2)
 def test_wrong_function(self):
  g=self.goal();g['function']='otherFunction';self.rejected([g])
 def test_empty_never_certificate(self):
  with tempfile.TemporaryDirectory() as t:
   p=self.fixture(Path(t),[]);self.assertEqual(read_stage(p,{'wrapper_exit':0,'argv':['-wp']})['wp']['classification'],'empty_not_certificate')
 def test_failed_stage_never_certificate(self):
  with tempfile.TemporaryDirectory() as t:
   p=self.fixture(Path(t),[self.goal()]);self.assertEqual(read_stage(p,{'wrapper_exit':1,'argv':['-wp']})['wp']['classification'],'diagnostic_partial')
 def test_reuse_dependency_failure_rejected(self):
  with tempfile.TemporaryDirectory() as t:
   p=self.fixture(Path(t),[self.goal()]);r=json.loads((p/'reuse-run.json').read_text());r['dependencies_equal']=False;(p/'reuse-run.json').write_text(json.dumps(r))
   with self.assertRaises(AssertionError):read_stage(p,{'wrapper_exit':0,'argv':['-wp']})
 def test_lossless_literal_csv(self):
  with tempfile.TemporaryDirectory() as t:
   p=Path(t)/'x.csv';p.write_text('\t'.join(H)+'\n'+'\t'.join(['d','f','1','slaacDumpConfig','complete behaviors','Valid','absent,'])+'\n present\n');rows,cont=csv_rows(p);self.assertEqual(rows[0][6],'absent,\n present');self.assertEqual(cont,[{'line':3,'literal':' present'}]);p.write_text('\t'.join(H)+'\nshort\trow\n')
   with self.assertRaises(AssertionError):csv_rows(p)
if __name__=='__main__':unittest.main()
