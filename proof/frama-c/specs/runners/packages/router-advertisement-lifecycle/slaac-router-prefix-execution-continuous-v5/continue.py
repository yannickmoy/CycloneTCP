from pathlib import Path
import argparse,json,subprocess,os
p=argparse.ArgumentParser();p.add_argument('--root',type=Path,required=True);p.add_argument('--evidence',type=Path,required=True);a=p.parse_args();r=a.root.resolve();e=a.evidence.resolve();here=Path(__file__).parent;rp=here.parent
for name in ['assess1','early1','callers1']:
 assert json.loads((e/(name+'-full/freeze.json')).read_text())['unchanged']
for name in ['generation3','setup4','calibration3','preflight3','final2','controls2','callers2']:
 cmd=['python3','-B',str(here/'execute.py'),'--root',str(r),'--evidence',str(e),'--stage',name];assert not(e/(name+'-full')).exists();(e/(name+'-sequence-argv.json')).write_text(json.dumps({'argv':cmd,'cwd':str(r)},indent=2)+'\n')
 with (e/(name+'-sequence.log')).open('x') as f:rc=subprocess.run(cmd,cwd=r,stdout=f,stderr=subprocess.STDOUT).returncode
 (e/(name+'-sequence-status.json')).write_text(json.dumps({'exit':rc})+'\n');os.sync();print(name,rc,flush=True);assert rc==0,(name,rc);assert json.loads((e/(name+'-full/freeze.json')).read_text())['unchanged']
