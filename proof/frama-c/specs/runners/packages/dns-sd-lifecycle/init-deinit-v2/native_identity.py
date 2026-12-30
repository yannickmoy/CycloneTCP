"""Final annotated-view native readiness/identity only; no linked program or native-count transfer."""
from pathlib import Path
import argparse,hashlib,importlib.util,json,os,shlex,subprocess,sys

def h(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def save(p,x):
 with p.open('x')as f:json.dump(x,f,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
def main():
 p=argparse.ArgumentParser();p.add_argument('--root',type=Path,required=True);p.add_argument('--old-view',type=Path,required=True);p.add_argument('--new-view',type=Path,required=True);p.add_argument('--prepare',type=Path,required=True);p.add_argument('--runtime-before',type=Path,required=True);p.add_argument('--out',type=Path,required=True);p.add_argument('--plan-only',action='store_true');a=p.parse_args();rows=json.loads((a.prepare/'schedule.json').read_text());plan=[]
 for mode in ['plain','san']:
  for case,version,unit in [('target-candidate','candidate','dns_sd/dns_sd_responder.c'),('socket-original','original','core/socket.c'),('socket-candidate','candidate','core/socket.c')]:
   template=next(r for r in rows if r['name']=='M-before-'+version+'-'+mode+'-0');prefix=template['argv'][:template['argv'].index('-M')];cwd=template['cwd'];source=str(a.root/unit)if version=='original'else str(a.new_view/'candidate/CycloneTCP'/unit)
   if version=='candidate':prefix=[x.replace(str(a.old_view/'candidate'),str(a.new_view/'candidate'))for x in prefix];cwd=str(a.new_view/'candidate/CycloneTCP')
   for role,flags in [('M-before',['-M','-MT','fixture']),('strict',['-fsyntax-only']),('preprocess',['-E','-P']),('M-after',['-M','-MT','fixture'])]:plan.append({'name':case+'-'+mode+'-'+role,'case':case,'mode':mode,'role':role,'argv':prefix+flags+[source],'cwd':cwd})
 assert len(plan)==24
 if a.plan_only:print(json.dumps(plan,indent=2));return
 assert not a.out.exists();a.out.mkdir();save(a.out/'schedule.json',plan);before=json.loads(a.runtime_before.read_text());headers={};pp={};statuses=[]
 for row in plan:
  log=a.out/(row['name']+'.log');save(log.with_suffix('.argv.json'),row)
  with log.open('xb')as f:
   try:r=subprocess.run(row['argv'],cwd=row['cwd'],stdout=f,stderr=subprocess.STDOUT,timeout=90);status={'returncode':r.returncode,'timeout':False}
   except subprocess.TimeoutExpired:status={'returncode':None,'timeout':True}
  status.update(name=row['name'],log_sha256=h(log));save(log.with_suffix('.status.json'),status);statuses.append(status);assert status['returncode']==0 and not status['timeout'],row['name'];text=log.read_text()
  if row['role']=='strict':assert text=='','No additional warning exception'
  if row['role'].startswith('M-'):
   deps={str((Path(row['cwd'])/x).resolve()):h((Path(row['cwd'])/x).resolve())for x in shlex.split(text.replace('\\\n',' ').split(':',1)[1])}
   for path,digest in deps.items():assert before[path]==digest
   key=row['case']+'-'+row['mode']
   if key in headers:assert headers[key]==deps
   else:headers[key]=deps
  if row['role']=='preprocess':pp[row['case']+'-'+row['mode']]=log
 tools=a.root/'proof/frama-c/specs/tools';sys.path.insert(0,str(tools));spec=importlib.util.spec_from_file_location('checked',tools/'import_contracts.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);pairs=[]
 for mode in ['plain','san']:
  old=a.prepare/('preprocess-candidate-'+mode+'-0.log');new=pp['target-candidate-'+mode];assert m.c_tokens(old.read_text())==m.c_tokens(new.read_text());pairs.append({'scope':'initial native target versus final annotation-only view','old':str(old),'old_sha256':h(old),'new':str(new),'new_sha256':h(new)})
  old=pp['socket-original-'+mode];new=pp['socket-candidate-'+mode];assert m.c_tokens(old.read_text())==m.c_tokens(new.read_text());pairs.append({'scope':'newly included actual socket.c original versus final view','old':str(old),'old_sha256':h(old),'new':str(new),'new_sha256':h(new)})
 save(a.out/'headers.json',headers);save(a.out/'result.json',{'commands':plan,'statuses':statuses,'dependency_sets':6,'preprocessing_pairs':pairs,'scope':'24 new syntax/preprocessing/actual-M commands. No native program rerun; initial native outcomes remain bound to their own annotations/three-unit native closure, with token-equal final primary source. The additional actual socket.c unit is syntax/identity checked only.','reviewed':False,'accepted':False,'certified':False});print(json.dumps({'commands':24,'headers':6,'preprocessing_pairs':4}))
if __name__=='__main__':main()
