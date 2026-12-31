"""Wait for the already-running final phase; execute only unstarted fixed stages."""
from pathlib import Path
import argparse,json,subprocess,time,hashlib,os
p=argparse.ArgumentParser();p.add_argument('--root',type=Path,required=True);p.add_argument('--evidence',type=Path,required=True);a=p.parse_args();e=a.evidence.resolve();root=a.root.resolve();rp=Path(__file__).resolve().parent.parent
stages=[('controls1',rp/'slaac-dump-refined-execution-continuous-v1/execute.py'),('callers1',rp/'slaac-dump-refined-execution-continuous-v1/execute.py'),('native1',rp/'slaac-dump-auxiliary-continuous-v4/execute.py')]
commands=[['python3','-B',str(tool),'--root',str(root),'--evidence',str(e),'--stage',name] for name,tool in stages]
with (e/'fixed-continuation-plan.json').open('x') as f:json.dump({'argv':commands,'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'gate':'Existing final1 must close exit0 with unchanged before/after; never retry a stage'},f,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
for _ in range(1200):
 if (e/'final1-status.json').exists():break
 time.sleep(2)
else:raise TimeoutError('Final phase closure missing')
prior='final1'
for (name,tool),cmd in zip(stages,commands):
 assert json.loads((e/(prior+'-status.json')).read_text())=={'exit':0}
 assert json.loads((e/(prior+'-full/freeze.json')).read_text())['unchanged']
 assert json.loads((e/(prior+'-full/inputs-before.json')).read_text())==json.loads((e/(prior+'-full/inputs-after.json')).read_text())
 assert not (e/name).exists() and not(e/(name+'-plan.json')).exists()
 with (e/(name+'-continuation.log')).open('xb') as f:rc=subprocess.run(cmd,cwd=root,stdout=f,stderr=subprocess.STDOUT).returncode;f.flush();os.fsync(f.fileno())
 print(name,rc,flush=True);assert rc==0,(name,rc);prior=name
os.sync();print('Fixed continuation closed')
