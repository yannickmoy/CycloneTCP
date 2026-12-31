from pathlib import Path
import argparse,json,subprocess,os,hashlib
p=argparse.ArgumentParser();p.add_argument('--root',type=Path,required=True);p.add_argument('--evidence',type=Path,required=True);a=p.parse_args();root=a.root.resolve();e=a.evidence.resolve();here=Path(__file__).resolve().parent;rp=here.parent
assert json.loads((e/'native1-status.json').read_text())=={'exit':1};assert json.loads((e/'native1-full/freeze.json').read_text())['unchanged']
assert json.loads((e/'native2-status.json').read_text())=={'exit':1} and json.loads((e/'native2-full/freeze.json').read_text())['unchanged']
assert not(e/'native2').exists(), 'Failed source-check phase must have no candidate program output'
for n in ['final1','controls1','callers1']:assert json.loads((e/(n+'-status.json')).read_text())=={'exit':0} and json.loads((e/(n+'-full/freeze.json')).read_text())['unchanged']
roots=[here,rp/'slaac-dump-native-continuous-v4',e/'generation2/prepared',e/'baseline1/run',e/'native1',e/'native1-full',rp.parents[2]/'contracts/packages/router-advertisement-lifecycle/slaac-dump-continuous-v2'];configs=[e/'generation1/profile.json',e/'baseline1/run/why3.conf',e/'baseline1/run/ipv6__slaac_misc.c/config/net_config.h']
cmd=['python3','-B',str(rp/'continuous-runtime-v3/capture.py'),'--root',str(root),'--out',str(e/'native3-full')]
for x in roots:cmd+=['--input-root',str(x)]
for x in configs:cmd+=['--config',str(x)]
cmd+=['--','python3','-B',str(here/'run.py'),'--evidence',str(e)]
assert not (e/'native3-full').exists() and not(e/'native3').exists()
with (e/'native3-plan.json').open('x') as f:json.dump({'argv':cmd,'cwd':str(root),'runner_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'original_not_reexecuted':True},f,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
with (e/'native3-wrapper.log').open('xb') as f:rc=subprocess.run(cmd,cwd=root,stdout=f,stderr=subprocess.STDOUT).returncode;f.flush();os.fsync(f.fileno())
with (e/'native3-status.json').open('x') as f:json.dump({'exit':rc},f);f.write('\n');f.flush();os.fsync(f.fileno())
print('native3',rc,flush=True);assert rc==0;assert json.loads((e/'native3-full/freeze.json').read_text())['unchanged'];os.sync()
