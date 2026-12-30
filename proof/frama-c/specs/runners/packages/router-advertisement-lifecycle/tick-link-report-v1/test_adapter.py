import importlib.util,pathlib,tempfile,unittest,argparse,json
adapter=pathlib.Path(__file__).resolve().parent.parent/'original-body-adapter-v3/lane_importer.py'
s=importlib.util.spec_from_file_location('lane',adapter);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);u=m.upstream()
class AdapterTests(unittest.TestCase):
 def test_replacement_retains_tokens(self):
  a='/*@ assigns \\nothing; */\nint f(int x) { return x; }\n';b=m.replace_contract(u,a,'f','/*@ ensures \\result == x; */');self.assertEqual(u.c_tokens(a),u.c_tokens(b));self.assertIn('ensures',b)
 def test_removal_leaves_other_contract(self):
  a='/*@ assigns \\nothing; */\nint f(int x);\n/*@ assigns \\nothing; */\nint g(int x);\n';b=m.replace_contract(u,a,'f','',True);self.assertEqual([x['function'] for x in u.extract(b)],['g']);self.assertEqual(u.c_tokens(a),u.c_tokens(b))
 def test_unknown_selector_rejected(self):
  with self.assertRaises(AssertionError):m.replace_contract(u,'int g(int x);\n','f','/*@ assigns \\nothing; */')
 def test_ambiguous_selector_rejected(self):
  with self.assertRaises(AssertionError):m.replace_contract(u,'int f(int x);\nint f(int y);\n','f','/*@ assigns \\nothing; */')
 def test_source_output_rejected(self):
  with self.assertRaises(ValueError):m.output(pathlib.Path('/tmp/specs/forbidden-lane-output'))
 def test_existing_output_rejected(self):
  with tempfile.TemporaryDirectory() as t:
   with self.assertRaises(ValueError):m.output(pathlib.Path(t))
 def test_unknown_model_exception_rejected_before_process(self):
  with tempfile.TemporaryDirectory() as t:
   p=pathlib.Path(t);(p/'prepared').mkdir();(p/'prepared/preparation.json').write_text(json.dumps({'project_root':str(p/'project'),'original_root':str(p/'original')}))
   args=argparse.Namespace(out=p/'out',prepared=p/'prepared',original_definition=['memcpy:Common/fake.c'])
   with self.assertRaises(AssertionError):m.run(args)
   self.assertFalse((p/'out').exists())
if __name__=='__main__':unittest.main()
