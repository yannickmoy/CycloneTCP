"""Read-only aggregation of one final borrowed-slot Create source snapshot; no goal union."""
from pathlib import Path
import argparse,collections,hashlib,json
load=lambda p:json.loads(Path(p).read_text())
h=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
p=argparse.ArgumentParser();p.add_argument('--evidence',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();e=a.evidence.resolve();assert not a.out.exists()
v=load(e/'validation01/result.json');n=load(e/'native-audit01/result.json');selection=load(e/'selection-audit01/result.json');assert len(v['stages'])==69 and n['commands']==144 and len(n['controls'])==28
wps={k:x['wp']for k,x in v['stages'].items()if 'wp'in x};assert len(wps)==32
complete={k:w for k,w in wps.items()if w['completed']}
empty={k:w for k,w in wps.items()if not w['completed']and w['report_present']and w['parse_error']is None and v['stages'][k]['status']['returncode']==0 and v['stages'][k]['status']['timeout']is False and load(e/'formal01'/k/'report.json')==[]}
incomplete={k:w for k,w in wps.items()if not w['completed']and k not in empty}
c=load(e/'consumption01/consumption.json');before=load(e/'formal-full01/inputs-before.json');assert before==load(e/'formal-full01/inputs-after.json');resolved={str(Path(p).resolve()):d for p,d in before.items()};coverage=[]
for group,dependencies in c['dependencies'].items():
 for path,digest in dependencies.items():
  exact=before.get(path)==digest;content=resolved.get(str(Path(path).resolve()))==digest;assert exact or content;assert h(path)==digest
  coverage.append({'group':group,'path':path,'resolved':str(Path(path).resolve()),'sha256':digest,'exact_path_captured':exact,'resolved_content_captured':content})
canonical=load(e/'formal-readiness02/canonical-audit.json');target_callers=[r for r in canonical['ordinary_source_call_sites']if r['callee']=='arpCreateEntry'];assert {r['caller'] for r in target_callers}=={'arpAddStaticEntry','arpResolve'}
base=(Path(__file__).parent/'SOURCE_SCOPE.md').read_text();assert 'PENDING'not in base
base+=f'\nFinal schedule census: {len(complete)} completed nonempty WP, {len(empty)} successful empty diagnostics, {len(incomplete)} incomplete/failed. Goals across schedules are not disjoint or a certificate.\n\n'
for name,w in wps.items():
 s=v['stages'][name];base+=f"{name}: passed/total={w.get('passed')}/{w.get('total')}, RTE={w.get('rte_passed')}/{w.get('rte_total')}, completed={w['completed']}, rc={s['status']['returncode']}, timeout={s['status']['timeout']}, exported={w['report_present']}, log SHA={s['status']['log_sha256']}.\n\n"
finite={}
for name,s in v['stages'].items():
 if s['kind']not in ['finite-eva-from','finite-original-body-eva-from']:continue
 finite[name]={'from_rows':s.get('from_rows',[]),'from_scope':s.get('from_scope'),'cuts':s.get('csv_unresolved_cuts',[]),'negative_controls':{fn:q for fn,q in s.get('negative_controls',{}).items()if q['selected_entry']},'end_blocks':s['log']['target_end_blocks']}
 log=e/'formal01'/name/'proof.log';assert h(log)==s['status']['log_sha256'];dependency_blocks=[];active=None
 with log.open() as stream:
  for line in stream:
   if line.startswith('[from] Function arpCreateEntry:'):
    active=[line.rstrip('\n')];dependency_blocks.append(active)
   elif line.startswith('['):active=None
   elif active is not None:active.append(line.rstrip('\n'))
 finite[name]['computed_target_dependencies']={'log':str(log),'sha256':h(log),'blocks':dependency_blocks,'scope':'Literal actual-body From dependency blocks; absence explicit. Direct/indirect categories retained, not rewritten to match candidate. Finite dependency analysis does not prove full API/caller closure.'}
 for block in dependency_blocks:base+='Computed target dependencies ('+name+'):\n\n```text\n'+'\n'.join(block)+'\n```\n\n'
 rows=finite[name]['from_rows'];counts={fn:dict(collections.Counter(r[5]for r in rows if r[3]==fn))for fn in sorted({r[3]for r in rows})}
 base+=name+' finite From: '+repr(counts)+'; unresolved cuts='+str(s.get('from_scope',{}).get('pruning_or_unknown_cuts'))+'.\n\n'
 for fn,q in finite[name]['negative_controls'].items():base+=f"{fn}: exact false alarm={q['named_alarm_observed']}, own nonbottom target exit={q['recognized_nonbottom_exit']}, cuts={q['earlier_or_parallel_requirement_or_runtime_cut']}, effective_invalid={q['effective_invalid']}.\n\n"
assert len(finite)==33
for control in n['controls']:
 first=control['first_target_or_fixture_frame'];assert first['sha256']==h(first['source']);mode=control['mode']
 expected={1:'UBSan: member access within null pointer',2:'heap-buffer-overflow',3:'SEGV',4:'heap-use-after-free',5:'heap-use-after-free',6:'UBSan: index 2 out of bounds',7:'bad-free'}
 if mode in expected:assert control['category'].startswith(expected[mode]),control
 else:assert control['category']=='deliberately-false-observer-assertion'
 raw_control=e/'native01'/(control['name']+'.log');assert h(raw_control)==control['log_sha256'] and 'ACTUAL_CLOCK_PREFIX=1\n'in raw_control.read_text()
 if mode==1:assert first['source'].endswith('/ipv4/arp_cache.c')and 'entry = &interface->arpCache[i];'in first['source_line']
 if mode in [2,4]:
  assert first['source'].endswith('/ipv4/arp_cache.c')and 'entry->state == ARP_STATE_NONE'in first['source_line']
  assert control['reported_accesses'][0]['operation']=='READ'and control['reported_accesses'][0]['width']==4
  assert any(r['allocation_bytes']==(1 if mode==2 else 7720)and any(g['start_offset']==1480 and g['end_offset_exclusive']==1484 for g in r['access_geometry'])for r in control['allocation_geometry'])
 if mode==3:
  assert first['source'].endswith('/ipv4/arp_cache.c')and 'osMemset(entry, 0, sizeof(ArpCacheEntry));'in first['source_line'];assert control['reported_accesses']==[]
 if mode==5:
  assert first['source'].endswith('/core/net_mem.c');assert control['reported_accesses'][0]['operation']=='READ'and control['reported_accesses'][0]['width']==4
  assert any(r['allocation_bytes']==1536 and any(g['start_offset']==0 and g['end_offset_exclusive']==4 for g in r['access_geometry'])for r in control['allocation_geometry'])
 if mode==6:assert first['source'].endswith('/ipv4/arp_cache.c')and 'entry->queue[i].buffer'in first['source_line']
 base+=f"Native {control['name']}: {control['category']}; first source {first['source']}:{first['line']}; reported accesses={control['reported_accesses']}; allocation geometry={control['allocation_geometry']}.\n\n"
inputs=['validation01/result.json','native-audit01/result.json','formal-full01/inputs-before.json','formal-full01/inputs-after.json','consumption01/consumption.json','selection-audit01/result.json','formal-readiness02/canonical-audit.json']
a.out.mkdir(parents=True);(a.out/'SCOPE.md').write_text(base)
(a.out/'result.json').write_text(json.dumps({'complete_nonempty_wp':len(complete),'empty_wp':len(empty),'incomplete_wp':len(incomplete),'finite_contexts':finite,'overlap_pairs':v['overlaps'],'dependency_capture_coverage':coverage,'selection_omission_audit':selection,'ordinary_target_call_sites':target_callers,'ordinary_caller_scope':'Direct lexical target callers are AddStaticEntry and Resolve. ProcessReply is an affected State-helper consumer. Finite actual AddStatic contexts, full AddStatic WP and requirements-only multi-caller schedules remain distinct; imported helper, omitted statistics C contract, callback and network gaps preclude general caller closure.','native_attribution_verified':len(n['controls']),'native_formal_revision_scope':'Native and formal consume the same candidate01 annotation/source set; native closed before formal. Only readiness affected-caller selection was corrected before the analyzer: ProcessRequest removed because it calls none of the candidate functions. No target/helper clause or native fixture changed. Native candidate C/H is byte-identical to original; annotations are formal-only. Clock observer deliberately mutates the actual volatile counter after its first real sample and delegates every call, so this is not pure-observer identity.','scope_sha256':h(a.out/'SCOPE.md'),'inputs':{str(e/x):h(e/x)for x in inputs},'reviewed':False,'accepted':False,'certified':False},indent=2)+'\n')
print(json.dumps({'complete':len(complete),'empty':len(empty),'incomplete':len(incomplete),'dependencies':len(coverage),'native_controls':len(n['controls']),'finite_contexts':len(finite)}))
