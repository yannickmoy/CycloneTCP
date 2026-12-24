#!/usr/bin/env python3
"""Validate the bounded screen and separately reviewed follow-up evidence."""
import collections,csv,hashlib,json,pathlib,sys,time
ROOT=pathlib.Path(__file__).resolve().parents[3]
HERE=ROOT/'proof/frama-c/codebase'
sys.path.insert(0,str(HERE));import checkpoints
sys.path.insert(0,str(HERE.parent));import proof_policy
SCREEN=ROOT.parent/'.proof-tools/shared-blockers-r2-workspace/CycloneTCP/proof/frama-c/codebase/out-shared-blockers-r2-screen'

def checked(folder,selection=None):
 s=json.loads((folder/'summary.json').read_text())
 assert s['run_inputs_sha256']==checkpoints.digest(folder/'run-inputs.json'),folder
 recorded={}
 for p in (folder/'checkpoints').glob('*.json'):
  x=json.loads(p.read_text());assert x['manifest_sha256']==s['run_inputs_sha256']
  for name,h in x['evidence_sha256'].items():assert checkpoints.digest(folder/name)==h,(folder,name)
  recorded.update(x['results'])
 assert recorded==s['results']
 assert len(recorded)==s['selected_count'] and all(x['status']!='not_attempted' for x in recorded.values())
 if selection:assert set(recorded)==set(selection)
 return s

def screen_record():
 selection=json.loads((HERE/'shared-blockers-r2-selection.json').read_text());s=checked(SCREEN,selection)
 original={x['identity']:x for x in json.loads((HERE/'blocked-investigation-index.json').read_text())['items']}
 families=json.loads((HERE/'blocked-callback-families.json').read_text())['families']
 overrides={(x['file'],x['name']):x for x in json.loads((HERE/'shared-blockers-r2-overrides.json').read_text())}
 rows=[]
 for identity,r in s['results'].items():
  eva=r.get('eva',{}).get(r['name'],{});combined=r.get('context_proof',{})
  old=original[identity]; cats=[f for f,ids in families.items() if identity in ids]
  if cats: next_step='Resolve the actual '+', '.join(cats)+' targets and verify their effects, or retain an explicitly conditional external contract.'
  elif overrides.get((r['file'],r['name']),{}).get('model')=='Typed+raw':next_step='Inspect the union/bitfield accesses; Typed+raw exported goals but does not discharge union soundness hypotheses. Isolate a byte-based helper or test a fixed Region implementation.'
  elif 'String' in r['name'] or 'Parse' in r['name'] or 'Format' in r['name']:next_step='Construct initialized bounded inputs, inspect reached/error paths, and add original-input, cursor, initialized-prefix and loop-frame invariants.'
  else:next_step='Inspect the first reachable Eva failure, propagate validity/initialization and verify actual callee frames before spending more SMT time.'
  if old.get('missing_helpers'):next_step+=' Check callee closure after linking the real shared helper bodies.'
  combined_note=None
  if eva.get('status')!='completed' and combined.get('status') in ['tool_error','invalid_report']:
   combined_note='Frozen diagnostic runner tried WP after incomplete Eva output; treat as failed upstream Eva, not a new Frama-C bug or proof result. Repaired in production runner.'
  rows.append(dict(identity=identity,file=r['file'],function=r['name'],original_warnings=old['warnings'],callback_families=cats,missing_helpers=old['missing_helpers'],independent_status=r['status'],independent_warnings=r.get('warnings',[]),independent_goal_counts=r.get('goals'),unproved_goals=r.get('unproved_goals',[]),eva_status=eva.get('status'),eva_property_counts=eva.get('target_status_counts',{}),eva_unproved_properties=eva.get('unproved_target_properties',[]),combined_status=combined.get('status'),combined_note=combined_note,model=overrides.get((r['file'],r['name']),{}).get('model','default'),evidence_directory=str(SCREEN/r['file'].replace('/','__')/r['name']),next_step=next_step,reviewed=False))
 bitfield=[x for x in rows if x['model']=='Typed+raw']
 result={'scope':'All 575 remaining original blocked functions received a bounded diagnostic attempt. No raw screen outcome is accepted as proof. Qed-only; Eva 5 s, independent/combined WP 12 s. Fields preserve timeouts and model soundness warnings.', 'functions':len(rows),'summary_sha256':checkpoints.digest(SCREEN/'summary.json'),'run_inputs_sha256':s['run_inputs_sha256'],'evidence_directory':str(SCREEN),'status_counts':s['status_counts'],'eva_status_counts':dict(collections.Counter(x['eva_status'] for x in rows)),'combined_status_counts':dict(collections.Counter(x['combined_status'] for x in rows)),'bitfield_comparison':{'functions':len(bitfield),'status_counts':dict(collections.Counter(x['independent_status'] for x in bitfield)),'warning_counts':dict(collections.Counter(w for x in bitfield for w in x['independent_warnings'])),'accepted':0},'items':rows}
 checkpoints.atomic_json(HERE/'shared-blockers-r2-diagnostics.json',result)
 print('Validated diagnostic records:',len(rows))
 return result

def review(folder,selection,category):
 s=checked(folder,selection);accepted={}
 for identity,r in s['results'].items():
  c=r.get('context_proof',{});conditional=bool(r.get('assumed_external_contracts'))
  if c.get('status') not in ['context_proved','external_model_context_conditional']:continue
  assert c['target_properties']>0 and not c['unproved_target_properties'] and not c.get('unproved_goals') and not c.get('warnings'),identity
  assert all(p['status']=='Valid' for p in c.get('wrapper_call_preconditions',[])),identity
  f=folder/r['file'].replace('/','__')/r['name'];eva=r['eva'][r['name']]
  assert eva['status']=='completed';assert proof_policy.scan_log(f/'eva'/r['name']/'proof.log',name=r['name'])[1],identity
  independent=r['status'] in ['proved','external_model_conditional']
  stage=('reviewed_conditional_' if conditional else 'reviewed_')+('independent_and_context' if independent else 'context')
  accepted[identity]={'stage':stage,'category':category,'result':r,'evidence_directory':str(f),'run_summary_sha256':checkpoints.digest(folder/'summary.json'),'run_inputs_sha256':s['run_inputs_sha256']}
 return accepted


def collect_final():
 original={x['identity'] for x in json.loads((HERE/'blocked-investigation-index.json').read_text())['items']}
 selected=set(json.loads((HERE/'shared-blockers-r2-selection.json').read_text()))
 reviewed=review(HERE/'out-shared-blockers-r2/irq-final',json.loads((HERE/'shared-blockers-r2-irq-selection.json').read_text()),'assumed_external_interrupt_callback')
 assert len(reviewed)==144
 pilots=review(HERE/'out-shared-blockers-r2/final-pilots',json.loads((HERE/'shared-blockers-r2-final-selection.json').read_text()),'pilot')
 assert set(pilots)=={'core/socket.c:socketBind:1','drivers/mac/stm32f4xx_eth_driver.c:stm32f4xxEthReadPhyReg:1','drivers/mac/at32f4xx_eth_driver.c:at32f4xxEthReadPhyReg:1'}|{'drivers/switch/ksz8563_driver.c:'+n+':1' for n in ['ksz8563WriteSwitchReg8','ksz8563ReadSwitchReg8','ksz8563WriteSwitchReg16','ksz8563WriteSwitchReg32']}
 for k,v in pilots.items():v['category']='ordinary_socket_bind' if 'socketBind' in k else 'actual_phy_body_assumed_mmio' if 'ReadPhyReg' in k else 'assumed_spi_callback_model'
 reviewed.update(pilots)
 parsers=review(HERE/'out-shared-blockers-r2/parsers-final',json.loads((HERE/'shared-blockers-r2-parser-selection.json').read_text()),'ordinary_byte_parser_context')
 assert len(parsers)==2
 reviewed.update(parsers)
 ipv6_folder=HERE/'out-shared-blockers-r2/ipv6-final'
 ipv6=None
 if (ipv6_folder/'summary.json').exists():
  ipv6=checked(ipv6_folder)
  ipv6_accept=review(ipv6_folder,list(ipv6['results']),'ordinary_ipv6_parser_context');reviewed.update(ipv6_accept)
 for identity,entry in reviewed.items():entry['originally_blocked']=identity in original
 queue_path=HERE/'eva-first-investigation-queue.json';queue=json.loads(queue_path.read_text())
 previous={x['identity'] for x in queue['items'] if x.get('reviewed') and x.get('review_record')!='shared-blockers-r2-results.json'}
 pending=selected-reviewed.keys()
 diagnostics=json.loads((HERE/'shared-blockers-r2-diagnostics.json').read_text())
 for row in diagnostics['items']:
  identity=row['identity'];row['reviewed']=identity in reviewed
  if identity in reviewed:row['reviewed_stage']=reviewed[identity]['stage']
 diagnostics['reviewed_from_selection']=len(selected & reviewed.keys());diagnostics['remaining_from_selection']=len(pending)
 checkpoints.atomic_json(HERE/'shared-blockers-r2-diagnostics.json',diagnostics)
 counts=collections.Counter()
 for row in diagnostics['items']:
  if row['identity'] in pending:counts.update(row['callback_families'])
 record={'scope':'Source-bound review of shared-blocker follow-up. Diagnostic screen is never accepted automatically. External-model successes remain conditional and entry contexts do not cover every contract-allowed heap.',
  'original_blocked':595,'remaining_at_start':575,'diagnostic_attempts':575,'new_reviewed':len(reviewed),'new_reviewed_from_original_blocked':len(selected & reviewed.keys()),'remaining_from_original_blocked':len(pending),
  'reviewed_stage_counts':dict(collections.Counter(x['stage'] for x in reviewed.values())),'reviewed_category_counts':dict(collections.Counter(x['category'] for x in reviewed.values())),
  'remaining_callback_families_overlapping':dict(counts),'diagnostics_record':'shared-blockers-r2-diagnostics.json','diagnostics_sha256':checkpoints.digest(HERE/'shared-blockers-r2-diagnostics.json'),
  'reviewed':reviewed,'remaining_selected_identities':sorted(pending),
  'unresolved_pilots':{k:v for k,v in json.loads((HERE/'out-shared-blockers-r2/final-pilots/summary.json').read_text())['results'].items() if k not in reviewed},
  'ipv6_final':ipv6['results'] if ipv6 else None,
  'runtime_fix':{'sites':23,'driver_units':20,'patch':'spi-byte-shift-fix.patch','patch_sha256':checkpoints.digest(HERE/'spi-byte-shift-fix.patch'),'regression':json.loads((HERE/'out-shared-blockers-r2/spi-shift-regression/results.json').read_text()),'profile_results':json.loads((HERE/'out-shared-blockers-r2/spi-profiles/results.json').read_text())},
  'validation':{'policy_tests':26,'baseline_tests':19,'checkpoint_tests':7,'codebase_tests':8},
  'new_frama_c_issue':'../bugs/wp-calls-normalization/README.md'}
 destination=HERE/'shared-blockers-r2-results.json';checkpoints.atomic_json(destination,record);h=checkpoints.digest(destination)
 for item in queue['items']:
  identity=item['identity']
  if identity in reviewed and identity not in previous:
   x=reviewed[identity];item.update(stage=x['stage'],reviewed=True,review_record=destination.name,review_record_sha256=h,followup_independent_status=x['result']['status'],followup_combined_status=x['result']['context_proof']['status'])
 queue['stage_counts']=dict(collections.Counter(x['stage'] for x in queue['items']));queue['updated_unix']=time.time();checkpoints.atomic_json(queue_path,queue)
 print(json.dumps({k:v for k,v in record.items() if k in ['new_reviewed','new_reviewed_from_original_blocked','remaining_from_original_blocked','reviewed_stage_counts','remaining_callback_families_overlapping']}))
 print('Queue',queue['stage_counts'])
 return record

if __name__=='__main__':
 screen_record()
 collect_final()
