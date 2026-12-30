from pathlib import Path
import argparse,hashlib,json,os,subprocess,time,shlex
HERE=Path(__file__).resolve().parent
p=argparse.ArgumentParser();p.add_argument('--old',type=Path,required=True);p.add_argument('--closed',type=Path,required=True);p.add_argument('--out',type=Path,required=True);p.add_argument('--baseline',type=Path,required=True);p.add_argument('--consumption',type=Path,required=True);a=p.parse_args();assert not a.out.exists();a.out.mkdir()
def h(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def save(p,x):
 with p.open('x')as f:json.dump(x,f,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
before=json.loads((a.closed/'inputs-before.json').read_text());assert before==json.loads((a.closed/'inputs-after.json').read_text());assert json.loads((a.closed/'freeze.json').read_text())['unchanged'];assert json.loads((a.closed/'status.json').read_text())['exit']==1
for n,d in before.items():assert h(n)==d,n
assert [json.loads((a.old/(str(i)+'-status.json')).read_text())['returncode']for i in range(5)]==[0,0,0,0,1]
reuse={}
for name in ['canonical-audit.json','interfaces.json']:
 src=a.old/name;dst=a.out/name;dst.write_bytes(src.read_bytes());reuse[name]={'source':str(src),'sha256':h(src),'executed_in_this_phase':False}
save(a.out/'reused-successes.json',reuse)
c=json.loads(a.consumption.read_text());rows=json.loads((a.old/'schedule.json').read_text());commands=[]
for row in rows[2:4]:
 v=row['argv'][:];assert v[-1].endswith('/parse-ns-records-formal-v2/contexts.c');v[-1]=str(HERE/'contexts.c');commands.append({'argv':v,'cwd':row['cwd']})
commands.append({'argv':['python3','-B',str(HERE/'replay_formal.py'),'--canonical-audit',str(a.out/'canonical-audit.json'),'--interface-metadata',str(a.out/'interfaces.json'),'--consumption',str(a.consumption),'--why3',str(a.baseline/'why3.conf'),'--out',str(a.out/'parse'),'--parse-only'],'cwd':c['cwd']})
save(a.out/'schedule.json',commands)
for i,row in enumerate(commands):
 t=time.monotonic()
 with (a.out/(str(i)+'.log')).open('xb')as f:r=subprocess.run(row['argv'],cwd=row['cwd'],stdout=f,stderr=subprocess.STDOUT,timeout=120)
 save(a.out/(str(i)+'-status.json'),{'returncode':r.returncode,'elapsed':time.monotonic()-t});assert r.returncode==0,(i,row)
print(json.dumps({'commands':len(commands),'reused':list(reuse),'no_substantive_analysis':True}))
