import unittest,tempfile,json
from pathlib import Path
from raw_reader import read_stage,csv_rows,H,NIC_CONTINUATIONS,NIC_HEAD,NIC_KINDS
from read_reports import target_exit, control, exact_command
class ReaderTests(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory();self.d=Path(self.tmp.name)/'phase'/'entry';self.d.mkdir(parents=True);self.goal={'goal':'typed_f_ensures_x','behavior':'b','property':'f_ensures_x','function':'f','passed':True,'verdict':'valid'}
  self.put('analysis.status.json',{'returncode':0});self.put('analysis.argv.json',{'argv':['frama-c','-wp','-wp-fct','f'],'cwd':str(self.d)});self.put('report.json',[self.goal]);(self.d/'analysis.log').write_text('[wp] 1 goal scheduled\n');self.put('reuse-run.json',{'mode':'verified-original-body-materialization-reuse','catalog_normalization_rerun':False,'saved_state_loaded':False,'reviewed':False,'accepted':False,'certified':False,'analysis':{'returncode':0},'dependencies_equal':True});self.put('reuse-inputs-before.json',{});self.put('reuse-inputs-after.json',{})
 def tearDown(self):self.tmp.cleanup()
 def put(self,n,x):(self.d/n).write_text(json.dumps(x))
 def read(self):return read_stage(self.d,{'wrapper_exit':0})
 def test_valid(self):self.assertEqual(self.read()['wp']['classification'],'completed_nonempty')
 def test_nonboolean_rejected(self):self.put('report.json',[self.goal|{'passed':1}]);self.assertRaises(AssertionError,self.read)
 def test_verdict_mismatch(self):self.put('report.json',[self.goal|{'verdict':'timeout'}]);self.assertRaises(AssertionError,self.read)
 def test_duplicate_rejected(self):self.put('report.json',[self.goal,self.goal]);self.assertRaises(AssertionError,self.read)
 def test_wrong_selection(self):self.put('report.json',[self.goal|{'function':'other'}]);self.assertRaises(AssertionError,self.read)
 def test_missing_not_success(self):(self.d/'report.json').unlink();self.assertEqual(self.read()['wp']['classification'],'missing_export')
 def test_zero_not_success(self):self.put('report.json',[]);(self.d/'analysis.log').write_text('[wp] 0 goals scheduled\n');self.assertEqual(self.read()['wp']['classification'],'empty_not_certificate')
 def test_changed_inputs_rejected(self):self.put('reuse-inputs-after.json',{'changed':'hash'});self.assertRaises(AssertionError,self.read)
 def test_missing_receipt_rejected(self):(self.d/'reuse-run.json').unlink();self.assertRaises(AssertionError,self.read)
 def test_failed_wrapper_changed_inputs_diagnostic(self):
  (self.d/'reuse-run.json').unlink();self.put('reuse-inputs-after.json',{'changed':'hash'});row=read_stage(self.d,{'wrapper_exit':1});self.assertFalse(row['inner_capture']['unchanged']);self.assertEqual(row['wp']['classification'],'diagnostic_partial')
 def test_csv_lossless(self):
  p=self.d/'x.csv';p.write_text('\t'.join(H)+'\nD\tf.c\t1\tf\tcomplete behaviors\tValid\tb\n c\nD\tf.c\t2\tf\tensures\tUnknown\tx\nD\tf.c\t2\tf\tensures\tUnknown\tx\n');rows,cont=csv_rows(p);self.assertEqual(len(rows),3);self.assertEqual(cont,[{'line':3,'literal':' c'}])
 def test_csv_bad_short_rejected(self):
  p=self.d/'x.csv';p.write_text('\t'.join(H)+'\nshort\tbad\n');self.assertRaises(AssertionError,csv_rows,p)
 def test_exact_nic_continuations(self):
  p=self.d/'x.csv'
  for function,kind in NIC_KINDS:
   for continuation in NIC_CONTINUATIONS:
    raw='\t'.join(H)+'\n'+'\t'.join(['D','project.acsl','7',function,kind,'Unknown',NIC_HEAD])+'\n'+continuation+'\n';p.write_text(raw);rows,cont=csv_rows(p);self.assertEqual(rows[0][6],NIC_HEAD+'\n'+continuation);self.assertEqual(cont,[{'line':3,'literal':continuation}])
 def test_nic_changed_formula_rejected(self):
  p=self.d/'x.csv';p.write_text('\t'.join(H)+'\nD\tproject.acsl\t7\tnicGetLogicalInterface\tprecondition\tValid\t'+NIC_HEAD+'\n'+NIC_CONTINUATIONS[0]+' changed\n');self.assertRaises(AssertionError,csv_rows,p)
 def test_nic_unrelated_function_rejected(self):
  p=self.d/'x.csv';p.write_text('\t'.join(H)+'\nD\tproject.acsl\t7\tother\tprecondition\tValid\t'+NIC_HEAD+'\n'+NIC_CONTINUATIONS[0]+'\n');self.assertRaises(AssertionError,csv_rows,p)
 def test_nic_wrong_kind_rejected(self):
  p=self.d/'x.csv';p.write_text('\t'.join(H)+'\nD\tproject.acsl\t7\tnicGetLogicalInterface\tensures\tValid\t'+NIC_HEAD+'\n'+NIC_CONTINUATIONS[0]+'\n');self.assertRaises(AssertionError,csv_rows,p)
 def test_wrapped_exit(self):self.assertTrue(target_exit('[eva:final-states]\n  Values at end of function f:\n x = 0\n','f')[0])
 def test_bottom_exit(self):self.assertFalse(target_exit('[eva:final-states] Values at end of function f:\n BOTTOM\n','f')[0])
 def test_missing_keeps_announced_diagnostic(self):
  (self.d/'report.json').unlink();(self.d/'analysis.log').write_text('[wp] 307 goals scheduled\n');row=self.read();self.assertEqual(row['announced_goal_counts'],[307]);self.assertIsNone(row['wp']['total']);self.assertEqual(row['wp']['classification'],'missing_export')
 def test_empty_exit_is_not_reachability(self):self.assertFalse(target_exit('[eva:final-states] Values at end of function f:\n','f')[0])
 def test_nonzero_exit_is_not_complete(self):self.put('analysis.status.json',{'returncode':4});r=json.loads((self.d/'reuse-run.json').read_text());r['analysis']={'returncode':4};self.put('reuse-run.json',r);self.assertEqual(self.read()['wp']['classification'],'diagnostic_partial')
class ControlTests(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory();self.e=Path(self.tmp.name);self.d=self.e/'controls1'/'false-eva-falseSkip';self.d.mkdir(parents=True)
  self.row={'function':'falseSkip','property kind':'postcondition','property':'false_control: \u22a5','status':'Invalid or unreachable','file':'project.acsl','line':'44'}
  self.stage={'name':self.d.name,'wrapper_exit':0,'analysis_log_sha256':'test','analysis_status':{'returncode':0},'reports':{'eva-properties.csv':{'selected_rows':[self.row]}}}
  self.good='[eva:alarm] '+str(self.e/'setup3/parse/resolved/project.acsl')+':44: Warning: \n function falseSkip: postcondition false_control got status invalid.\n[eva:final-states] Values at end of function falseSkip:\n result=0\n'
  (self.d/'analysis.log').write_text(self.good)
 def tearDown(self):self.tmp.cleanup()
 def read(self):return control(self.e,'controls1',self.stage)
 def test_reached_named_false(self):self.assertTrue(self.read()['effective'])
 def test_failed_input_guard_false_ineffective(self):self.stage['wrapper_exit']=1;self.assertFalse(self.read()['effective'])
 def test_failed_stage_false_ineffective(self):self.stage['analysis_status']={'returncode':1};self.assertFalse(self.read()['effective'])
 def test_earlier_alarm_false_ineffective(self):
  (self.d/'analysis.log').write_text('[eva:alarm] other.c:1: assertion pointer got status unknown.\n'+self.good);self.assertFalse(self.read()['effective'])
 def test_bottom_false_ineffective(self):
  (self.d/'analysis.log').write_text(self.good.replace('result=0','BOTTOM'));self.assertFalse(self.read()['effective'])
 def test_wrong_source_false_ineffective(self):self.row['file']='other.c';self.assertFalse(self.read()['effective'])
 def test_unknown_false_ineffective(self):self.row['status']='Unknown';self.assertFalse(self.read()['effective'])
 def test_missing_csv_false_ineffective(self):self.stage['reports']={};self.assertFalse(self.read()['effective'])
 def test_unrelated_open_wp_not_false(self):
  self.stage['name']='false-wp-falseSkip';self.stage['wp']={'classification':'completed_nonempty','keys':[['x','','other','falseSkip']],'open':[{'goal':'x','property':'other'}]};d=self.e/'controls1'/self.stage['name'];d.mkdir();(d/'analysis.log').write_text('');self.assertFalse(self.read()['effective'])
if __name__=='__main__':unittest.main()
