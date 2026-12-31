"""Wait for the fixed initial batch, then publish the mapped guarantee correction once."""
from pathlib import Path
import argparse,json,subprocess,hashlib,time,os
p=argparse.ArgumentParser();p.add_argument('--root',type=Path,required=True);p.add_argument('--evidence',type=Path,required=True);a=p.parse_args();r=a.root.resolve();e=a.evidence.resolve();here=Path(__file__).parent;rp=here.parent;cp=rp.parents[2]/'contracts/packages/router-advertisement-lifecycle'
for _ in range(120):
 if (e/'callers1-status.json').exists():break
 time.sleep(5)
else:raise TimeoutError('Initial fixed sequence did not close; no execution')
for name in ['assess1','early1','callers1']:
 assert json.loads((e/(name+'-status.json')).read_text())=={'exit':0};assert json.loads((e/(name+'-full/freeze.json')).read_text())['unchanged']
commands=[('termination-revision',['python3','-B',str(rp/'slaac-router-prefix-termination-correction-continuous-v1/prepare.py'),'--old',str(cp/'slaac-router-prefix-continuous-v2'),'--out',str(cp/'slaac-router-prefix-continuous-v3'),'--controls',str(rp/'slaac-router-prefix-control-preparation-continuous-v2/controls.c')]),('plans2',['python3','-B',str(rp/'slaac-router-prefix-formal-continuous-v4/prepare_plan.py'),'--baseline',str(e/'baseline1/run'),'--out',str(e/'plans2')]),('final-sequence',['python3','-B',str(here/'continue.py'),'--root',str(r),'--evidence',str(e)])]
pins={str(p):hashlib.sha256(p.read_bytes()).hexdigest() for directory in [here,rp/'slaac-router-prefix-termination-correction-continuous-v1',rp/'slaac-router-prefix-formal-continuous-v4',rp/'slaac-router-prefix-control-preparation-continuous-v2'] for p in directory.rglob('*') if p.is_file()}
(e/'termination-followup-plan.json').write_text(json.dumps({'commands':commands,'cwd':str(r),'pins':pins,'refinements_used':1,'change':'Conditional early-return termination/exits only; no requirements/frame/body/helper/model change. New control source and exact selector sets are explicit.'},indent=2)+'\n');os.sync()
for name,cmd in commands:
 for path,h in pins.items():assert hashlib.sha256(Path(path).read_bytes()).hexdigest()==h,path
 with (e/(name+'-controller.log')).open('x') as f:rc=subprocess.run(cmd,cwd=r,stdout=f,stderr=subprocess.STDOUT).returncode
 (e/(name+'-controller-status.json')).write_text(json.dumps({'exit':rc})+'\n');os.sync();print(name,rc,flush=True);assert rc==0,(name,rc)
