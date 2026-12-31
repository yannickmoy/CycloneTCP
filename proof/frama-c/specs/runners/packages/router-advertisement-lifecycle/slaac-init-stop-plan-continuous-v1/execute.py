"""Bounded sequential SLAAC work unit. No retries; every run gets fresh outputs."""
from pathlib import Path
import argparse,json,hashlib,subprocess,os,datetime
p=argparse.ArgumentParser();p.add_argument('--evidence',type=Path,required=True);p.add_argument('--root',type=Path,required=True);p.add_argument('--stages',required=True);a=p.parse_args();e=a.evidence.resolve();root=a.root.resolve();here=Path(__file__).resolve().parent;rp=here.parent;cp=rp.parents[2]/'contracts/packages/router-advertisement-lifecycle/slaac-init-stop-continuous-v1';driver=rp/'slaac-init-stop-continuous-v1';adapter=rp/'original-body-adapter-continuous-v1';baseline=e/'baseline2/run';candidate=e/'candidate1';runtime=rp/'continuous-runtime-v2/capture.py';state=rp.parents[3]/'codebase/continuous-dispatch-state/igmp.json'
qualification=json.loads((e/'baseline2-profile-qualification.json').read_text())
assert qualification['all_other_outer_inputs_equal'] and qualification['all_source_snapshot_files_currently_equal']
for path,digest in qualification['profile_pins'].items():assert hashlib.sha256(Path(path).read_bytes()).hexdigest()==digest
# Baseline proof outcomes are not reused; only these exact profile inputs are consumed.
def write(path,value):
 path.write_text(json.dumps(value,indent=2)+'\n')
 with path.open('rb') as f:os.fsync(f.fileno())
def progress(name,status):
 d=json.loads(state.read_text());d.update(status='active',phase=name+'-'+status);d['progress'].update(updated_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),evidence=str(e),source_root=str(root));t=state.with_suffix('.tmp');write(t,d);os.replace(t,state)
for name in a.stages.split(','):
 roots=[here,adapter,cp,driver];configs=[]
 if name=='generation1':
  command=['python3','-B',str(adapter/'lane_importer.py'),'prepare','--root',str(root),'--canonical-catalog',str(root/'proof/frama-c/specs/contracts/catalog.json'),'--interfaces',str(cp/'interfaces.json'),'--out',str(candidate)]
 else:
  assert (candidate/'preparation.json').is_file();roots += [candidate,baseline];configs=[baseline/'ipv6__slaac.c/config/net_config.h',baseline/'why3.conf']
  if name=='preflight1':
   pre=rp/'slaac-init-stop-preflight-continuous-v1';roots += [pre,rp/'slaac-init-stop-native-v1'];command=['python3','-B',str(pre/'preflight.py'),'--baseline',str(baseline),'--prepared',str(candidate),'--setup',str(e/'setup1'),'--out',str(e/name)]
  elif name=='native1':
   native=rp/'slaac-init-stop-native-v1';roots += [native];command=['python3','-B',str(native/'native_replay.py'),'--baseline',str(baseline),'--prepared',str(candidate),'--capture',str(e/(name+'-full')),'--out',str(e/name)]
  else:
   phase={'setup1':'setup','assess1':'assess','final1':'final','controls1':'controls','callers1':'callers'}[name];command=['python3','-B',str(driver/'phase.py'),'--baseline',str(baseline),'--prepared',str(candidate),'--out',str(e/name),'--phase',phase]
 cmd=['python3','-B',str(runtime),'--root',str(root),'--out',str(e/(name+'-full'))]
 for r in roots:cmd+=['--input-root',str(r)]
 for c in configs:cmd+=['--config',str(c)]
 cmd+=['--',*command]
 plan=e/(name+'-continuous-plan.json');assert not plan.exists() and not (e/(name+'-full')).exists();write(plan,{'argv':cmd,'cwd':str(root),'source_roots':[str(x) for x in roots],'configs':[str(x) for x in configs]});progress(name,'active')
 with (e/(name+'-continuous-wrapper.log')).open('x') as log:rc=subprocess.run(cmd,cwd=root,stdout=log,stderr=subprocess.STDOUT).returncode
 write(e/(name+'-continuous-status.json'),{'exit':rc});progress(name,'closed' if rc==0 else 'blocked');print('CLOSED',name,rc,flush=True)
 assert rc==0,(name,rc)
 assert json.loads((e/(name+'-full/freeze.json')).read_text())['unchanged']
