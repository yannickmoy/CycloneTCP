from pathlib import Path
import argparse,json,subprocess,os
p=argparse.ArgumentParser();p.add_argument('--setup',type=Path,required=True);p.add_argument('--calibration',type=Path,required=True);p.add_argument('--prepared',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();a.out.mkdir();rp=Path(__file__).resolve().parent.parent;E=a.setup.parent
commands=[('binding',['python3','-B',str(Path(__file__).parent/'check.py'),'--setup',str(a.setup),'--calibration',str(a.calibration),'--prepared',str(a.prepared),'--out',str(a.out/'binding')]),('fixtures',['python3','-B',str(rp/'slaac-router-prefix-native-preflight-continuous-v1/check.py'),'--baseline',str(E/'baseline1/run'),'--out',str(a.out/'fixtures')])]
for name,cmd in commands:
 (a.out/(name+'-argv.json')).write_text(json.dumps({'argv':cmd,'cwd':str(Path.cwd())},indent=2)+'\n')
 with (a.out/(name+'.log')).open('x') as f:rc=subprocess.run(cmd,stdout=f,stderr=subprocess.STDOUT).returncode
 (a.out/(name+'-status.json')).write_text(json.dumps({'exit':rc})+'\n');assert rc==0,(name,rc)
os.sync()
