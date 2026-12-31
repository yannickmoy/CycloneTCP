"""Fresh reserved-pool dedup and source-bound claim; mutates only this lane state."""
from pathlib import Path
import argparse,datetime,hashlib,json,os
p=argparse.ArgumentParser();p.add_argument('--main',type=Path,required=True);p.add_argument('--evidence',type=Path,required=True);p.add_argument('--predecessor',type=Path,required=True);a=p.parse_args();main=a.main.resolve();e=a.evidence.resolve();root=e/'snapshot01/project/CycloneTCP';code=main/'proof/frama-c/codebase';identities=['ipv4/arp.c:arpRemoveStaticEntry:1']
def load(path):return json.loads(Path(path).read_text())
def h(path):return hashlib.sha256(Path(path).read_bytes()).hexdigest()
def save(path,data):
 with path.open('x')as f:json.dump(data,f,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
assert not(e/'ACTIVATION01.json').exists();ready=load(e/'snapshot01/READY.json');assert ready['stable'] and Path(ready['project_root'])==root
pred=load(a.predecessor/'SEAL.json');assert h(a.predecessor/'result.json')==pred['result_sha256'] and h(a.predecessor/'HANDOFF.md')==pred['handoff_sha256'];post=load(a.predecessor/'POSTSEAL.json');assert post['seal_sha256']==h(a.predecessor/'SEAL.json')
dispatch=load(code/'continuous-dispatch-20261230.json');lane=dispatch['lanes']['sntp'];assert all(x in lane['reserved_identities']for x in identities);queue=load(code/'eva-first-investigation-queue.json');items=[x for x in queue['items']if x['identity']in identities];assert len(items)==1 and all(not x.get('accepted')and not x.get('reviewed')for x in items);history=load(code/'investigations/index.json');matches=[x for x in history['packages']if set(identities)&set(x['identities'])];assert not matches,('Already registered primary; refresh dispatch and choose another',matches)
states={}
for path in(code/'continuous-dispatch-state').glob('*.json'):
 state=load(path);states[str(path)]={'sha256':h(path),'active_pool':state.get('active_pool',[])}
 if path.name!='sntp.json':assert not set(identities)&set(state.get('active_pool',[])),'Cross-lane primary conflict'
statepath=code/'continuous-dispatch-state/sntp.json';state=load(statepath);assert state['active_pool']==['ipv4/arp.c:arpAddStaticEntry:1']
# Recheck actual production source plus installed private frontend/catalog binding,
# without equating unrelated changing registry/history metadata with proof inputs.
before=load(e/'snapshot01/inputs-before.json');source_bindings={}
for path,digest in before.items():
 q=Path(path);rel=q.relative_to(main.parent)
 production=q.suffix in ['.c','.h'] and 'proof' not in rel.parts and 'fixes' not in rel.parts
 critical=str(rel)in ['CycloneTCP/proof/frama-c/specs/tools/runtime_inputs.py','CycloneTCP/proof/frama-c/specs/tools/import_contracts.py','CycloneTCP/proof/frama-c/specs/contracts/catalog.json']
 if production or critical:
  assert h(q)==digest==h(root.parent/rel),('Snapshot stale; preserve it and create a fresh source copy',path);source_bindings[path]=digest
now=datetime.datetime.now(datetime.timezone.utc).isoformat();record={'identities':identities,'time_utc':now,'predecessor':{'publication':str(a.predecessor),'result_sha256':pred['result_sha256'],'handoff_sha256':pred['handoff_sha256'],'seal_sha256':h(a.predecessor/'SEAL.json')},'dispatch':{'path':str(code/'continuous-dispatch-20261230.json'),'sha256':h(code/'continuous-dispatch-20261230.json')},'queue':{'sha256':h(code/'eva-first-investigation-queue.json'),'items':items},'registered_history':matches,'index_sha256':h(code/'investigations/index.json'),'cross_lane_states':states,'current_main_source_recheck':source_bindings,'scope':'Reserved static-entry removal investigation after source-bound Add/Find/State diagnostics; prior helper results are not API closure. No shared source/catalog/central queue mutation.','reviewed':False,'accepted':False,'certified':False}
save(e/'ACTIVATION01.json',record)
entry={'identities':['ipv4/arp.c:arpAddStaticEntry:1'],'result':str(a.predecessor/'result.json'),'result_sha256':pred['result_sha256'],'handoff':str(a.predecessor/'HANDOFF.md'),'handoff_sha256':pred['handoff_sha256'],'seal':str(a.predecessor/'SEAL.json'),'seal_sha256':h(a.predecessor/'SEAL.json'),'reviewed':False,'accepted':False,'certified':False};assert not any(x['result']==entry['result']for x in state['completed']);state['completed'].append(entry);state.update(active_pool=identities,phase='Fresh queue/history/source claim passed; original diagnostic baseline starting',evidence=str(e),updated_utc=now,next_pools=[['ipv4/arp.c:arpResolve:1'],['ipv4/arp.c:arpEnqueuePacket:1']],scope=record['scope'],activation={'path':str(e/'ACTIVATION01.json'),'sha256':h(e/'ACTIVATION01.json')},candidate=None,prepared_successor_snapshot=str(e/'snapshot01/READY.json'))
state['successor_order_note']='RemoveStatic, then Resolve, then Enqueue; dependencies and ordinary callers rechecked from fresh source without prior proof transfer.'
state['successor_baseline_source']=str(Path(__file__).resolve().parent.parent/'arp-remove-static-entry-baseline-v1/baseline.py')
for key in ['active_maps','current_map','current_map_sha256','latest_milestone','successor_source_plan','limitations_current','next_source_plans']:state.pop(key,None)
with statepath.open('w')as f:json.dump(state,f,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
print(json.dumps({'identities':identities,'activation_sha256':h(e/'ACTIVATION01.json'),'source_bindings':len(source_bindings)}))
