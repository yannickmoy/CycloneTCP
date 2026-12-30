"""Pin/run unchanged exit controls plus new runtime-cut reader controls."""
from pathlib import Path
import argparse,subprocess,json,sys,hashlib
p=argparse.ArgumentParser();p.add_argument('--actual-log',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();assert not a.out.exists();a.out.mkdir(parents=True);here=Path(__file__).resolve().parent
for x in here.glob('*.py'):compile(x.read_bytes(),str(x),'exec')
commands=[[sys.executable,'-B',str(here/'exit_controls.py'),'--out',str(a.out/'exit-controls.json')],[sys.executable,'-B',str(here/'alarm_controls.py'),'--actual-log',str(a.actual_log),'--out',str(a.out/'alarm-controls')]]
(a.out/'schedule.json').write_text(json.dumps(commands,indent=2)+'\n')
for i,v in enumerate(commands):
 with(a.out/(str(i)+'.log')).open('xb')as f:r=subprocess.run(v,stdout=f,stderr=subprocess.STDOUT)
 (a.out/(str(i)+'-status.json')).write_text(json.dumps({'returncode':r.returncode})+'\n');assert r.returncode==0
(a.out/'result.json').write_text(json.dumps({'commands':commands,'controls':7+5,'actual_log_sha256':hashlib.sha256(a.actual_log.read_bytes()).hexdigest(),'scope':'Read-only reader controls only; no Frama/native execution.'},indent=2)+'\n')
