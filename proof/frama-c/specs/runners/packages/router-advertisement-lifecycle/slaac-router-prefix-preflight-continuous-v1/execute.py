from pathlib import Path
import argparse,json,subprocess,os,hashlib
p=argparse.ArgumentParser();p.add_argument('--root',type=Path,required=True);p.add_argument('--evidence',type=Path,required=True);a=p.parse_args();r=a.root.resolve();e=a.evidence.resolve();rp=Path(__file__).resolve().parent.parent;name='preflight1';assert json.loads((e/'calibration1-full/freeze.json').read_text())['unchanged'];command=['python3','-B',str(Path(__file__).parent/'check.py'),'--setup',str(e/'setup2'),'--calibration',str(e/'calibration1'),'--prepared',str(e/'generation1/prepared'),'--out',str(e/name)];cmd=['python3','-B',str(rp/'continuous-runtime-v3/capture.py'),'--root',str(r),'--out',str(e/(name+'-full'))]
for x in [Path(__file__).parent,rp/'original-body-adapter-continuous-v3',e/'setup2',e/'calibration1',e/'generation1/prepared']:cmd+=['--input-root',str(x)]
cmd+=['--',*command];(e/(name+'-plan.json')).write_text(json.dumps({'argv':cmd,'cwd':str(r)},indent=2)+'\n')
with (e/(name+'-wrapper.log')).open('x') as f:rc=subprocess.run(cmd,cwd=r,stdout=f,stderr=subprocess.STDOUT).returncode
(e/(name+'-status.json')).write_text(json.dumps({'exit':rc})+'\n');os.sync();assert rc==0;assert json.loads((e/(name+'-full/freeze.json')).read_text())['unchanged'];print('preflight closed')
