"""Canonical consumption, finite fixture GCC readiness and zero-goal Frama parse."""
from pathlib import Path
import argparse,json,os,shlex,subprocess,hashlib,time
HERE=Path(__file__).resolve().parent
p=argparse.ArgumentParser();p.add_argument('--comparison-tools',type=Path,required=True);p.add_argument('--root',type=Path,required=True);p.add_argument('--consumption',type=Path,required=True);p.add_argument('--baseline',type=Path,required=True);p.add_argument('--candidate',type=Path,required=True);p.add_argument('--runtime-before',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();assert not a.out.exists();a.out.mkdir(parents=True)
c=json.loads(a.consumption.read_text());root=Path(c['cwd']);view=Path(c['view']);why3=a.baseline/'why3.conf';old=shlex.split((Path(c['view'])/'profile/native-command.txt').read_text());ff=[]
for t in old[1:old.index('-fsyntax-only')]:
 if t.startswith('-I'):
  x=Path(t[2:]);x=x if x.is_absolute() else a.root/x
  try:t='-I'+str(root.parent/x.relative_to(a.root.parent))
  except ValueError:pass
 ff.append(t)
control_command=['python3','-B',str(HERE/'prepare_controls.py'),'--consumption',str(a.consumption),'--out',str(a.out/'controls')]
with (a.out/'controls-generation.log').open('xb')as stream:
 result=subprocess.run(control_command,cwd=root,stdout=stream,stderr=subprocess.STDOUT,timeout=90)
(a.out/'controls-generation-argv.json').write_text(json.dumps({'argv':control_command,'cwd':str(root),'returncode':result.returncode},indent=2)+'\n');assert result.returncode==0
controls=json.loads((a.out/'controls/controls.json').read_text());generated={p:hashlib.sha256(Path(p).read_bytes()).hexdigest()for p in controls['input_hashes']};assert generated==controls['input_hashes'];generated[str(a.out/'controls/controls.json')]=hashlib.sha256((a.out/'controls/controls.json').read_bytes()).hexdigest();(a.out/'controls-inputs-before.json').write_text(json.dumps(generated,indent=2)+'\n')
rows=[['python3','-B',str(HERE/'canonical_audit.py'),'--comparison-tools',str(a.comparison_tools),'--root',str(a.root),'--catalog',str(a.root/'proof/frama-c/specs/contracts/catalog.json'),'--consumption',str(a.consumption),'--candidate',str(a.candidate),'--out',str(a.out/'canonical-audit.json')],['python3','-B',str(HERE/'publish_interfaces.py'),'--root',str(a.root),'--canonical-audit',str(a.out/'canonical-audit.json'),'--consumption',str(a.consumption),'--candidate',str(a.candidate),'--out',str(a.out/'interfaces.json')],['gcc',*ff,'-M','-MT','fixture',str(HERE/'contexts.c')],['gcc',*ff,'-Wall','-Wextra','-Werror','-fsyntax-only',str(HERE/'contexts.c')],['python3','-B',str(HERE/'replay_formal.py'),'--comparison-tools',str(a.comparison_tools),'--canonical-audit',str(a.out/'canonical-audit.json'),'--interface-metadata',str(a.out/'interfaces.json'),'--consumption',str(a.consumption),'--controls',str(a.out/'controls/controls.json'),'--why3',str(why3),'--out',str(a.out/'parse'),'--parse-only']]
def save(p,x):
 with p.open('x') as f:json.dump(x,f,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
save(a.out/'schedule.json',[{'argv':v,'cwd':str(root)} for v in rows])
captured=json.loads(a.runtime_before.read_text());dependencies={}
try:
 for i,v in enumerate(rows):
  t=time.monotonic()
  with (a.out/(str(i)+'.log')).open('xb') as f:r=subprocess.run(v,cwd=root,stdout=f,stderr=subprocess.STDOUT,timeout=120)
  save(a.out/(str(i)+'-status.json'),{'returncode':r.returncode,'elapsed':time.monotonic()-t});assert r.returncode==0,(i,v)
  if i==2:
   raw=(a.out/'2.log').read_text().replace('\\\n',' ');names=shlex.split(raw.split(':',1)[1])
   for name in names:
    x=Path(name);x=x if x.is_absolute() else root/x;digest=hashlib.sha256(x.read_bytes()).hexdigest()
    assert captured.get(str(x))==digest or captured.get(str(x.resolve()))==digest,('uncaptured native header',x)
    dependencies[str(x)]=digest
   save(a.out/'native-dependencies-before.json',dependencies)
 for name,digest in dependencies.items():assert hashlib.sha256(Path(name).read_bytes()).hexdigest()==digest,name
 save(a.out/'native-dependencies-after.json',dependencies)
finally:
 after={p:hashlib.sha256(Path(p).read_bytes()).hexdigest()for p in generated};save(a.out/'controls-inputs-after.json',after);save(a.out/'controls-freeze.json',{'unchanged':generated==after});assert generated==after
print(json.dumps({'commands':len(rows),'source_control_generation':control_command,'zero_goal_parses':6,'no_substantive_analysis':True}))
