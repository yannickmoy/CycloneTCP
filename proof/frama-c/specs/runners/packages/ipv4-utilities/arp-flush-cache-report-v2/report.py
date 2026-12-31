"""Read-only final cache evidence aggregation; no mixed-snapshot goal union."""
from pathlib import Path
import argparse,collections,hashlib,json,re
def load(p):return json.loads(Path(p).read_text())
def h(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
p=argparse.ArgumentParser();p.add_argument('--evidence',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();e=a.evidence.resolve();assert not a.out.exists()
v=load(e/'validation02/result.json');old=load(e/'validation01/result.json');n=load(e/'native-audit01/result.json');selection=load(e/'selection-audit01/result.json')
assert len(v['stages'])==59 and len(old['stages'])==56 and n['commands']==140 and len(n['controls'])==24
added=set(v['stages'])-set(old['stages']);assert added=={'wp-osAllocMem','wp-memPoolAlloc','wp-netBufferAlloc'} and not set(old['stages'])-set(v['stages'])
wps={k:x['wp']for k,x in v['stages'].items()if'wp'in x};assert len(wps)==28
complete={k:w for k,w in wps.items()if w['completed']}
empty={k:w for k,w in wps.items()if not w['completed']and w['report_present']and w['parse_error']is None and v['stages'][k]['status']['returncode']==0 and v['stages'][k]['status']['timeout']is False and load(e/'formal02'/k/'report.json')==[]}
incomplete={k:w for k,w in wps.items()if not w['completed']and k not in empty}
consumption=load(e/'consumption02/consumption.json');before=load(e/'formal-full02/inputs-before.json');assert before==load(e/'formal-full02/inputs-after.json');resolved={str(Path(p).resolve()):d for p,d in before.items()};coverage=[]
for group,dependencies in consumption['dependencies'].items():
 for path,digest in dependencies.items():
  exact=before.get(path)==digest;content=resolved.get(str(Path(path).resolve()))==digest;assert exact or content;assert h(path)==digest
  coverage.append({'group':group,'path':path,'resolved':str(Path(path).resolve()),'sha256':digest,'exact_path_captured':exact,'resolved_content_captured':content})
initial_view=load(e/'consumption01/consumption.json');assert initial_view['source_inputs']==consumption['source_inputs']
assert len(initial_view['sources'])==len(consumption['sources'])==5
for first,last in zip(initial_view['sources'],consumption['sources']):
 assert first.replace('/prepared01/','/prepared02/')==last and Path(first).read_bytes()==Path(last).read_bytes()
for name in ['state-helper.acsl.in','queue-helper.acsl.in']:
 first=Path(load(Path(initial_view['view'])/'reference-addition.json')['template']).parent/name
 last=Path(load(Path(consumption['view'])/'reference-addition.json')['template']).parent/name
 assert first.read_bytes()==last.read_bytes()
initial_sidecar=Path(initial_view['sidecar']).read_text();final_sidecar=Path(consumption['sidecar']).read_text()
assert 'osAcquireMutex'not in initial_sidecar and 'osReleaseMutex'not in initial_sidecar
assert 'osAcquireMutex' in final_sidecar and 'osReleaseMutex'in final_sidecar
mutex_resolution=load(Path(consumption['view'])/'mutex-resolution.json');tail='\n'
for item in mutex_resolution['contracts']:
 name=item['site']['function'];raw=item['raw_contract'];assert raw==r'/*@ terminates \true; exits \false; assigns \nothing; */'
 tail+='function '+name+':\n  contract:\n'+raw[3:-2]+'\n\n'
assert final_sidecar==initial_sidecar+tail
base=(Path(__file__).parent/'SOURCE_SCOPE.md').read_text();assert 'PENDING'not in base
base+=f'\nFinal schedule census: {len(complete)} completed nonempty WP, {len(empty)} successful empty diagnostics, {len(incomplete)} incomplete/failed. Goals across schedules/snapshots are not a disjoint inventory or certificate.\n\n'
comparison={}
for name,w in wps.items():
 s=v['stages'][name];base+=f"{name}: passed/total={w.get('passed')}/{w.get('total')}, RTE={w.get('rte_passed')}/{w.get('rte_total')}, completed={w['completed']}, rc={s['status']['returncode']}, timeout={s['status']['timeout']}, exported={w['report_present']}, log SHA={s['status']['log_sha256']}.\n\n"
 ow=old['stages'].get(name,{}).get('wp');item={'initial_present':ow is not None,'final_completed':w['completed'],'final_log':s['status']['log_sha256'],'aggregate_allowed':False}
 if ow:
  item.update({'initial_completed':ow['completed'],'initial_log':old['stages'][name]['status']['log_sha256']})
  if ow['completed']and w['completed']:
   key=lambda g:(g['goal'],g.get('behavior',''),g['function'],g['property']);first={key(g):g for g in ow['goals']};last={key(g):g for g in w['goals']}
   item.update({'initial_only_keys':sorted(first.keys()-last.keys()),'final_only_keys':sorted(last.keys()-first.keys()),'shared_key_outcome_changes':[{'key':k,'initial_passed':first[k]['passed'],'final_passed':last[k]['passed']}for k in sorted(first.keys()&last.keys())if first[k]['passed']!=last[k]['passed']]})
 comparison[name]=item
finite={}
for name,s in v['stages'].items():
 if s['kind']not in ['finite-eva-from','finite-original-body-eva-from']:continue
 finite[name]={'from_rows':s.get('from_rows',[]),'from_scope':s.get('from_scope'),'cuts':s.get('csv_unresolved_cuts',[]),'negative_controls':{fn:q for fn,q in s.get('negative_controls',{}).items()if q['selected_entry']},'end_blocks':s['log']['target_end_blocks']}
 rows=finite[name]['from_rows'];counts={fn:dict(collections.Counter(r[5]for r in rows if r[3]==fn))for fn in sorted({r[3]for r in rows})}
 base+=name+' finite From: '+repr(counts)+'; unresolved cuts='+str(s.get('from_scope',{}).get('pruning_or_unknown_cuts'))+'.\n\n'
 for fn,q in finite[name]['negative_controls'].items():base+=f"{fn}: exact false alarm={q['named_alarm_observed']}, own nonbottom target exit={q['recognized_nonbottom_exit']}, cuts={q['earlier_or_parallel_requirement_or_runtime_cut']}, effective_invalid={q['effective_invalid']}.\n\n"
assert len(finite)==27
for c in n['controls']:
 first=c['first_target_or_fixture_frame'];assert first['sha256']==h(first['source']);mode=c['mode']
 expected={1:'UBSan: member access within null pointer',2:'heap-buffer-overflow',3:'SEGV',4:'heap-use-after-free',5:'heap-use-after-free',6:'UBSan: index 2 out of bounds',7:'bad-free'}
 if mode in expected:assert c['category'].startswith(expected[mode]),c
 else:assert c['category']=='deliberately-false-observer-assertion'
 if mode in [2,4]:assert first['source'].endswith('/ipv4/arp_cache.c')and 'entry->state == ARP_STATE_PERMANENT'in first['source_line']
 if mode in [2,4]:
  assert c['reported_accesses'][0]['operation']=='READ' and c['reported_accesses'][0]['width']==4
  assert any(r['allocation_bytes']==(1 if mode==2 else 7720) and any(g['start_offset']==1480 and g['end_offset_exclusive']==1484 for g in r['access_geometry']) for r in c['allocation_geometry'])
 if mode==3:assert first['source'].endswith('/ipv4/arp_cache.c')and 'entry->queueSize = 0;'in first['source_line']
 if mode==5:assert first['source'].endswith('/core/net_mem.c')
 if mode==5:
  assert c['reported_accesses'][0]['operation']=='READ' and c['reported_accesses'][0]['width']==4
  assert any(r['allocation_bytes']==1536 and any(g['start_offset']==0 and g['end_offset_exclusive']==4 for g in r['access_geometry']) for r in c['allocation_geometry'])
 if mode==6:assert first['source'].endswith('/ipv4/arp_cache.c')and 'entry->queue[i].buffer'in first['source_line']
 base+=f"Native {c['name']}: {c['category']}; first source {first['source']}:{first['line']}; reported accesses={c['reported_accesses']}; allocation geometry={c['allocation_geometry']}.\n\n"
inputs=['validation02/result.json','validation01/result.json','native-audit01/result.json','formal-full02/inputs-before.json','formal-full02/inputs-after.json','consumption02/consumption.json','consumption01/consumption.json','selection-audit01/result.json']
a.out.mkdir(parents=True);(a.out/'SCOPE.md').write_text(base)
(a.out/'result.json').write_text(json.dumps({'complete_nonempty_wp':len(complete),'empty_wp':len(empty),'incomplete_wp':len(incomplete),'finite_contexts':finite,'initial_final_comparison':comparison,'added_final_schedules':sorted(added),'overlap_pairs':v['overlaps'],'dependency_capture_coverage':coverage,'selection_omission_audit':selection,'native_attribution_verified':len(n['controls']),'native_formal_revision_scope':'Native140 executed against initial candidate01 annotations and unchanged production bodies. Final candidate02 adds canonical noRTOS mutex clauses only; final input/consumption identity does not execute or prove those clauses natively.','scope_sha256':h(a.out/'SCOPE.md'),'inputs':{str(e/x):h(e/x)for x in inputs},'reviewed':False,'accepted':False,'certified':False},indent=2)+'\n')
print(json.dumps({'complete':len(complete),'empty':len(empty),'incomplete':len(incomplete),'dependencies':len(coverage),'native_controls':len(n['controls']),'finite_contexts':len(finite)}))
