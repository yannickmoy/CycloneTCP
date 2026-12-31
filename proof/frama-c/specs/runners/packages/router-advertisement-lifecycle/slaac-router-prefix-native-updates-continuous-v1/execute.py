from pathlib import Path
import argparse,json,subprocess,os
p=argparse.ArgumentParser();p.add_argument('--root',type=Path,required=True);p.add_argument('--evidence',type=Path,required=True);a=p.parse_args();r=a.root.resolve();e=a.evidence.resolve();here=Path(__file__).parent;rp=here.parent;name='native-updates1';assert json.loads((e/'native2-full/freeze.json').read_text())['unchanged'];cmd=['python3','-B',str(rp/'continuous-runtime-v3/capture.py'),'--root',str(r),'--out',str(e/(name+'-full'))]
for x in [here,e/'native1',e/'native2',e/'generation2/prepared',e/'baseline1/run']:cmd+=['--input-root',str(x)]
for x in [e/'baseline1/run/why3.conf',e/'baseline1/run/ipv6__slaac_misc.c/config/net_config.h']:cmd+=['--config',str(x)]
cmd+=['--','python3','-B',str(here/'replay.py'),'--baseline',str(e/'baseline1/run'),'--prepared',str(e/'generation2/prepared'),'--prior',str(e/'native2'),'--capture',str(e/(name+'-full')),'--out',str(e/name)];assert not(e/name).exists();(e/(name+'-plan.json')).write_text(json.dumps({'argv':cmd,'cwd':str(r)},indent=2)+'\n')
with (e/(name+'-wrapper.log')).open('x') as f:rc=subprocess.run(cmd,cwd=r,stdout=f,stderr=subprocess.STDOUT).returncode
(e/(name+'-status.json')).write_text(json.dumps({'exit':rc})+'\n');os.sync();print(name,rc,flush=True);assert rc==0;assert json.loads((e/(name+'-full/freeze.json')).read_text())['unchanged']
