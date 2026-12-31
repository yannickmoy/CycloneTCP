"""Write fixed argv, strict native syntax, then zero-goal display-option calibration."""
from pathlib import Path
import argparse,json,shlex,subprocess,os
p=argparse.ArgumentParser();p.add_argument('--evidence',type=Path,required=True);p.add_argument('--capture',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();e=a.evidence.resolve();a.out.mkdir();rp=Path(__file__).resolve().parent.parent;baseline=e/'baseline1/run';stages=[]
def run(name,args):
 (a.out/(name+'-argv.json')).write_text(json.dumps({'argv':args,'cwd':str(Path.cwd())},indent=2)+'\n')
 with (a.out/(name+'.log')).open('xb') as f:rc=subprocess.run(args,stdout=f,stderr=subprocess.STDOUT).returncode
 stages.append({'name':name,'exit':rc});(a.out/'stages.json').write_text(json.dumps(stages,indent=2)+'\n');os.sync();assert rc==0,(name,rc)
run('plans',['python3','-B',str(rp/'ipv6-header-format-plans-continuous-v1/prepare_plan.py'),'--baseline',str(baseline),'--out',str(e/'plans1')])
d=json.loads((e/'plans1/schedule.json').read_text());assert {k:len(v) for k,v in d['phases'].items()}=={'assessment':10,'final':10,'controls':13,'callers':8,'calibration':1}
raw=shlex.split((baseline/'ipv6__ipv6.c/native-command.txt').read_text());cmd=[x for x in raw[:-1] if x!='-fsyntax-only']
run('native-syntax',cmd+['-Wall','-Wextra','-Werror','-Wno-unused-parameter','-fsyntax-only',str(rp/'ipv6-header-format-native-continuous-v1/native.c')])
run('calibration',['python3','-B',str(rp/'ipv6-header-format-formal-continuous-v1/phase.py'),'--setup',str(e/'setup1'),'--plans',str(e/'plans1'),'--capture',str(a.capture),'--out',str(e/'calibration1'),'--phase','calibration'])
os.sync();print('Prospective schedules/native syntax/calibration closed')
