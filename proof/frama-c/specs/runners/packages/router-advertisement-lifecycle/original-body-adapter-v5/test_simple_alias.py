import importlib.util,pathlib,unittest
p=pathlib.Path(__file__).parent/'upstream/original_spelling.py';s=importlib.util.spec_from_file_location('projection',p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
N='union __anonunion_1 { struct _V4 v4; unsigned char data[4]; }; struct _P { union __anonunion_1 __anonCompField5; };'
S='#define V4 struct _V4\nstruct _P { union { V4 v4; unsigned char data[4]; }; };'
C='requires \\initialized(&p->__anonCompField5.v4);'
class Cases(unittest.TestCase):
 def reject(self,text,body=C):
  with self.assertRaises(m.ProjectionError):m.project_with_audit(body,N,{'x.h':text})
 def test_valid(self):
  text,a=m.project_with_audit(C,N,{'x.h':S});self.assertEqual(text,'requires \\initialized(&p->v4);');self.assertEqual(a['generated_fields']['__anonCompField5']['simple_type_macro_witnesses'][0]['expansion'],['struct','_V4'])
 def test_missing(self):self.reject(S.split('\n',1)[1])
 def test_conflict(self):self.reject(S+'\n#define V4 struct _Different\n')
 def test_undef(self):self.reject(S+'\n#undef V4\n')
 def test_function(self):self.reject(S.replace('#define V4 struct','#define V4(x) struct'))
 def test_extra(self):self.reject(S.replace('V4 struct _V4','V4 struct _V4 *'))
 def test_occurrence(self):self.reject(S,'requires __anonCompField5 == 0;')
 def test_collision(self):self.reject(S+'\nint __anonCompField5;')
if __name__=='__main__':unittest.main()
