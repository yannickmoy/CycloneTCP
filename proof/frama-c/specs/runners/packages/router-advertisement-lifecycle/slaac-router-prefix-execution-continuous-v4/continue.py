from pathlib import Path
import argparse,json,subprocess,os,datetime
p=argparse.ArgumentParser();p.add_argument('--root',type=Path,required=True);p.add_argument('--evidence',type=Path,required=True);a=p.parse_args();r=a.root.resolve();e=a.evidence.resolve();rp=Path(__file__).resolve().parent.parent
assert json.loads((e/'generation2-full/freeze.json').read_text())['unchanged']
steps=[]
for name in ['setup3','calibration2','preflight2','assess1','early1','callers1']:
 tool=rp/('slaac-router-prefix-preflight-continuous-v3/execute.py' if name=='preflight2' else 'slaac-router-prefix-execution-continuous-v4/execute.py')
 cmd=['python3','-B',str(tool),'--root',str(r),'--evidence',str(e)]+([] if name=='preflight2' else ['--stage',name]);assert not(e/(name+'-full')).exists();(e/(name+'-continuation-argv.json')).write_text(json.dumps({'argv':cmd,'cwd':str(r)},indent=2)+'\n')
 with (e/(name+'-continuation.log')).open('x') as f:rc=subprocess.run(cmd,cwd=r,stdout=f,stderr=subprocess.STDOUT).returncode
 steps.append({'name':name,'exit':rc});(e/'initial-sequence-status.json').write_text(json.dumps(steps,indent=2)+'\n');os.sync();print(name,rc,flush=True);assert rc==0,(name,rc);assert json.loads((e/(name+'-full/freeze.json')).read_text())['unchanged']
