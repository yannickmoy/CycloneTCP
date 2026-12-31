"""Read-only primary-identity dedup; caller/helper mentions do not count as primaries."""
from pathlib import Path
import argparse,json,hashlib,datetime,os
p=argparse.ArgumentParser();p.add_argument('--identity',action='append',required=True);p.add_argument('--out',type=Path,required=True);p.add_argument('--enabled-trace',action='store_true');a=p.parse_args();main=Path('/home/moy/framac_by_llm_project/CycloneTCP');b=main/'proof/frama-c/codebase';historical=Path('/home/moy/framac-proof-evidence/worker-igmp/integration-audit-20261230/index01/integration-index.json');paths=[b/x for x in ['eva-first-investigation-queue.json','targets.json','parallel-investigation-leases.json','continuous-dispatch-20261230.json','investigations/index.json']]+[historical]+sorted((b/'continuous-dispatch-state').glob('*.json'));raw={str(x):x.read_bytes() for x in paths};docs={k:json.loads(v) for k,v in raw.items()};sha=lambda v:hashlib.sha256(v).hexdigest();reservation=docs[str(b/'continuous-dispatch-20261230.json')];queue=docs[str(b/'eva-first-investigation-queue.json')]['items'];targets=docs[str(b/'targets.json')];indexed=docs[str(b/'investigations/index.json')]['packages'];old=docs[str(historical)]['packages'];states={Path(k).stem:v for k,v in docs.items() if '/continuous-dispatch-state/' in k};rows=[]
for identity in a.identity:
 source,fn,occurrence=identity.rsplit(':',2);owners=[k for k,v in reservation['lanes'].items() if identity in v['reserved_identities']]
 assert owners==['igmp'],(identity,owners)
 q=[x for x in queue if x['identity']==identity];assert len(q)==1
 t=[x for x in targets if x.get('file')==source and x.get('name')==fn]
 indexed_hits=[x for x in indexed if identity in x.get('identities',[])]
 old_hits=[{'identities':x['identities'],'result':x['result']} for x in old if identity in x.get('identities',[])]
 completed=[{'lane':name,'row':x} for name,state in states.items() for x in state.get('completed',[]) if identity in x.get('identities',[])]
 conflicts=[{'lane':name,'active_pool':state.get('active_pool')} for name,state in states.items() if name!='igmp' and identity in state.get('active_pool',[])]
 exception=bool(a.enabled_trace and t and all(x.get('reviewed') and 'trace-disabled' in x.get('coverage_note','').lower() for x in t))
 reasons=[]
 if q[0].get('reviewed'):reasons.append('central queue reviewed')
 if any(x.get('reviewed') for x in t) and not exception:reasons.append('historical target reviewed without enabled-trace exception')
 if indexed_hits or old_hits or completed:reasons.append('completed or submitted primary identity exists')
 if conflicts:reasons.append('other current lane active')
 rows.append({'identity':identity,'queue_row':q[0],'target_rows':t,'reviewed_disabled_trace_exception':exception,'indexed_primaries':indexed_hits,'historical_primaries':old_hits,'current_completed':completed,'cross_lane_conflicts':conflicts,'reservation_owner':owners,'eligible':not reasons,'skip_reasons':reasons})
for k,v in raw.items():assert Path(k).read_bytes()==v,k
result={'when':datetime.datetime.now(datetime.timezone.utc).isoformat(),'identities':rows,'input_hashes':{k:sha(v) for k,v in raw.items()},'primary_only':True,'caller_helper_evidence_not_promoted':True,'reviewed':False,'accepted':False,'certified':False}
with a.out.open('x') as f:json.dump(result,f,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
print(json.dumps([{'identity':x['identity'],'eligible':x['eligible'],'skip_reasons':x['skip_reasons']} for x in rows],indent=2))
