"""One fixed stage at a time; stop on orchestration/freeze failure, never retry."""
from pathlib import Path
import argparse,json,hashlib,subprocess,os,datetime
p=argparse.ArgumentParser();p.add_argument('--root',type=Path,required=True);p.add_argument('--evidence',type=Path,required=True);p.add_argument('--stage',required=True);a=p.parse_args();root=a.root.resolve();e=a.evidence.resolve();here=Path(__file__).resolve().parent;rp=here.parent;cp=rp.parents[2]/'contracts/packages/router-advertisement-lifecycle/slaac-router-prefix-continuous-v3';baseline=e/'baseline1/run';prepared=e/'generation3/prepared';formal=rp/'slaac-router-prefix-formal-continuous-v4';runtime=rp/'continuous-runtime-v3/capture.py';name=a.stage
q=json.loads((e/'baseline1-profile-qualification.json').read_text());assert q['all_source_snapshot_files_currently_equal'] and q['all_other_outer_inputs_equal']
for path,digest in q['profile_pins'].items():assert hashlib.sha256(Path(path).read_bytes()).hexdigest()==digest,path
roots=[here,rp/'slaac-router-prefix-setup-continuous-v1',rp/'slaac-router-prefix-preparation-continuous-v5',formal,rp/'slaac-router-prefix-control-preparation-continuous-v2',rp/'slaac-router-prefix-termination-correction-continuous-v1',rp/'original-body-adapter-continuous-v3',rp/'original-body-reuse-continuous-v6',baseline]
configs=[baseline/'ipv6__slaac_misc.c/config/net_config.h',baseline/'why3.conf']
if name=='generation3':
 roots += [cp]
 command=['python3','-B',str(rp/'original-body-adapter-continuous-v3/lane_importer.py'),'prepare','--root',str(root),'--canonical-catalog',str(root/'proof/frama-c/specs/contracts/catalog.json'),'--interfaces',str(cp/'interfaces.json'),'--out',str(e/name/'prepared')]
elif name=='setup4':
 assert json.loads((e/'generation3-full/freeze.json').read_text())['unchanged'];roots += [prepared,cp]
 command=['python3','-B',str(formal/'setup.py'),'--baseline',str(baseline),'--prepared',str(prepared),'--out',str(e/name)]
elif name=='preflight3':
 roots += [prepared,cp,e/'setup4',e/'calibration3',rp/'slaac-router-prefix-preflight-continuous-v3']
 command=['python3','-B',str(rp/'slaac-router-prefix-preflight-continuous-v3/check.py'),'--setup',str(e/'setup4'),'--calibration',str(e/'calibration3'),'--prepared',str(prepared),'--out',str(e/name)]
else:
 assert json.loads((e/'setup4-full/freeze.json').read_text())['unchanged'];roots += [prepared,cp,e/'setup4',e/'plans2']
 phase={'calibration3':'calibration','final2':'final','controls2':'controls','callers2':'callers','early2':'early'}[name]
 command=['python3','-B',str(formal/'phase.py'),'--setup',str(e/'setup4'),'--plans',str(e/'plans2'),'--capture',str(e/(name+'-full')),'--out',str(e/name),'--phase',phase]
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
