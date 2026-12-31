"""Read-only explicit result/capture aggregation, with no acceptance promotion."""
from pathlib import Path
import argparse,json,hashlib,collections
p=argparse.ArgumentParser();p.add_argument('--evidence',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();e=a.evidence.resolve();assert not a.out.exists();load=lambda p:json.loads(Path(p).read_text());h=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest();v=load(e/'validation01/result.json');n=load(e/'native-audit01/result.json');assert len(v['stages'])==39 and n['commands']==88 and len(n['controls'])==20
wps={k:x['wp']for k,x in v['stages'].items()if'wp'in x};complete={k:w for k,w in wps.items()if w['completed']};empty={k:w for k,w in wps.items()if not w['completed']and w['report_present']and w['parse_error']is None and v['stages'][k]['status']['returncode']==0 and v['stages'][k]['status']['timeout']is False and load(e/'formal01'/k/'report.json')==[]};incomplete={k:w for k,w in wps.items()if not w['completed']and k not in empty}
consumption=load(e/'consumption01/consumption.json');before=load(e/'formal-full01/inputs-before.json');assert before==load(e/'formal-full01/inputs-after.json');resolved={str(Path(p).resolve()):d for p,d in before.items()};coverage=[]
for group,dependencies in consumption['dependencies'].items():
 for path,digest in dependencies.items():
  exact=before.get(path)==digest;content=resolved.get(str(Path(path).resolve()))==digest;assert exact or content;assert h(path)==digest;coverage.append({'group':group,'path':path,'resolved':str(Path(path).resolve()),'sha256':digest,'exact_path_captured':exact,'resolved_content_captured':content})
base=(Path(__file__).parent/'DRAFT_SCOPE.md').read_text();base+='\nAudited WP schedule census: '+str(len(complete))+' completed nonempty, '+str(len(empty))+' successful empty diagnostics, '+str(len(incomplete))+' incomplete/failed. These are schedules, not disjoint goal totals.\n\n'
for name,w in wps.items():
 s=v['stages'][name];base+=f"{name}: passed/total={w.get('passed')}/{w.get('total')}, RTE={w.get('rte_passed')}/{w.get('rte_total')}, completed={w['completed']}, rc={s['status']['returncode']}, timeout={s['status']['timeout']}, exported={w['report_present']}, log SHA={s['status']['log_sha256']}.\n\n"
finite={}
for name,s in v['stages'].items():
 if s['kind']not in ['finite-eva-from','finite-original-body-eva-from']:continue
 finite[name]={'from_rows':s.get('from_rows',[]),'from_scope':s.get('from_scope'),'cuts':s.get('csv_unresolved_cuts',[]),'negative_controls':{fn:q for fn,q in s.get('negative_controls',{}).items()if q['selected_entry']},'end_blocks':s['log']['target_end_blocks']};rows=finite[name]['from_rows'];counts={fn:dict(collections.Counter(r[5]for r in rows if r[3]==fn))for fn in sorted({r[3]for r in rows})};base+=name+' finite From: '+repr(counts)+'; unresolved cuts='+str(s.get('from_scope',{}).get('pruning_or_unknown_cuts'))+'.\n\n'
 for fn,q in finite[name]['negative_controls'].items():base+=f"{fn}: exact false alarm={q['named_alarm_observed']}, own nonbottom target exit={q['recognized_nonbottom_exit']}, cuts={q['earlier_or_parallel_requirement_or_runtime_cut']}, effective_invalid={q['effective_invalid']}.\n\n"
base+='Completed-export overlap pairs: '+str(len(v['overlaps']))+'. Missing reports remain incomparable. Actual preparation dependencies covered: '+str(len(coverage))+'.\n'
# Independently verify all measured control geometry before writing a report.
for c in n['controls']:
 mode=c['mode'];first=c['first_target_or_fixture_frame'];assert first['sha256']==h(first['source'])
 if mode in [1,2]:assert c['category'].startswith('UBSan: member access within null pointer')and c['reported_accesses']==[]and'message->type'in first['source_line']
 elif mode in [3,4,5,6]:
  category={3:'heap-buffer-overflow',4:'heap-buffer-overflow',5:'heap-use-after-free',6:'heap-use-after-free'}[mode];assert c['category']==category
  width,extent,offset={3:(2,7,6),4:(1,4,4),5:(1,8,0),6:(1,5,0)}[mode];assert c['reported_accesses'][0]['operation']=='READ'and c['reported_accesses'][0]['width']==width
  assert any(r['allocation_bytes']==extent and any(g['start_offset']==offset and g['end_offset_exclusive']==offset+width for g in r['access_geometry'])for r in c['allocation_geometry'])
  assert {3:'message->sequenceNumber',4:'message->parameter',5:'message->type',6:'message->type'}[mode]in first['source_line']
 else:assert c['category']=='deliberately-false-observer-assertion'
a.out.mkdir(parents=True);(a.out/'SCOPE.md').write_text(base);(a.out/'result.json').write_text(json.dumps({'complete_nonempty_wp':len(complete),'empty_wp':len(empty),'incomplete_wp':len(incomplete),'finite_contexts':finite,'overlap_pairs':v['overlaps'],'dependency_capture_coverage':coverage,'native_attribution_verified':20,'scope_sha256':h(a.out/'SCOPE.md'),'inputs':{str(e/x):h(e/x)for x in ['validation01/result.json','native-audit01/result.json','formal-full01/inputs-before.json','formal-full01/inputs-after.json','consumption01/consumption.json']},'reviewed':False,'accepted':False,'certified':False},indent=2)+'\n');print(json.dumps({'complete':len(complete),'empty':len(empty),'incomplete':len(incomplete),'dependencies':len(coverage),'native_controls':20}))
