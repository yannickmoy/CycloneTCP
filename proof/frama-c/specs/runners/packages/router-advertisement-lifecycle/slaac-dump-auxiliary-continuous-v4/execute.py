from pathlib import Path
import argparse,json,subprocess,os
p=argparse.ArgumentParser();p.add_argument('--root',type=Path,required=True);p.add_argument('--evidence',type=Path,required=True);p.add_argument('--stage',choices=['preflight3','native1'],required=True);a=p.parse_args();root=a.root.resolve();e=a.evidence.resolve();here=Path(__file__).resolve().parent;rp=here.parent;name=a.stage;baseline=e/'baseline1/run';prepared=e/'generation2/prepared';cp=rp.parents[2]/'contracts/packages/router-advertisement-lifecycle/slaac-dump-continuous-v2'
assert json.loads((e/'setup3-full/freeze.json').read_text())['unchanged']
roots=[here,rp/'original-body-adapter-continuous-v3',rp/'original-body-reuse-continuous-v6',rp/'slaac-dump-formal-continuous-v4',baseline,prepared,cp,e/'setup3',e/'plans4']
configs=[baseline/'ipv6__slaac_misc.c/config/net_config.h',baseline/'why3.conf',e/'setup3-full/freeze.json',e/'generation1/profile.json']
if name=='preflight3':
 tool=rp/'slaac-dump-preflight-continuous-v3';roots.append(tool);command=['python3','-B',str(tool/'run.py'),'--setup',str(e/'setup3'),'--plans',str(e/'plans4'),'--out',str(e/name)]
else:
 tool=rp/'slaac-dump-native-continuous-v2';roots.append(tool);command=['python3','-B',str(tool/'native_replay.py'),'--baseline',str(baseline),'--prepared',str(prepared),'--profile',str(e/'generation1/profile.json'),'--capture',str(e/(name+'-full')),'--out',str(e/name)]
cmd=['python3','-B',str(rp/'continuous-runtime-v3/capture.py'),'--root',str(root),'--out',str(e/(name+'-full'))]
for p in roots:cmd+=['--input-root',str(p)]
for p in configs:cmd+=['--config',str(p)]
cmd+=['--',*command]
def write(p,x):
 with p.open('x') as f:json.dump(x,f,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
assert not (e/name).exists() and not(e/(name+'-full')).exists();write(e/(name+'-plan.json'),{'argv':cmd,'cwd':str(root)})
with (e/(name+'-wrapper.log')).open('xb') as f:rc=subprocess.run(cmd,cwd=root,stdout=f,stderr=subprocess.STDOUT).returncode;f.flush();os.fsync(f.fileno())
write(e/(name+'-status.json'),{'exit':rc});print(name,rc,flush=True);assert rc==0,(name,rc);assert json.loads((e/(name+'-full/freeze.json')).read_text())['unchanged'];os.sync()
