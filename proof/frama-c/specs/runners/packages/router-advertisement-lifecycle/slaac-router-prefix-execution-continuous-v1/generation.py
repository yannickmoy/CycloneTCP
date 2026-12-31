from pathlib import Path
import argparse,json,hashlib,subprocess,os
p=argparse.ArgumentParser();p.add_argument('--root',type=Path,required=True);p.add_argument('--evidence',type=Path,required=True);a=p.parse_args();r=a.root.resolve();e=a.evidence.resolve();rp=Path(__file__).resolve().parent.parent;cp=rp.parents[2]/'contracts/packages/router-advertisement-lifecycle/slaac-router-prefix-continuous-v1';base=e/'baseline1/run';q=json.loads((e/'baseline1-profile-qualification.json').read_text());assert q['all_source_snapshot_files_currently_equal'] and q['all_other_outer_inputs_equal']
for path,digest in q['profile_pins'].items():assert hashlib.sha256(Path(path).read_bytes()).hexdigest()==digest,path
roots=[Path(__file__).parent,rp/'slaac-router-prefix-preparation-continuous-v4',rp/'slaac-router-prefix-setup-continuous-v1',rp/'original-body-adapter-continuous-v3',base]
cmd=['python3','-B',str(rp/'continuous-runtime-v3/capture.py'),'--root',str(r),'--out',str(e/'generation1-full')]
for x in roots:cmd+=['--input-root',str(x)]
for x in [e/'baseline1-profile-qualification.json',base/'why3.conf',base/'ipv6__slaac_misc.c/config/net_config.h']:cmd+=['--config',str(x)]
cmd+=['--','python3','-B',str(rp/'slaac-router-prefix-setup-continuous-v1/generate.py'),'--root',str(r),'--baseline',str(base),'--contracts',str(cp),'--out',str(e/'generation1')]
def write(p,d):
 with p.open('x') as f:json.dump(d,f,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
assert not(e/'generation1').exists() and not cp.exists();write(e/'generation1-plan.json',{'argv':cmd,'cwd':str(r)})
with (e/'generation1-wrapper.log').open('xb') as f:rc=subprocess.run(cmd,cwd=r,stdout=f,stderr=subprocess.STDOUT).returncode;f.flush();os.fsync(f.fileno())
write(e/'generation1-wrapper-status.json',{'exit':rc});os.sync();print('generation',rc,flush=True);assert rc==0;assert json.loads((e/'generation1-full/freeze.json').read_text())['unchanged']
