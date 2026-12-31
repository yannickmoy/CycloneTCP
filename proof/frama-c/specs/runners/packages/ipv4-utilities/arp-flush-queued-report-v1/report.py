"""Source-bound, read-only final/initial comparison; never combine proof totals."""
from pathlib import Path
import argparse,collections,hashlib,json
p=argparse.ArgumentParser();p.add_argument('--evidence',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();e=a.evidence.resolve();assert not a.out.exists()
load=lambda p:json.loads(Path(p).read_text());h=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
v=load(e/'validation01/result.json');old=load(e/'validation-initial01/result.json');n=load(e/'native-audit01/result.json');selection=load(e/'selection-audit02/result.json')
assert len(v['stages'])==len(old['stages'])==49 and n['commands']==104 and len(n['controls'])==20
assert set(v['stages'])==set(old['stages'])
wps={k:x['wp']for k,x in v['stages'].items()if'wp'in x};assert len(wps)==19
complete={k:w for k,w in wps.items()if w['completed']}
empty={k:w for k,w in wps.items()if not w['completed']and w['report_present']and w['parse_error']is None and v['stages'][k]['status']['returncode']==0 and v['stages'][k]['status']['timeout']is False and load(e/'formal02'/k/'report.json')==[]}
incomplete={k:w for k,w in wps.items()if not w['completed']and k not in empty}
consumption=load(e/'consumption02/consumption.json');before=load(e/'formal-full02/inputs-before.json');assert before==load(e/'formal-full02/inputs-after.json')
portable=load(e/'portable-consumption01/consumption.json');assert portable['comparison_effective_contracts']==consumption['comparison_effective_contracts'] and portable['source_inputs']==consumption['source_inputs'];assert portable['sidecar_sha256']==consumption['sidecar_sha256'];assert h(e/'portable-prepared01/profile/config/net_config.h')==h(e/'prepared03/profile/config/net_config.h')
resolved={str(Path(p).resolve()):d for p,d in before.items()};coverage=[]
for group,dependencies in consumption['dependencies'].items():
 for path,digest in dependencies.items():
  exact=before.get(path)==digest;content=resolved.get(str(Path(path).resolve()))==digest;assert exact or content;assert h(path)==digest
  coverage.append({'group':group,'path':path,'resolved':str(Path(path).resolve()),'sha256':digest,'exact_path_captured':exact,'resolved_content_captured':content})
base=(Path(__file__).parent/'SOURCE_SCOPE.md').read_text();assert 'PENDING' not in base
base+='\nFinal schedule census: '+str(len(complete))+' completed nonempty WP, '+str(len(empty))+' successful empty diagnostics, '+str(len(incomplete))+' incomplete/failed. These schedules overlap and are not a certificate or disjoint total.\n\n'
comparison={}
for name,w in wps.items():
 s=v['stages'][name];base+=f"{name}: passed/total={w.get('passed')}/{w.get('total')}, RTE={w.get('rte_passed')}/{w.get('rte_total')}, completed={w['completed']}, rc={s['status']['returncode']}, timeout={s['status']['timeout']}, exported={w['report_present']}, log SHA={s['status']['log_sha256']}.\n\n"
 ow=old['stages'][name]['wp'];item={'initial_completed':ow['completed'],'final_completed':w['completed'],'initial_log':old['stages'][name]['status']['log_sha256'],'final_log':s['status']['log_sha256'],'aggregate_allowed':False}
 if ow['completed']and w['completed']:
  key=lambda g:(g['goal'],g.get('behavior',''),g['function'],g['property'])
  initial={key(g):g for g in ow['goals']};final={key(g):g for g in w['goals']}
  item.update({'initial_only_keys':sorted(initial.keys()-final.keys()),'final_only_keys':sorted(final.keys()-initial.keys()),'shared_key_outcome_changes':[{'key':k,'initial_passed':initial[k]['passed'],'final_passed':final[k]['passed']}for k in sorted(initial.keys()&final.keys())if initial[k]['passed']!=final[k]['passed']]})
 comparison[name]=item
finite={}
for name,s in v['stages'].items():
 if s['kind']not in ['finite-eva-from','finite-original-body-eva-from']:continue
 finite[name]={'from_rows':s.get('from_rows',[]),'from_scope':s.get('from_scope'),'cuts':s.get('csv_unresolved_cuts',[]),'negative_controls':{fn:q for fn,q in s.get('negative_controls',{}).items()if q['selected_entry']},'end_blocks':s['log']['target_end_blocks']}
 rows=finite[name]['from_rows'];counts={fn:dict(collections.Counter(r[5]for r in rows if r[3]==fn))for fn in sorted({r[3]for r in rows})}
 base+=name+' finite From: '+repr(counts)+'; unresolved cuts='+str(s.get('from_scope',{}).get('pruning_or_unknown_cuts'))+'.\n\n'
 for fn,q in finite[name]['negative_controls'].items():base+=f"{fn}: exact false alarm={q['named_alarm_observed']}, own nonbottom target exit={q['recognized_nonbottom_exit']}, cuts={q['earlier_or_parallel_requirement_or_runtime_cut']}, effective_invalid={q['effective_invalid']}.\n\n"
assert len(finite)==29
for c in n['controls']:
 first=c['first_target_or_fixture_frame'];assert first['sha256']==h(first['source']);mode=c['mode']
 if mode in [1,3]:assert c['category'].startswith('UBSan: member access within null pointer')and c['reported_accesses']==[]
 elif mode in [2,4,5,6]:
  width,extent,offset={2:(4,1,0),4:(4,1536,0),5:(4,192,184),6:(2,8,18)}[mode]
  assert c['category']==('heap-use-after-free'if mode in [4,5]else'heap-buffer-overflow')
  assert c['reported_accesses'][0]['operation']=='READ'and c['reported_accesses'][0]['width']==width
  assert any(r['allocation_bytes']==extent and any(g['start_offset']==offset and g['end_offset_exclusive']==offset+width for g in r['access_geometry'])for r in c['allocation_geometry'])
 else:assert c['category']=='deliberately-false-observer-assertion'
base+='Completed-export overlap pairs: '+str(len(v['overlaps']))+'. Actual preparation dependency coverage: '+str(len(coverage))+'. The initial/final comparison preserves each goal identity and solver outcome separately; no best-of union.\n'
inputs=['validation01/result.json','validation-initial01/result.json','native-audit01/result.json','formal-full02/inputs-before.json','formal-full02/inputs-after.json','consumption02/consumption.json','selection-audit02/result.json','portable-consumption01/consumption.json','portable-prepared01/parsed-comparison.json']
a.out.mkdir(parents=True);(a.out/'SCOPE.md').write_text(base)
(a.out/'result.json').write_text(json.dumps({'complete_nonempty_wp':len(complete),'empty_wp':len(empty),'incomplete_wp':len(incomplete),'finite_contexts':finite,'initial_final_comparison':comparison,'overlap_pairs':v['overlaps'],'dependency_capture_coverage':coverage,'selection_omission_audit':selection,'portable_binding':{'interfaces_equal':True,'source_inputs_equal':True,'concrete_sidecar_equal':True,'profile_bytes_equal':True,'scope':'Fresh zero-goal portable adapter, not a substantive proof/native replay; original final schedules retain historical paths.'},'native_attribution_verified':20,'scope_sha256':h(a.out/'SCOPE.md'),'inputs':{str(e/x):h(e/x)for x in inputs},'reviewed':False,'accepted':False,'certified':False},indent=2)+'\n')
print(json.dumps({'complete':len(complete),'empty':len(empty),'incomplete':len(incomplete),'dependencies':len(coverage),'native_controls':20,'finite_contexts':len(finite)}))
