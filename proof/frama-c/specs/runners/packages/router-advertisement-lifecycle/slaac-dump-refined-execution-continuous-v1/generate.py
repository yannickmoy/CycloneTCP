from pathlib import Path
import argparse,json,subprocess,os
p=argparse.ArgumentParser();p.add_argument('--root',type=Path,required=True);p.add_argument('--evidence',type=Path,required=True);p.add_argument('--initial',type=Path,required=True);p.add_argument('--contracts',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();a.out.mkdir();rp=Path(__file__).resolve().parent.parent
assert json.loads((a.evidence/'assess1-full/freeze.json').read_text())['unchanged'];stages=json.loads((a.evidence/'assess1/stages.json').read_text());assert len(stages)==12
cmds=[('loop-contracts',['python3','-B',str(rp/'slaac-dump-loop-refinement-continuous-v1/prepare.py'),'--initial',str(a.initial),'--root',str(a.root),'--out',str(a.contracts)]),('materialize',['python3','-B',str(rp/'original-body-adapter-continuous-v3/lane_importer.py'),'prepare','--root',str(a.root),'--canonical-catalog',str(a.root/'proof/frama-c/specs/contracts/catalog.json'),'--interfaces',str(a.contracts/'interfaces.json'),'--out',str(a.out/'prepared')])]
for name,cmd in cmds:
 (a.out/(name+'-argv.json')).write_text(json.dumps(cmd,indent=2)+'\n')
 with (a.out/(name+'.log')).open('xb') as f:rc=subprocess.run(cmd,cwd=a.root,stdout=f,stderr=subprocess.STDOUT).returncode
 (a.out/(name+'-status.json')).write_text(json.dumps({'exit':rc})+'\n');assert rc==0,(name,rc)
os.sync()
