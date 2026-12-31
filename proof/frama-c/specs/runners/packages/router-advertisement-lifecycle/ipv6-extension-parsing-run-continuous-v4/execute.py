"""One fixed source-bound phase per full capture; no retry or provider changes."""
from pathlib import Path
import argparse,json,hashlib,subprocess,os,datetime
p=argparse.ArgumentParser();p.add_argument('--root',type=Path,required=True);p.add_argument('--evidence',type=Path,required=True);p.add_argument('--stage',required=True);a=p.parse_args();root=a.root.resolve();e=a.evidence.resolve();here=Path(__file__).resolve().parent;rp=here.parent
order=['controls2','callers1'];assert a.stage in order
review=json.loads((e/'initial-review-map.json').read_text());h=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
for file,digest in review['pins'].items():assert h(file)==digest,file
for previous in ['generation2','setup3','baseline-qualification1','calibration1','plans2','review1','assess2','native1','final1','runtime-recovery1','setup4']+order[:order.index(a.stage)]:
 assert json.loads((e/(previous+'-full/freeze.json')).read_text())['unchanged'],previous
 assert json.loads((e/(previous+'-full/status.json')).read_text())['exit']==0,previous
# The original assessment outer interval has no historical closure. This gate
# validates a separately captured later equality observation, not restoration.
for suffix in ['full/status.json','supervisor/status.json']:
 assert json.loads((e/('recovery-inspection2-'+suffix)).read_text())['exit']==0
assert json.loads((e/'recovery-inspection2-full/freeze.json').read_text())['unchanged']
old_inputs=json.loads((e/'assess1-full/inputs-before.json').read_text())
new_inputs=json.loads((e/'recovery-inspection2-full/inputs-before.json').read_text())
assert all(new_inputs.get(k)==v for k,v in old_inputs.items())
observation=json.loads((e/'recovery-inspection2/inspection.json').read_text())
assert observation['current_inputs_equal_observation'] is True
assert observation['historical_outer_closure_available'] is False
assert len(observation['completed_inner_stages'])==8
assert observation['interrupted_stage']['wp_report_missing'] is True
assert not (e/'assess1/independent-ipv6ParseOptions').exists()
assert not (e/'assess1/context-ipv6ParseOptions').exists()
transition=json.loads((e/'runtime-recovery1/transition.json').read_text())
assert h(transition['library'])==transition['new_sha256']
assert json.loads((e/'controls1-full/freeze.json').read_text())['files_changed']==[transition['library']]
assert not json.loads((e/'controls1-full/freeze.json').read_text())['unchanged']
assert json.loads((e/'controls1-full/status.json').read_text())['exit']==1
assert len(json.loads((e/'controls1/stages.json').read_text()))==7
name=a.stage;assert not (e/name).exists() and not(e/(name+'-full')).exists()
roots=[here,rp/'ipv6-extension-parsing-formal-continuous-v3',rp/'ipv6-extension-parsing-native-continuous-v1',rp/'ipv6-extension-parsing-preparation-continuous-v3',rp/'original-body-adapter-continuous-v3',rp/'original-body-reuse-continuous-v6',e/'generation2/prepared',e/'setup3',e/'plans2',rp.parents[2]/'contracts/packages/router-advertisement-lifecycle/ipv6-extension-parsing-continuous-v2',e/'baseline1/run']
roots += [e/'setup4',e/'runtime-recovery1',e/'runtime-recovery1-full',rp/'ipv6-extension-parsing-runtime-recovery-v1',e/'controls1',e/'controls1-full',rp/'ipv6-extension-parsing-orchestration-recovery-v1',e/'recovery-inspection2',e/'recovery-inspection2-full',e/'recovery-inspection2-supervisor',e/'assess1']
if name=='native1':
 command=['python3','-B',str(rp/'ipv6-extension-parsing-native-continuous-v1/native_replay.py'),'--baseline',str(e/'baseline1/run'),'--prepared',str(e/'generation2/prepared'),'--profile',str(e/'generation2/profile.json'),'--capture',str(e/(name+'-full')),'--out',str(e/name)]
else:
 phase={'controls2':'controls-continuation','callers1':'callers'}[name]
 command=['python3','-B',str(rp/'ipv6-extension-parsing-formal-continuous-v3/phase.py'),'--setup',str(e/'setup4'),'--plans',str(e/'runtime-recovery1/plans' if name=='controls2' else e/'plans2'),'--capture',str(e/(name+'-full')),'--out',str(e/name),'--phase',phase]
argv=['python3','-B',str(rp/'continuous-runtime-v3/capture.py'),'--root',str(root),'--out',str(e/(name+'-full'))]
for path in roots:argv+=['--input-root',str(path)]
for path in list(review['pins'])+[str(e/'initial-review-map.json'),str(e/'assess1-full/inputs-before.json'),str(e/'recovery-inspection1-coverage-qualification.json'),str(e/'sqlite-runtime-observation.json'),str(e/'setup4-binding-review.json'),str(root.parent/'SOURCE_SNAPSHOT.json'),str(e/'baseline1/run/why3.conf'),str(e/'baseline1/run/ipv6__ipv6.c/config/net_config.h')]:argv+=['--config',path]
argv+=['--',*command]
def write(p,value):
 with p.open('x') as out:json.dump(value,out,indent=2);out.write('\n');out.flush();os.fsync(out.fileno())
write(e/(name+'-plan.json'),{'argv':argv,'cwd':str(root),'review_map_sha256':h(e/'initial-review-map.json')})
state=rp.parents[3]/'codebase/continuous-dispatch-state/igmp.json';d=json.loads(state.read_text());d['phase']=name+'-active';d['progress']={'updated_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'note':'Fixed extension parsing '+name+' phase; fresh single-chunk helper and frame/model cuts retained.'};tmp=state.with_suffix('.next');tmp.write_text(json.dumps(d,indent=2)+'\n');os.replace(tmp,state)
with (e/(name+'-wrapper.log')).open('xb') as f:rc=subprocess.run(argv,cwd=root,stdout=f,stderr=subprocess.STDOUT).returncode;f.flush();os.fsync(f.fileno())
write(e/(name+'-status.json'),{'exit':rc});os.sync();assert rc==0,(name,rc);assert json.loads((e/(name+'-full/freeze.json')).read_text())['unchanged'];print(name,'closed unchanged',flush=True)
