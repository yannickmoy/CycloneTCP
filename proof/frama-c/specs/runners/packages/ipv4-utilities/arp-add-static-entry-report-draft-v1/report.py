"""Read-only aggregation of independently validated exports; no proof promotion."""
from pathlib import Path
import argparse,collections,hashlib,json,os,re

def h(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def load(p):return json.loads(Path(p).read_text())
def save(p,x):
 with p.open('x')as f:json.dump(x,f,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
def main():
 p=argparse.ArgumentParser()
 for n in ['validation','native_audit','native_map','consumption','selection','pilot_obstruction','scope','out']:p.add_argument('--'+n.replace('_','-'),type=Path,required=True)
 a=p.parse_args();assert not a.out.exists();a.out.mkdir(parents=True)
 v=load(a.validation);n=load(a.native_audit);c=load(a.consumption);selection=load(a.selection)
 assert len(v['stages'])==76 and n['commands']==222 and len(n['positive'])==4 and len(n['controls'])==26
 assert n['map_sha256']==h(a.native_map)
 assert c['primary_functions']==['arpAddStaticEntry'] and c['requirement_replacement']['old_requirements'] and c['original_cwd']!=c['cwd']
 inputs={str(p):h(p)for p in [a.validation,a.native_audit,a.native_map,a.consumption,a.selection,a.pilot_obstruction,a.scope]}
 wp={};finite={};controls={};warnings={}
 for name,stage in v['stages'].items():
  warnings[name]={'warning_lines':stage['log']['warnings'],'error_lines':stage['log']['errors'],'source':'validation stage raw-log excerpts; all raw logs remain authoritative'}
  if 'wp'in stage:
   w=stage['wp'];wp[name]={k:w.get(k)for k in ['completed','passed','total','rte_passed','rte_total','report_present','sha256','announced','parse_error','diagnostic_only']};wp[name]['kind']=stage['kind'];wp[name]['status']=stage['status']
  if stage['kind']in ['finite-eva-from','finite-original-body-eva-from','finite-eva-wp']:
   finite[name]={'kind':stage['kind'],'status':stage['status'],'selected_status_counts':stage.get('selected_status_counts'),'from_rows':stage.get('from_rows'),'from_scope':stage.get('from_scope'),'unresolved_cuts':stage.get('csv_unresolved_cuts'),'target_end_blocks':stage['log']['target_end_blocks'],'loop_cut_lines':stage['log']['loop_cut_lines'],'runtime_cut_lines':stage['log']['runtime_cut_lines'],'scope':'Finite body/context observation; valid post/frame/From rows are qualified by every prerequisite, bottom or Unknown/pruned path. No universal helper/API closure.'}
  if stage.get('negative_controls') or stage.get('wp_negative_controls'):controls[name]={'eva':stage.get('negative_controls'),'wp':stage.get('wp_negative_controls')}
 selected_scope={k:wp[k]for k in ['wp-arpAddStaticEntry','wp-behavior-invalid','wp-behavior-ordinary','wp-original-arpAddStaticEntry']}
 actual_labels={1:'undersized interface',2:'NULL context on ordinary path',3:'undersized MAC source',4:'readonly interface on first-free path',5:'freed interface',6:'freed MAC source',7:'direct excluded NIC callback',8:'reached excluded NIC callback',9:'false source-preservation assertion',10:'false no-free assertion',11:'false no-clock-on-cache-full assertion',12:'false nonpermanent-state assertion',13:'false NULL success assertion'}
 native_controls=[]
 for x in n['controls']:
  assert x['mode']in actual_labels
  first=x['first_target_or_fixture_frame'];assert first or x['mode']in [7,8]
  expected_source={1:('/ipv4/arp.c','netLock(interface->netContext);'),2:('/core/net.c','osAcquireMutex(&context->mutex);'),3:('/ipv4/arp.c','entry->macAddr=*macAddr;'),4:('/ipv4/arp_cache.c','osMemset(entry,0,sizeof(ArpCacheEntry));'),5:('/ipv4/arp.c','netLock(interface->netContext);'),6:('/ipv4/arp.c','entry->macAddr=*macAddr;')}
  if x['mode']in expected_source:
   suffix,token=expected_source[x['mode']];assert first['source'].endswith(suffix) and token in re.sub(r'\s+','',first['source_line']),('Unexpected first source fault',x['name'],first)
   if x['mode']in [1,3]:assert x['category']=='heap-buffer-overflow' and any(r['allocation_bytes']==1 for r in x['allocation_geometry'])
   if x['mode']in [5,6]:assert x['category']=='heap-use-after-free'
   if x['mode']==6:assert any(r['allocation_bytes']==6 for r in x['allocation_geometry'])
   if x['mode']==4:assert x['category']=='SEGV'
   if x['mode']==2:assert 'null pointer' in x['category']
  native_controls.append({**x,'fixture_scenario':actual_labels[x['mode']],'attribution_scope':'Scenario labels are distinguished from the exact observed category/first source frame/access geometry retained above. No absent read/write width, successful network delivery or general lifetime theorem is inferred.'})
 counts={'stages':len(v['stages']),'completed_nonempty_wp':sum(w['completed']for w in wp.values()),'incomplete_or_empty_wp':sum(not w['completed']for w in wp.values()),'finite_eva':sum(x['kind']in ['finite-eva-from','finite-original-body-eva-from']for x in finite.values()),'combined':sum(x['kind']=='finite-eva-wp'for x in finite.values()),'native_positive_runs':len(n['positive']),'native_cases_each':[x['total']for x in n['positive']],'native_controls':len(native_controls)}
 result={'identities':['ipv4/arp.c:arpAddStaticEntry:1'],'bindings':inputs,'counts':counts,'selected_scopes':selected_scope,'final_schedules':wp,'finite_contexts':finite,'false_controls':controls,'overlapping_goal_keys':v['overlaps'],'warnings_and_errors':warnings,'native_controls':native_controls,'native_attribution_verified':len(native_controls),'native_positive':n['positive'],'candidate_revision':'arp-add-static-entry-v2','refinements':1,'requirement_change':c['requirement_replacement'],'ordinary_source_callers':[],'ordinary_caller_scope':'No direct ordinary source caller in the captured production census; constructed entries are not ordinary caller proof.','selection_omissions':{'path':str(a.selection),'sha256':h(a.selection),'generated_interfaces':len(selection['generated_interface_unit']['sites']),'omitted_hypothesis_names':sorted(selection['public_effective_contracts_for_omitted']),'retained_public_effective_contracts':selection['public_effective_contracts_for_omitted'],'scope':selection['omitted_hypothesis_qualification']},'general_functions_proved_independent':[],'general_functions_proved_combined':[],'general_functions_proved_union':[],'general_functions_proved_intersection':[],'scope':'Same final guarded-candidate source set; independent support/primary, selected behavior, actual-body finite From and combined results are separate. Open helper/model/ordinary-domain obligations prevent a general API certificate. Native is a captured compiler/ABI observation. No inherited old-source/helper proof, aggregate goal numerator, randomness or network-delivery claim.','reviewed':False,'accepted':False,'certified':False}
 save(a.out/'result.json',result)
 lines=['| Final scope | Passed/total | RTE passed/total | Completed nonempty export |','|---|---:|---:|---|']
 for name,w in wp.items():lines.append(f"| {name} | {w['passed']}/{w['total']} | {w['rte_passed']}/{w['rte_total']} | {w['completed']} |")
 text=a.scope.read_text()+'\n\n## Actual final evidence\n\n'+json.dumps(counts,indent=2)+'\n\n'+'\n'.join(lines)+'\n\n'
 text+='Initial pilot remains separate: the original three C-only requirements prune legitimate NULL-MAC unused-context/readonly-interface paths. Final candidate2 widens exactly those guards; full ordinary safety, callee frames/ownership and callback rereads remain open. No result from the old domain is counted as a proof of the widened domain.\n\n'
 text+='Native fixture1 never ran: its code-generation warning was preserved. Fixture2 used initialized native MAC poison and a complete readonly mapping, but its queued-STALE eviction oracle was corrected by source review before program execution. Fixture3 uses STALE only for empty eviction and INCOMPLETE for queued eviction, matching actual Flush behavior. The final header/strict preparation reran20 fixture commands and reused160 exact unchanged source commands, with original logs/current hashes retained. Actual native execution uses the final fixture; old runtime outcomes do not exist.\n\n'
 text+='The baseline declaration-only unit has12 source-bound interfaces. Eleven definition contracts are supplied by loaded actual C. The unselected ipv4AddrToString definition declaration is omitted; its unchanged public header clauses are retained explicitly, outside the measured selected direct call closure. Indirect callback closure remains open. Strategies/entry/saved-state and portfolio differences are in the exact selection audit.\n\n'
 text+='All seven property fields, literal continuations, duplicates, four-part goal keys, overlaps and incomplete exports are retained externally. No schedule sums produce a certificate. Raw native categories, source lines/hashes, access widths when printed and allocation geometry are in the native audit. Candidate source-preservation is not assumed for typed aliases into a selected/cleared cache slot. This source behavior is a qualification, not an asserted necessary production fix without an API alias guarantee.\n\n'
 text+=f"Report SHA256: {h(a.out/'result.json')}\n\nreviewed=false; accepted=false; certified=false.\n"
 (a.out/'SCOPE.md').write_text(text)
 print(json.dumps(counts))
if __name__=='__main__':main()
