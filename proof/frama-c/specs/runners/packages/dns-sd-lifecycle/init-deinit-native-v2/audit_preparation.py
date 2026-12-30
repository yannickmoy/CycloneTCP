"""Read-only full schedule/header/source/preprocessing audit of split native setup."""
from pathlib import Path
import argparse,hashlib,importlib.util,json,re,sys

def h(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def main():
 p=argparse.ArgumentParser();p.add_argument('--root',type=Path,required=True);p.add_argument('--prepared',type=Path,required=True);p.add_argument('--prior',type=Path,required=True);p.add_argument('--capture',type=Path,required=True);p.add_argument('--native-assets',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();assert not a.out.exists()
 before=json.loads((a.capture/'inputs-before.json').read_text());assert before==json.loads((a.capture/'inputs-after.json').read_text());assert json.loads((a.capture/'freeze.json').read_text())['unchanged']
 for name,digest in before.items():assert h(name)==digest,name
 rows=json.loads((a.prepared/'schedule.json').read_text());results=json.loads((a.prepared/'results.json').read_text());assert len(rows)==len(results)==64
 reused={x['name']:x for x in json.loads((a.prepared/'reused.json').read_text())};assert len(reused)==9
 paths={};pp={};commands=[]
 for row,status in zip(rows,results):
  assert row['name']==status['name'] and status['returncode']==0 and not status['timeout']
  log=Path(reused[row['name']]['log']) if row['name'] in reused else a.prepared/(row['name']+'.log')
  assert h(log)==status['log_sha256'];cmd=json.loads(log.with_suffix('.argv.json').read_text());assert cmd['argv']==row['argv'] and cmd['cwd']==row['cwd']
  commands.append({'name':row['name'],'reused':row['name'] in reused,'log':str(log),'sha256':h(log),'argv_sha256':h(log.with_suffix('.argv.json'))})
  if row['role']=='preprocess':pp[row['key']]=log
  if row['role']=='strict-original':assert not log.read_bytes()
 headers=json.loads((a.prepared/'headers.json').read_text());assert len(headers)==16
 for key,deps in headers.items():
  for name,digest in deps.items():assert h(name)==digest and before[name]==digest;paths[name]=digest
 tools=a.root/'proof/frama-c/specs/tools';sys.path.insert(0,str(tools));spec=importlib.util.spec_from_file_location('checked',tools/'import_contracts.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);pairs=[]
 for mode in ['plain','san']:
  for i in range(4):
   x=pp['original-'+mode+'-'+str(i)];y=pp['candidate-'+mode+'-'+str(i)];assert m.c_tokens(x.read_text())==m.c_tokens(y.read_text()),(mode,i)
   pairs.append({'mode':mode,'unit_index':i,'original':str(x),'original_sha256':h(x),'candidate':str(y),'candidate_sha256':h(y),'tokens_equal':True})
 old=a.native_assets.parent/'init-deinit-native-v1/native.c';new=a.native_assets/'native.c';s=old.read_text();expect=s.replace('#include <unistd.h>\n','').replace('#define _GNU_SOURCE\n','#define _GNU_SOURCE\n#include <unistd.h>\n',1);assert new.read_text()==expect
 result={'commands':commands,'new_invocations':55,'reused_successful_invocations':9,'dependency_sets':16,'header_union':paths,'preprocessing_pairs':pairs,'fixture_include_order_only':{'original':str(old),'original_sha256':h(old),'candidate':str(new),'candidate_sha256':h(new)},'strict_warning_exceptions':[],'scope':'Split native preparation only. Actual consumed -M headers were present in contemporaneous full-runtime/SDK capture; no native execution or formal guarantee.','reviewed':False,'accepted':False,'certified':False};a.out.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps({'new':55,'reused':9,'headers':len(paths),'pp_pairs':8}))
if __name__=='__main__':main()
