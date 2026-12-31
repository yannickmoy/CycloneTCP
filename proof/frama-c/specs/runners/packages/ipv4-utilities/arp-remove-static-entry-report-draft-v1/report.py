"""Read-only aggregation of independently validated exports; no proof promotion."""
from pathlib import Path
import argparse,collections,hashlib,json,os,re

def h(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def load(p):return json.loads(Path(p).read_text())
def save(p,x):
 with p.open('x')as f:json.dump(x,f,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
def main():
 p=argparse.ArgumentParser()
 for n in ['validation','native_audit','native_map','consumption','selection','initial','scope','out']:p.add_argument('--'+n.replace('_','-'),type=Path,required=True)
 a=p.parse_args();assert not a.out.exists();a.out.mkdir(parents=True)
 v=load(a.validation);n=load(a.native_audit);c=load(a.consumption);selection=load(a.selection)
 assert len(v['stages'])==48 and n['commands']==120 and len(n['positive'])==4 and len(n['controls'])==20
 assert n['map_sha256']==h(a.native_map)
 assert c['primary_functions']==['arpRemoveStaticEntry'] and c['requirement_replacement']['old_requirements'] and c['original_cwd']!=c['cwd']
 inputs={str(p):h(p)for p in [a.validation,a.native_audit,a.native_map,a.consumption,a.selection,a.initial,a.scope]}
 wp={};finite={};controls={};warnings={}
 for name,stage in v['stages'].items():
  warnings[name]={'warning_lines':stage['log']['warnings'],'error_lines':stage['log']['errors'],'source':'validation stage raw-log excerpts; all raw logs remain authoritative'}
  if 'wp'in stage:
   w=stage['wp'];wp[name]={k:w.get(k)for k in ['completed','passed','total','rte_passed','rte_total','report_present','sha256','announced','parse_error','diagnostic_only']};wp[name]['kind']=stage['kind'];wp[name]['status']=stage['status']
  if stage['kind']in ['finite-eva-from','finite-original-body-eva-from','finite-eva-wp']:
   finite[name]={'kind':stage['kind'],'status':stage['status'],'selected_status_counts':stage.get('selected_status_counts'),'from_rows':stage.get('from_rows'),'from_scope':stage.get('from_scope'),'unresolved_cuts':stage.get('csv_unresolved_cuts'),'target_end_blocks':stage['log']['target_end_blocks'],'loop_cut_lines':stage['log']['loop_cut_lines'],'runtime_cut_lines':stage['log']['runtime_cut_lines'],'scope':'Finite body/context observation; valid post/frame/From rows are qualified by every prerequisite, bottom or Unknown/pruned path. No universal helper/API closure.'}
  if stage.get('negative_controls') or stage.get('wp_negative_controls'):controls[name]={'eva':stage.get('negative_controls'),'wp':stage.get('wp_negative_controls'),'target_false':stage.get('target_false_control'),'target_binding':stage.get('target_control_binding')}
 selected_scope={k:wp[k]for k in ['wp-arpRemoveStaticEntry','wp-behavior-invalid','wp-behavior-no_delete','wp-behavior-deletion']}
 actual_labels={1:'undersized interface',2:'NULL context on ordinary path',3:'readonly first permanent match',4:'freed interface',5:'false permanent-retained assertion',6:'false clock-on-nondeletion assertion',7:'false NULL success assertion',8:'false dynamic duplicate skipped assertion',9:'false queue cleanup assertion',10:'false other-slot change assertion'}
 native_controls=[]
 for x in n['controls']:
  assert x['mode']in actual_labels
  first=x['first_target_or_fixture_frame'];assert first
  expected_source={1:('/ipv4/arp.c','netLock(interface->netContext);'),2:('/core/net.c','osAcquireMutex(&context->mutex);'),3:('/ipv4/arp_cache.c','entry->timestamp=osGetSystemTime();'),4:('/ipv4/arp.c','netLock(interface->netContext);')}
  if x['mode']in expected_source:
   suffix,token=expected_source[x['mode']];assert first['source'].endswith(suffix) and token in re.sub(r'\s+','',first['source_line']),('Unexpected first source fault',x['name'],first)
   if x['mode']==1:assert x['category']=='heap-buffer-overflow' and any(r['allocation_bytes']==1 for r in x['allocation_geometry'])
   if x['mode']==4:assert x['category']=='heap-use-after-free'
   if x['mode']==3:assert x['category']=='SEGV'
   if x['mode']==2:assert 'null pointer' in x['category']
  native_controls.append({**x,'fixture_scenario':actual_labels[x['mode']],'attribution_scope':'Exact actual category/first source line/access geometry remains distinct from scenario labels. No absent width, ownership theorem or ordinary-caller coverage inferred.'})
 counts={'stages':len(v['stages']),'completed_nonempty_wp':sum(w['completed']for w in wp.values()),'incomplete_or_empty_wp':sum(not w['completed']for w in wp.values()),'finite_eva':sum(x['kind']in ['finite-eva-from','finite-original-body-eva-from']for x in finite.values()),'negative_target_eva':sum(x['kind']=='negative-target-eva'for x in v['stages'].values()),'combined':sum(x['kind']=='finite-eva-wp'for x in finite.values()),'native_positive_runs':len(n['positive']),'native_cases_each':[x['total']for x in n['positive']],'native_controls':len(native_controls)}
 result={'identities':['ipv4/arp.c:arpRemoveStaticEntry:1'],'bindings':inputs,'counts':counts,'selected_scopes':selected_scope,'final_schedules':wp,'finite_contexts':finite,'false_controls':controls,'overlapping_goal_keys':v['overlaps'],'warnings_and_errors':warnings,'native_controls':native_controls,'native_attribution_verified':len(native_controls),'native_positive':n['positive'],'initial_evidence':{'path':str(a.initial),'sha256':h(a.initial),'scope':'Separate initial30-stage candidate; no counts or goals transferred to refined domain.'},'candidate_revision':'arp-remove-static-entry-v2','refinements':1,'requirement_change':c['requirement_replacement'],'ordinary_source_callers':[],'ordinary_caller_scope':'No direct ordinary source caller in the captured production census; constructed entries are not ordinary caller proof.','selection_omissions':{'path':str(a.selection),'sha256':h(a.selection),'generated_interfaces':len(selection['generated_interface_unit']['sites']),'omitted_hypothesis_names':sorted(selection['public_effective_contracts_for_omitted']),'retained_public_effective_contracts':selection['public_effective_contracts_for_omitted'],'scope':selection['omitted_hypothesis_qualification']},'general_functions_proved_independent':[],'general_functions_proved_combined':[],'general_functions_proved_union':[],'general_functions_proved_intersection':[],'scope':'Same final guarded-candidate source set; independent support/primary, selected behavior, actual-body finite From and combined results are separate. Open helper/model/ordinary-domain obligations prevent a general API certificate. Native is a captured compiler/ABI observation. No inherited old-source/helper proof, aggregate goal numerator, randomness or network-delivery claim.','reviewed':False,'accepted':False,'certified':False}
 save(a.out/'result.json',result)
 lines=['| Final scope | Passed/total | RTE passed/total | Completed nonempty export |','|---|---:|---:|---|']
 for name,w in wp.items():lines.append(f"| {name} | {w['passed']}/{w['total']} | {w['rte_passed']}/{w['rte_total']} | {w['completed']} |")
 text=a.scope.read_text()+'\n\n## Actual final evidence\n\n'+json.dumps(counts,indent=2)+'\n\n'+'\n'.join(lines)+'\n\n'
 text+='Initial candidate and refined candidate are separate result sets. Initial independent34/37, finite combined NULL16/16 and permanent-entry16/18 remain historical first-obstruction evidence; their overlapping goals are never added to refined results. The one bounded refinement changes requirements and behavior guarantees without changing executable bodies, helpers or public H.\n\n'
 text+='Final native uses the unchanged four-unit actual-body closure and one exact-type clock observer. Four178-case matrices and20controls are finite compiler/ABI observations. Queue canaries are live descriptor-sized storage rather than factory-created packets; no queue ownership theorem is inferred. No network backend provider is linked. Actual first faults and sanitizer geometry are independently source-bound in this report.\n\n'
 text+='Six of the12 baseline generated definition contracts are supplied by loaded actual cache C; six unselected IPv4/buffer definitions are omitted and their public header contracts explicitly listed. They are outside the selected direct RemoveStatic/helper graph, while unrelated loaded functions retain open dependencies. Exact strategy/portfolio, baseline entry and fresh context differences are in the selection audit.\n\n'
 text+='All seven property fields, literal continuations, duplicates, four-part goal keys, overlaps and incomplete exports are retained externally. No schedule sum is a certificate. Target false-post controls are checked against exact sidecar source lines and own-target non-bottom exits; earlier cuts prevent effectiveness. General domains, strong existing helper validity/separation, Typed initialization/model and public API/ordinary caller boundaries remain explicit.\n\n'
 text+=f"Report SHA256: {h(a.out/'result.json')}\n\nreviewed=false; accepted=false; certified=false.\n"
 (a.out/'SCOPE.md').write_text(text)
 print(json.dumps(counts))
if __name__=='__main__':main()
