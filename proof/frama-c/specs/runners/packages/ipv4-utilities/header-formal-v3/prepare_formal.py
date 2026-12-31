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
prior=a.out.parent/'formal-readiness01'
assert json.loads((a.out.parent/'formal-readiness-full01/freeze.json').read_text())['unchanged']
assert json.loads((prior/'3-status.json').read_text())['returncode']!=0
assert json.loads((a.out.parent/'formal-readiness-full02/freeze.json').read_text())['unchanged']
assert json.loads((a.out.parent/'formal-readiness02/2-status.json').read_text())['returncode']!=0
for name in ['canonical-audit.json','interfaces.json']:assert (prior/name).is_file()
rows=[['gcc',*ff,'-M','-MT','fixture',str(HERE/'contexts.c')],['gcc',*ff,'-Wall','-Wextra','-Werror','-fsyntax-only',str(HERE/'contexts.c')],['python3','-B',str(HERE/'replay_formal.py'),'--comparison-tools',str(a.comparison_tools),'--canonical-audit',str(prior/'canonical-audit.json'),'--interface-metadata',str(prior/'interfaces.json'),'--consumption',str(a.consumption),'--why3',str(why3),'--out',str(a.out/'parse'),'--parse-only']]

def save(p,x):
 with p.open('x') as f:json.dump(x,f,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
save(a.out/'schedule.json',[{'argv':v,'cwd':str(root)} for v in rows])
captured=json.loads(a.runtime_before.read_text());dependencies={}
for i,v in enumerate(rows):
 t=time.monotonic()
 with (a.out/(str(i)+'.log')).open('xb') as f:r=subprocess.run(v,cwd=root,stdout=f,stderr=subprocess.STDOUT,timeout=120)
 save(a.out/(str(i)+'-status.json'),{'returncode':r.returncode,'elapsed':time.monotonic()-t});assert r.returncode==0,(i,v)
 if i==0:
  raw=(a.out/'0.log').read_text().replace('\\\n',' ');names=shlex.split(raw.split(':',1)[1])
  for name in names:
   x=Path(name);x=x if x.is_absolute() else root/x;digest=hashlib.sha256(x.read_bytes()).hexdigest()
   assert captured.get(str(x))==digest or captured.get(str(x.resolve()))==digest,('uncaptured native header',x)
   dependencies[str(x)]=digest
  save(a.out/'native-dependencies-before.json',dependencies)
for name,digest in dependencies.items():assert hashlib.sha256(Path(name).read_bytes()).hexdigest()==digest,name
save(a.out/'native-dependencies-after.json',dependencies)
save(a.out/'reused-publication.json',{str(prior/x):hashlib.sha256((prior/x).read_bytes()).hexdigest() for x in ['canonical-audit.json','interfaces.json']})
print(json.dumps({'commands':len(rows),'no_substantive_analysis':True,'reuse':'Source/candidate/helper publication unchanged; prior failure was fixture-only unused local variables.'}))
