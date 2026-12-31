"""Read-only aggregation of one final queued packet Send source snapshot; no goal union."""
from pathlib import Path
import argparse,collections,hashlib,json
load=lambda p:json.loads(Path(p).read_text())
h=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
p=argparse.ArgumentParser();p.add_argument('--evidence',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();e=a.evidence.resolve();assert not a.out.exists()
v=load(e/'validation01/result.json');n=load(e/'native-audit02/result.json');selection=load(e/'selection-audit02/result.json');assert len(v['stages'])==77 and n['commands']==228 and len(n['controls'])==32
wps={k:x['wp']for k,x in v['stages'].items()if 'wp'in x};assert len(wps)==43
complete={k:w for k,w in wps.items()if w['completed']}
empty={k:w for k,w in wps.items()if not w['completed']and w['report_present']and w['parse_error']is None and v['stages'][k]['status']['returncode']==0 and v['stages'][k]['status']['timeout']is False and load(e/'formal01'/k/'report.json')==[]}
incomplete={k:w for k,w in wps.items()if not w['completed']and k not in empty}
c=load(e/'consumption01/consumption.json');before=load(e/'formal-full01/inputs-before.json');assert before==load(e/'formal-full01/inputs-after.json');resolved={str(Path(p).resolve()):d for p,d in before.items()};coverage=[]
for group,dependencies in c['dependencies'].items():
 for path,digest in dependencies.items():
  exact=before.get(path)==digest;content=resolved.get(str(Path(path).resolve()))==digest;assert exact or content;assert h(path)==digest
  coverage.append({'group':group,'path':path,'resolved':str(Path(path).resolve()),'sha256':digest,'exact_path_captured':exact,'resolved_content_captured':content})
canonical=load(e/'formal-readiness04/canonical-audit.json');target_callers=[r for r in canonical['ordinary_source_call_sites']if r['callee']=='arpSendQueuedPackets'];assert {r['caller'] for r in target_callers}=={'arpAddStaticEntry','arpProcessReply'}
base=(Path(__file__).parent/'SOURCE_SCOPE.md').read_text();assert 'PENDING'not in base
independent_helpers={name.removeprefix('wp-') for name,stage in v['stages'].items() if stage['kind']=='independent-helper-wp'}
helper_unselected=sorted(set(canonical['helper_closure'])-independent_helpers)
base+='\nActual-bound closure names without an independent helper-selected WP stage: '+repr(helper_unselected)+'. They remain unproved helper/caller boundaries; actual-body availability is not independent closure.\n' 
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
   if line.startswith('[from] Function arpSendQueuedPackets:'):
    active=[line.rstrip('\n')];dependency_blocks.append(active)
   elif line.startswith('['):active=None
   elif active is not None:active.append(line.rstrip('\n'))
 finite[name]['computed_target_dependencies']={'log':str(log),'sha256':h(log),'blocks':dependency_blocks,'scope':'Literal actual-body From dependency blocks; absence explicit. Direct/indirect categories retained, not rewritten to match candidate. Finite dependency analysis does not prove full API/caller closure.'}
 for block in dependency_blocks:base+='Computed target dependencies ('+name+'):\n\n```text\n'+'\n'.join(block)+'\n```\n\n'
 rows=finite[name]['from_rows'];counts={fn:dict(collections.Counter(r[5]for r in rows if r[3]==fn))for fn in sorted({r[3]for r in rows})}
 base+=name+' finite From: '+repr(counts)+'; unresolved cuts='+str(s.get('from_scope',{}).get('pruning_or_unknown_cuts'))+'.\n\n'
 for fn,q in finite[name]['negative_controls'].items():base+=f"{fn}: exact false alarm={q['named_alarm_observed']}, strict standalone-count exit recognized={q['recognized_nonbottom_exit']}, cuts={q['earlier_or_parallel_requirement_or_runtime_cut']}, effective_invalid={q['effective_invalid']}.\n\n"
assert len(finite)==29
for control in n['controls']:
 first=control['first_target_or_fixture_frame'];mode=control['mode']
 if first:assert first['sha256']==h(first['source'])
 expected={1:'UBSan: member access within null pointer',2:'heap-buffer-overflow',3:'SEGV',4:'UBSan: member access within null pointer',5:'heap-use-after-free',6:'UBSan: member access within misaligned address',7:'bad-free',8:'explicit-abort-only-NIC-callback',9:'explicit-abort-only-NIC-callback',10:'UBSan: member access within null pointer',11:'heap-use-after-free'}
 assert control['category'].startswith(expected.get(mode,'deliberately-false-observer-assertion')),control
 raw_control=e/'native02'/(control['name']+'.log');assert h(raw_control)==control['log_sha256']
 if mode in [1,2,11]:assert first['source'].endswith('/ipv4/arp_cache.c') and 'entry->state == ARP_STATE_INCOMPLETE' in first['source_line']
 if mode in [2,5,11]:
  assert control['reported_accesses'][0]['operation']=='READ' and control['reported_accesses'][0]['width']==4
  size={2:1,5:1536,11:184}[mode]
  assert any(r['allocation_bytes']==size and any(g['start_offset']==0 and g['end_offset_exclusive']==4 for g in r['access_geometry']) for r in control['allocation_geometry'])
 if mode==3:assert 'entry->queueSize = 0;' in first['source_line'] and control['reported_accesses']==[]
 if mode==4:assert first['source'].endswith('/ipv4/ipv4_misc.c') and '&interface->ipv4Context.addrList[i]' in first['source_line']
 if mode in [5,6]:assert first['source'].endswith('/core/net_mem.c') and 'buffer->chunkCount' in first['source_line']
 if mode==6:assert '0x000000000003' in control['category']
 if mode==7:assert first['source'].endswith('/Common/os_port_none.c') and 'free(p)' in first['source_line']
 if mode in [8,9]:assert first is None and not control['reported_accesses']
 if mode==10:assert first['source'].endswith('/core/ethernet.c') and 'header->destAddr = *destAddr;' in first['source_line']
 base+=f"Native {control['name']}: {control['category']}; first source {first}; reported accesses={control['reported_accesses']}; allocation geometry={control['allocation_geometry']}.\n\n"
inputs=['validation01/result.json','native-audit02/result.json','formal-full01/inputs-before.json','formal-full01/inputs-after.json','consumption01/consumption.json','selection-audit02/result.json','formal-readiness04/canonical-audit.json']
a.out.mkdir(parents=True);(a.out/'SCOPE.md').write_text(base)
(a.out/'result.json').write_text(json.dumps({'complete_nonempty_wp':len(complete),'empty_wp':len(empty),'incomplete_wp':len(incomplete),'finite_contexts':finite,'overlap_pairs':v['overlaps'],'dependency_capture_coverage':coverage,'selection_omission_audit':selection,'ordinary_target_call_sites':target_callers,'ordinary_caller_scope':'Direct target callers are AddStaticEntry and ProcessReply. Finite actual AddStatic empty context, full AddStatic WP and requirements-only multi-caller schedule remain distinct. All actual stats/helper C bodies and captured contracts are retained; remaining helper, callback, ownership and network gaps preclude general caller closure.','helper_closure_names_without_independent_helper_wp':helper_unselected,'native_attribution_verified':len(n['controls']),'native_formal_revision_scope':'Native and formal consume the same candidate01 annotation/source set. Native ran and closed while fixed formal continued, with disjoint immutable fixture inputs and separate captures. Readiness04 only repairs fixture formal-name collisions after three preserved failures. Native fixture v2 corrects measured disabled interface-stat assertions before any program execution. Four exact-type wrappers always delegate; the clock counter is not changed by the observer. Original/candidate native source bytes are identical; native cannot prove ACSL.','scope_sha256':h(a.out/'SCOPE.md'),'inputs':{str(e/x):h(e/x)for x in inputs},'reviewed':False,'accepted':False,'certified':False},indent=2)+'\n')
print(json.dumps({'complete':len(complete),'empty':len(empty),'incomplete':len(incomplete),'dependencies':len(coverage),'native_controls':len(n['controls']),'finite_contexts':len(finite)}))
