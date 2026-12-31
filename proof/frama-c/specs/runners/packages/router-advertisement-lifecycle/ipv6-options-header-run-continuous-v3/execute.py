"""One fixed source-bound phase per full capture; no retry or provider changes."""
from pathlib import Path
import argparse,json,hashlib,subprocess,os,datetime
p=argparse.ArgumentParser();p.add_argument('--root',type=Path,required=True);p.add_argument('--evidence',type=Path,required=True);p.add_argument('--stage',required=True);a=p.parse_args();root=a.root.resolve();e=a.evidence.resolve();here=Path(__file__).resolve().parent;rp=here.parent
order=['assess1','native1','final1','controls1','callers1'];assert a.stage in order
review=json.loads((e/'initial-review-map.json').read_text());h=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
for file,digest in review['pins'].items():assert h(file)==digest,file
for previous in ['generation2','setup2','baseline-qualification1','plans1','calibration2','review2']+order[:order.index(a.stage)]:
 assert json.loads((e/(previous+'-full/freeze.json')).read_text())['unchanged'],previous
 assert json.loads((e/(previous+'-full/status.json')).read_text())['exit']==0,previous
name=a.stage;assert not (e/name).exists() and not(e/(name+'-full')).exists()
roots=[here,rp/'ipv6-options-header-formal-continuous-v1',rp/'ipv6-options-header-native-continuous-v2',rp/'ipv6-options-header-preparation-continuous-v4',rp/'original-body-adapter-continuous-v4',rp/'original-body-reuse-continuous-v6',e/'generation2/prepared',e/'setup2',e/'plans1',rp.parents[2]/'contracts/packages/router-advertisement-lifecycle/ipv6-options-header-continuous-v2',e/'baseline1/run']
if name=='native1':
 command=['python3','-B',str(rp/'ipv6-options-header-native-continuous-v2/native_replay.py'),'--baseline',str(e/'baseline1/run'),'--prepared',str(e/'generation2/prepared'),'--profile',str(e/'generation2/profile.json'),'--capture',str(e/(name+'-full')),'--out',str(e/name)]
else:
 phase={'assess1':'assessment','final1':'final','controls1':'controls','callers1':'callers'}[name]
 command=['python3','-B',str(rp/'ipv6-options-header-formal-continuous-v1/phase.py'),'--setup',str(e/'setup2'),'--plans',str(e/'plans1'),'--capture',str(e/(name+'-full')),'--out',str(e/name),'--phase',phase]
argv=['python3','-B',str(rp/'continuous-runtime-v3/capture.py'),'--root',str(root),'--out',str(e/(name+'-full'))]
for path in roots:argv+=['--input-root',str(path)]
for path in list(review['pins'])+[str(e/'initial-review-map.json'),str(root.parent/'SOURCE_SNAPSHOT.json'),str(e/'baseline1/run/why3.conf'),str(e/'baseline1/run/ipv6__ipv6.c/config/net_config.h')]:argv+=['--config',path]
if name=='native1':
 raw_root=Path(json.loads((root.parent/'SOURCE_SNAPSHOT.json').read_text())['raw_snapshot']).parent
 for rel in ['CycloneTCP/ipv6/ipv6.c','CycloneTCP/core/net_mem.c','Common/cpu_endian.c','Common/os_port_none.c','SOURCE_SNAPSHOT.json']:
  argv+=['--config',str(raw_root/rel)]
argv+=['--',*command]
def write(p,value):
 with p.open('x') as out:json.dump(value,out,indent=2);out.write('\n');out.flush();os.fsync(out.fileno())
write(e/(name+'-plan.json'),{'argv':argv,'cwd':str(root),'review_map_sha256':h(e/'initial-review-map.json')})
state=rp.parents[3]/'codebase/continuous-dispatch-state/igmp.json';d=json.loads(state.read_text());d['phase']=name+'-active';d['progress']={'updated_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'note':'Fixed Hop/Dest capacity parsing '+name+' phase; fresh single-chunk helper and frame/model cuts retained.'};tmp=state.with_suffix('.next');tmp.write_text(json.dumps(d,indent=2)+'\n');os.replace(tmp,state)
with (e/(name+'-wrapper.log')).open('xb') as f:rc=subprocess.run(argv,cwd=root,stdout=f,stderr=subprocess.STDOUT).returncode;f.flush();os.fsync(f.fileno())
write(e/(name+'-status.json'),{'exit':rc});os.sync();assert rc==0,(name,rc);assert json.loads((e/(name+'-full/freeze.json')).read_text())['unchanged'];print(name,'closed unchanged',flush=True)
