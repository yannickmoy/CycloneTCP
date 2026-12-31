"""One fixed stage at a time; stop on orchestration/freeze failure, never retry."""
from pathlib import Path
import argparse,json,hashlib,subprocess,os,datetime
p=argparse.ArgumentParser();p.add_argument('--root',type=Path,required=True);p.add_argument('--evidence',type=Path,required=True);p.add_argument('--stage',required=True);a=p.parse_args();root=a.root.resolve();e=a.evidence.resolve();here=Path(__file__).resolve().parent;rp=here.parent;cp=rp.parents[2]/'contracts/packages/router-advertisement-lifecycle/icmpv6-generic-error-continuous-v1';baseline=e/'baseline1/run';prepared=e/'generation1/prepared';formal=rp/'icmpv6-generic-error-formal-continuous-v1';runtime=rp/'continuous-runtime-v3/capture.py';name=a.stage
q=json.loads((e/'baseline1-profile-qualification.json').read_text());assert q['all_source_snapshot_files_currently_equal'] and q['all_other_outer_inputs_equal']
for path,digest in q['profile_pins'].items():assert hashlib.sha256(Path(path).read_bytes()).hexdigest()==digest,path
roots=[here,rp/'icmpv6-generic-error-setup-continuous-v1',rp/'icmpv6-dump-error-tail-preparation-continuous-v3',formal,rp/'icmpv6-generic-error-native-continuous-v1',rp/'original-body-adapter-continuous-v3',rp/'original-body-reuse-continuous-v6',baseline]
configs=[baseline/'ipv6__icmpv6.c/config/net_config.h',baseline/'why3.conf',e/'baseline1-profile-qualification.json',e/'activation-dedup.json',e/'preparation-plan.json',root.parent/'SOURCE_SNAPSHOT.json']
if name=='generation1':
 command=['python3','-B',str(rp/'icmpv6-generic-error-setup-continuous-v1/generate.py'),'--root',str(root),'--baseline',str(baseline),'--contracts',str(cp),'--out',str(e/name)]
elif name=='setup1':
 assert json.loads((e/'generation1-full/freeze.json').read_text())['unchanged'];roots += [prepared,cp]
 command=['python3','-B',str(formal/'setup.py'),'--baseline',str(baseline),'--prepared',str(prepared),'--out',str(e/name)]
elif name=='plans1':
 assert json.loads((e/'setup1-full/freeze.json').read_text())['unchanged'];roots += [prepared,cp,e/'setup1']
 command=['python3','-B',str(formal/'prepare_plan.py'),'--baseline',str(baseline),'--out',str(e/name)]
elif name=='preflight1':
 assert json.loads((e/'calibration1-full/freeze.json').read_text())['unchanged'];roots += [prepared,cp,e/'setup1',e/'plans1',e/'calibration1',rp/'icmpv6-generic-error-preflight-continuous-v1']
 command=['python3','-B',str(rp/'icmpv6-generic-error-preflight-continuous-v1/audit_setup.py'),'--setup',str(e/'setup1'),'--plans',str(e/'plans1'),'--calibration',str(e/'calibration1'),'--out',str(e/name)]
else:
 assert json.loads((e/'setup1-full/freeze.json').read_text())['unchanged'];roots += [prepared,cp,e/'setup1',e/'plans1']
 phase={'calibration1':'calibration','assess1':'assessment','final1':'final','controls1':'controls','callers1':'callers'}[name]
 command=['python3','-B',str(formal/'phase.py'),'--setup',str(e/'setup1'),'--plans',str(e/'plans1'),'--capture',str(e/(name+'-full')),'--out',str(e/name),'--phase',phase]
cmd=['python3','-B',str(runtime),'--root',str(root),'--out',str(e/(name+'-full'))]
for x in roots:cmd+=['--input-root',str(x)]
for x in configs:cmd+=['--config',str(x)]
cmd+=['--',*command]
def write(p,x):
 with p.open('x') as f:json.dump(x,f,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
assert not (e/name).exists() and not(e/(name+'-full')).exists();write(e/(name+'-plan.json'),{'argv':cmd,'cwd':str(root),'inputs':[str(x) for x in roots],'configs':[str(x) for x in configs]})
state=rp.parents[3]/'codebase/continuous-dispatch-state/igmp.json';d=json.loads(state.read_text());d['phase']=name+'-active';d['progress']['updated_utc']=datetime.datetime.now(datetime.timezone.utc).isoformat();tmp=state.with_suffix('.next');tmp.write_text(json.dumps(d,indent=2)+'\n');os.replace(tmp,state)
with (e/(name+'-wrapper.log')).open('xb') as f:rc=subprocess.run(cmd,cwd=root,stdout=f,stderr=subprocess.STDOUT).returncode;f.flush();os.fsync(f.fileno())
write(e/(name+'-status.json'),{'exit':rc});print(name,rc,flush=True);assert rc==0,(name,rc);assert json.loads((e/(name+'-full/freeze.json')).read_text())['unchanged'];os.sync()
