from pathlib import Path
import argparse,json,subprocess,os
p=argparse.ArgumentParser();p.add_argument('--setup',type=Path,required=True);p.add_argument('--plans',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();a.out.mkdir();here=Path(__file__).resolve().parent;rp=here.parent
for name,cmd in [('reuse-guards',['python3','-B',str(rp/'original-body-reuse-continuous-v5/test_replay.py')]),('binding',['python3','-B',str(here/'audit_setup.py'),'--setup',str(a.setup),'--plans',str(a.plans),'--out',str(a.out/'binding')])]:
 (a.out/(name+'-argv.json')).write_text(json.dumps(cmd,indent=2)+'\n')
 with (a.out/(name+'.log')).open('xb') as f:rc=subprocess.run(cmd,stdout=f,stderr=subprocess.STDOUT).returncode
 (a.out/(name+'-status.json')).write_text(json.dumps({'exit':rc})+'\n');assert rc==0,(name,rc)
os.sync()
