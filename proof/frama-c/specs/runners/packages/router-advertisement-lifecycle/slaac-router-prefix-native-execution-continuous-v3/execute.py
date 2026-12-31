from pathlib import Path
import argparse,json,subprocess,hashlib,os
p=argparse.ArgumentParser();p.add_argument('--root',type=Path,required=True);p.add_argument('--evidence',type=Path,required=True);a=p.parse_args();r=a.root.resolve();e=a.evidence.resolve();rp=Path(__file__).resolve().parent.parent;name='native2';assert json.loads((e/'preflight2-full/freeze.json').read_text())['unchanged'];assert json.loads((e/'preflight2-status.json').read_text())['exit']==0
cmd=['python3','-B',str(rp/'continuous-runtime-v3/capture.py'),'--root',str(r),'--out',str(e/(name+'-full'))]
for x in [Path(__file__).parent,rp/'slaac-router-prefix-native-continuous-v3',e/'generation2/prepared',e/'baseline1/run',e/'preflight2',e/'native1']:cmd+=['--input-root',str(x)]
for x in [e/'generation1/profile.json',e/'baseline1/run/why3.conf',e/'baseline1/run/ipv6__slaac_misc.c/config/net_config.h']:cmd+=['--config',str(x)]
cmd+=['--','python3','-B',str(rp/'slaac-router-prefix-native-continuous-v3/native_replay.py'),'--baseline',str(e/'baseline1/run'),'--prepared',str(e/'generation2/prepared'),'--out',str(e/name),'--capture',str(e/(name+'-full')),'--profile',str(e/'generation1/profile.json'),'--prior',str(e/'native1')]
assert not(e/name).exists() and not(e/(name+'-full')).exists();(e/(name+'-plan.json')).write_text(json.dumps({'argv':cmd,'cwd':str(r)},indent=2)+'\n')
with (e/(name+'-wrapper.log')).open('x') as f:rc=subprocess.run(cmd,cwd=r,stdout=f,stderr=subprocess.STDOUT).returncode
(e/(name+'-status.json')).write_text(json.dumps({'exit':rc})+'\n');os.sync();print(name,rc,flush=True);assert rc==0;assert json.loads((e/(name+'-full/freeze.json')).read_text())['unchanged']
