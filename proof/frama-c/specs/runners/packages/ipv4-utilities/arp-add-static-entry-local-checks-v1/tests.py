"""First task-local policy/feature tests; invoke under contemporaneous runtime capture."""
from pathlib import Path
import argparse,hashlib,json,os,re,subprocess
p=argparse.ArgumentParser();p.add_argument('--root',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();assert not a.out.exists();a.out.mkdir(parents=True)
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,x):
 with p.open('x')as f:json.dump(x,f,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
results=[]
for name,where,pattern,count in [('policy','proof/frama-c','test_proof_policy.py',31),('features','proof/frama-c/codebase','test_features.py',15)]:
 argv=['python3','-B','-m','unittest','discover','-s',where,'-p',pattern];log=a.out/(name+'.log');save(a.out/(name+'-argv.json'),{'argv':argv,'cwd':str(a.root)})
 with log.open('xb')as f:r=subprocess.run(argv,cwd=a.root,stdout=f,stderr=subprocess.STDOUT,timeout=90,env={**os.environ,'PYTHONDONTWRITEBYTECODE':'1'})
 save(a.out/(name+'-status.json'),{'returncode':r.returncode,'log_sha256':h(log)});assert r.returncode==0
 text=log.read_text();assert re.findall(r'^Ran (\d+) tests? in .+$',text,re.M)==[str(count)]and re.search(r'^OK$',text,re.M);results.append({'name':name,'argv':argv,'count':count,'log_sha256':h(log)})
save(a.out/'result.json',{'tests':results,'scope':'First tests for this task under a contemporaneous outer runtime/source capture. No proof or historical test capture is inferred.'});print(json.dumps({'counts':[x['count']for x in results]}))
