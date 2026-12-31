"""One captured native execution of actual bodies; no retry or provider substitution."""
from pathlib import Path
import argparse,json,subprocess,hashlib,os
p=argparse.ArgumentParser();p.add_argument('--root',type=Path,required=True);p.add_argument('--evidence',type=Path,required=True);a=p.parse_args();root=a.root.resolve();e=a.evidence.resolve();here=Path(__file__).resolve().parent;rp=here.parent;native=rp/'ipv6-text-header-native-continuous-v1';baseline=e/'baseline1/run';prepared=e/'generation1/prepared'
for name in ['generation1','setup2']:
 assert json.loads((e/(name+'-full/freeze.json')).read_text())['unchanged']
 assert json.loads((e/(name+'-full/status.json')).read_text())['exit']==0
roots=[here,native,prepared,e/'generation1',baseline];configs=[e/'setup2-correction-plan.json',baseline/'ipv6__ipv6.c/config/net_config.h',baseline/'why3.conf']
cmd=['python3','-B',str(rp/'continuous-runtime-v3/capture.py'),'--root',str(root),'--out',str(e/'native1-full')]
for p in roots:cmd+=['--input-root',str(p)]
for p in configs:cmd+=['--config',str(p)]
cmd+=['--','python3','-B',str(native/'native_replay.py'),'--baseline',str(baseline),'--prepared',str(prepared),'--profile',str(e/'generation1/profile.json'),'--capture',str(e/'native1-full'),'--out',str(e/'native1')]
assert not(e/'native1').exists() and not(e/'native1-full').exists()
with (e/'native1-plan.json').open('x') as f:json.dump({'argv':cmd,'cwd':str(root),'pins':{str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in native.iterdir() if p.is_file()}},f,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
with (e/'native1-wrapper.log').open('x') as f:rc=subprocess.run(cmd,cwd=root,stdout=f,stderr=subprocess.STDOUT).returncode
(e/'native1-wrapper-status.json').write_text(json.dumps({'exit':rc})+'\n');os.sync();assert rc==0;assert json.loads((e/'native1-full/freeze.json').read_text())['unchanged'];print('Native capture closed')
