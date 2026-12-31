"""One fixed source/profile/setup sequence; no substantive proof schedule."""
from pathlib import Path
import argparse,subprocess,json,os
p=argparse.ArgumentParser();p.add_argument('--root',type=Path,required=True);p.add_argument('--evidence',type=Path,required=True);a=p.parse_args();e=a.evidence.resolve();here=Path(__file__).resolve().parent
stages=[]
for name in ['generation1','setup1','plans1','calibration1','preflight1']:
 cmd=['python3','-B',str(here/'execute.py'),'--root',str(a.root.resolve()),'--evidence',str(e),'--stage',name]
 with (e/(name+'-controller.log')).open('x') as f:rc=subprocess.run(cmd,cwd=a.root,stdout=f,stderr=subprocess.STDOUT).returncode
 stages.append({'name':name,'argv':cmd,'exit':rc});(e/'preparation-sequence.json').write_text(json.dumps(stages,indent=2)+'\n');os.sync();print(name,rc,flush=True);assert rc==0,(name,rc)
print('Fixed preparation sequence closed')
