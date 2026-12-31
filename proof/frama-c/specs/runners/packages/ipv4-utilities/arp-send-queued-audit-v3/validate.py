"""Read-only explicit-phase validator; stream large Eva output, preserve exact CSV and WP scope."""
from pathlib import Path
import argparse,collections,hashlib,importlib.util,json,re,sys
from readers02 import h,rows,wp,source_witness
TARGETS=['arpSendQueuedPackets']
HELPERS=['osGetSystemTime', 'osAcquireMutex', 'osReleaseMutex', 'osAllocMem', 'osFreeMem', 'memPoolAlloc', 'memPoolFree', 'netBufferSetLength', 'netBufferFree', 'netBufferAlloc', 'netBufferGetLength', 'netBufferAt', 'swapInt16', 'ipv4IsBroadcastAddr', 'ipv4UpdateOutStats', 'nicGetSwitchPort', 'nicGetVlanId', 'nicGetVmanId', 'nicGetLogicalInterface', 'nicGetPhysicalInterface', 'ethEncodeVlanTag', 'ethUpdateOutStats', 'ethSendFrame', 'nicSendPacket']
NEGATIVE_TARGETS={'falseInactive':'arpSendQueuedPackets','falseEmpty':'arpSendQueuedPackets','falsePending':'arpSendQueuedPackets'}

def stream_log(p):
 result={'warnings':[],'errors':[],'target_end_blocks':[],'named_false_alarm_lines':[],'pointer_pruning':False,'requirement_cut_lines':[],'loop_cut_lines':[],'runtime_cut_lines':[]};active=None
 with p.open() as f:
  for line in f:
   if active is None and not line.startswith('[') and not any(word in line for word in ('Warning','Degenerated','supported','Neither code nor','specification','Why3','anomaly:','User Error','Abort','got status','invalid pointer creation','precondition','requires','function contract','loop invariant','stopping propagation')):continue
   if re.search(r'Warning|Degenerated|not supported|unsupported|Neither code nor|using specification',line,re.I):result['warnings'].append(line.rstrip('\n'))
   if re.search(r'Why3 Error|anomaly:|\[kernel:.*error|User Error|Abort|Duplicate definition|\[wp\] Failure|Plug-in .*aborted',line,re.I):result['errors'].append(line.rstrip('\n'))
   if "postcondition 'negative_post' got status" in line:result['named_false_alarm_lines'].append(line.rstrip('\n'))
   if 'invalid pointer creation.' in line:result['pointer_pruning']=True
   if not re.match(r'^\s*Preconditions\s+\d+ valid',line) and re.search(r'(?:precondition|requires|function contract).*?(?:invalid|unknown)',line,re.I):result['requirement_cut_lines'].append(line.rstrip('\n'))
   if re.search(r'loop invariant.*?(?:invalid|unknown)',line,re.I):result['loop_cut_lines'].append(line.rstrip('\n'))
   if ("postcondition 'negative_post' got status" not in line) and ('stopping propagation' in line or re.search(r"assertion 'rte,[^']*'.*?status (?:invalid|unknown)",line,re.I)):result['runtime_cut_lines'].append(line.rstrip('\n'))
   match=re.match(r'\[eva:final-states\] Values at end of function (\w+):',line)
   if match:
    active={'function':match[1],'lines':[],'truncated':False} if match[1] in TARGETS+HELPERS else None
    if active is not None:result['target_end_blocks'].append(active)
   elif line.startswith('['):active=None
   elif active is not None:
    if sum(map(len,active['lines']))<32768:active['lines'].append(line.rstrip('\n'))
    else:active['truncated']=True
 return result

def recognized_target_exit(blocks):
 # Narrow fixture-bound observation: an explicit standalone zero count for e
 # or send_fixture_entry in this target's own nonbottom final-state block.
 # Grouped/wrapped fields remain unrecognized; raw blocks are always retained.
 for b in blocks:
  if b.get('function')!='arpSendQueuedPackets':continue
  if any('NON TERMINATING FUNCTION' in line for line in b['lines']):continue
  owner=None
  for line in b['lines']:
   root=re.match(r'^  ([A-Za-z_][A-Za-z_0-9]*)(?=[.{ ])',line)
   if root:owner=root[1]
   if re.fullmatch(r'\s*(?:e|send_fixture_entry)\.queueSize ∈ \{0\}\s*',line):return True
   if owner in ['e','send_fixture_entry'] and re.fullmatch(r'\s+\.queueSize ∈ \{0\}\s*',line):return True
 return False

def read_properties(path,status):
 successful=status['returncode']==0 and status['timeout'] is False
 result={'raw_sha256':h(path),'bytes':path.stat().st_size,'diagnostic_only':not successful,'parse_error':None,'data':None}
 try:result['data']=rows(path)
 except (AssertionError,UnicodeError,ValueError) as error:
  if successful:raise
  result['parse_error']=repr(error)
 return result

def bind_goal_source(goal,cwd,inputs):
 path=Path(goal['file']);path=path if path.is_absolute()else Path(cwd)/path;resolved=path.resolve();digest=h(resolved)
 assert inputs.get(str(path),inputs.get(str(resolved)))==digest,('Goal source absent/changed from actual formal before-manifest',path)
 lines=resolved.read_text(errors='replace').splitlines();number=goal['line'];physical=0<number<=len(lines)
 return {'reported_file':goal['file'],'resolved':str(resolved),'sha256':digest,'reported_line':number,'physical_line_available':physical,'source_line':lines[number-1]if physical else None,'scope':'Exact file hash and raw reported location; unavailable/generated physical locations remain explicit, not reconstructed.'}

def main():
 p=argparse.ArgumentParser();p.add_argument('--formal',type=Path,required=True);p.add_argument('--map',type=Path,required=True);p.add_argument('--out',type=Path,required=True);p.add_argument('--freeze',type=Path,action='append',default=[]);a=p.parse_args();assert not a.out.exists();mapping=json.loads(a.map.read_text());argv=mapping['inner_argv'];capture_argv=mapping['argv'];capture_dir=Path(capture_argv[capture_argv.index('--out')+1]);formal_inputs=json.loads((capture_dir/'inputs-before.json').read_text());assert formal_inputs==json.loads((capture_dir/'inputs-after.json').read_text()) and json.loads((capture_dir/'freeze.json').read_text())['unchanged'];driver=Path(argv[2]);spec=importlib.util.spec_from_file_location('replay_bound',driver);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
 def opt(name):return Path(argv[argv.index(name)+1])
 ns=argparse.Namespace(consumption=opt('--consumption'),why3=opt('--why3'),out=opt('--out'),contexts=driver.parent/'contexts.c',controls=opt('--controls'));assert ns.out==a.formal;expected=m.schedule(ns);stages=json.loads((a.formal/'schedule.json').read_text());expected_count=mapping.get('expected_stage_count',len(expected));assert type(expected_count)is int and expected_count==len(expected);assert stages==expected and len(stages)==expected_count and len({r['name']for r in stages})==expected_count;assert mapping.get('planned_schedule',mapping.get('planned',stages))==stages
 source=ns.contexts;lines=source.read_text().splitlines();negatives={}
 consumption=json.loads(ns.consumption.read_text());assert json.loads((Path(consumption['view'])/'profile/measurement.json').read_text())['cache_size']==8;target_source=Path(consumption['root'])/'ipv4/arp_cache.c';target_text=target_source.read_bytes().decode('latin1');same_tu=[]
 for name in TARGETS:
  definitions=list(re.finditer(r'^void\s+('+name+r')\s*\([^;{}]*\)\s*\{',target_text,re.M));assert len(definitions)==1
  definition=definitions[0];same_tu.append({'function':name,'offset':definition.start(1),'line':target_text[:definition.start(1)].count('\n')+1,'signature':definition[0]})
  body=target_text[definition.end():target_text.index('\n}',definition.end())]
  assert body.index('if(entry->state == ARP_STATE_INCOMPLETE)')<body.index('i < entry->queueSize')<body.index('netBufferGetLength(item->buffer) - item->offset')<body.index('ipv4UpdateOutStats(')<body.index('ethSendFrame(')<body.index('netBufferFree(item->buffer)')<body.index('entry->queueSize = 0;')


 for match in re.finditer(r'/\*@ ensures negative_post: \\false; \*/\s*void (\w+)\(',source.read_text()):
  fn=match[1];line=source.read_text()[:match.start()].count('\n')+1;negatives[fn]={'line':line,'text':source.read_text().splitlines()[line-1]}
 assert set(negatives)==set(NEGATIVE_TARGETS)
 quantifier_binding=source_witness(Path(consumption['root'])/'core/nic.c',formal_inputs)
 result={'quantified_property_continuation_witness':quantifier_binding,'formal_input_binding':{'capture':str(capture_dir),'before_sha256':h(capture_dir/'inputs-before.json'),'after_sha256':h(capture_dir/'inputs-after.json'),'count':len(formal_inputs),'scope':'Every completed WP goal source is rehashed against its actual pre-analysis input capture; raw reported file/line and missing generated locations retained.'},'same_tu_call_scan_supplement':{'source':str(target_source),'sha256':h(target_source),'matches':same_tu,'scope':'Actual state gate, live count loop, length subtraction, IP stats, Ethernet call, post-call buffer reread/free and final queue reset are source-bound. Only explicit queueSize zero in this void target own nonbottom final-state recognizes exit. No caller/absence inference. General helper frame, lifetime, callback and ownership obligations remain separate.'},'driver':str(driver),'driver_sha256':h(driver),'stages':{},'overlaps':[],'capture_integrity':[],'scope':'Same final frozen input set; actual helper, finite contexts, constructed caller and independent targets remain separate. No whole-function sum or inherited closure.','reviewed':False,'accepted':False,'certified':False}
 for directory in a.freeze:
  b=json.loads((directory/'inputs-before.json').read_text());assert b==json.loads((directory/'inputs-after.json').read_text());f=json.loads((directory/'freeze.json').read_text());assert f.get('stable',f.get('unchanged')) is True;result['capture_integrity'].append({'path':str(directory),'inputs':len(b),'before_sha256':h(directory/'inputs-before.json'),'after_sha256':h(directory/'inputs-after.json'),'historical_stable':True,'current_rehash':'not inferred'})
 for row in stages:
  stage=a.formal/row['name'];assert json.loads((stage/'command.json').read_text())==row;status=json.loads((stage/'status.json').read_text());assert h(stage/'proof.log')==status['log_sha256'];assert status['report_exists']==(stage/'report.json').exists() and status['csv_exists']==(stage/'properties.csv').exists();item={'status':status,'kind':row['kind'],'argv':row['argv'],'requirement_removal':row.get('control'),'log':stream_log(stage/'proof.log')}
  if 'wp' in row['kind']:item['wp']=wp(stage,status,row['argv'])
  if item.get('wp',{}).get('completed'):
   assert (stage/'properties.csv').is_file(), 'Completed WP lacks scheduled property export: '+row['name']
   item['goal_source_bindings']=[bind_goal_source(g,row['cwd'],formal_inputs)for g in item['wp']['goals']]
   item['wp_negative_controls']={}
   for fn,decl in negatives.items():
    selected=fn in row['argv'][row['argv'].index('-wp-fct')+1].split(',')
    goals=[g for g in item['wp']['goals']if g['function']==fn and g['property']==fn+'_ensures_negative_post'];assert len(goals)<=1
    for g in goals:
     path=Path(g['file']);path=path if path.is_absolute()else Path(row['cwd'])/path
     assert path.resolve()==source.resolve()and g['line']==decl['line']
    cuts=[g for g in item['wp']['goals']if g['function']==fn and not g['passed']and ('_call_'in g['goal']or '_assert_rte'in g['goal'])]
    other=[g for g in item['wp']['goals']if g['function']==fn and not g['passed']and g not in goals and g not in cuts]
    item['wp_negative_controls'][fn]={'source':str(source),'source_sha256':h(source),**decl,'selected_function':selected,'exact_named_goal':goals[0]if goals else None,'nonvalid_named_goal':bool(goals and not goals[0]['passed']),'unproved_call_or_rte_goals':cuts,'other_open_goals':other,'scope':'Nonproof of a deliberately false goal is sensitivity evidence, not a logical refutation or callee theorem. Missing reports/goals and call, termination or exit gaps remain distinct; actual Eva reachability is separately recorded.'}
  csv=stage/'properties.csv'
  if csv.exists():
   export=read_properties(csv,status);item['property_export']={k:v for k,v in export.items() if k!='data'}
   if export['data'] is None:
    result['stages'][row['name']]=item
    continue
   data=export['data'];item['properties']=data;csv_cuts=[r for r in data['rows'] if r[5] in ['Unknown','Invalid or unreachable'] and ('precondition' in r[4] or r[4] in ['loop invariant','initialization','mem_access','pointer_value','pointer_alignment','signed_overflow','unsigned_overflow','division_by_zero'] or (r[4]=='user assertion' and ('\\valid' in r[6] or '\\initialized' in r[6])))];item['csv_unresolved_cuts']=csv_cuts;item['dead_property_rows']=[r for r in data['rows'] if r[5] in ['Dead','Dead code']];selected=set(TARGETS+HELPERS+m.ENTRIES+['arpAddStaticEntry','arpProcessReply']);rel=[r for r in data['rows']if r[3]in selected];item['selected_status_counts']={f:dict(collections.Counter(r[5]for r in rel if r[3]==f))for f in sorted({r[3]for r in rel})};item['from_rows']=[r for r in rel if r[4]=='from clause'];item['nonpositive_rows']=[r for r in rel if r[5]not in ['Valid','Considered valid']];item['negative_controls']={}
   for fn,decl in negatives.items():
    matched=[r for r in rel if r[3]==fn and r[4]=='postcondition' and r[6]==r'negative_post: \false' and r[2]==str(decl['line']) and (Path(r[0])/r[1]).resolve()==source.resolve()];assert len(matched)<=1
    target=NEGATIVE_TARGETS[fn];blocks=[b for b in item['log']['target_end_blocks']if b['function']==target];texts=['\n'.join(b['lines'])for b in blocks];nonbottom=bool(recognized_target_exit(blocks));is_entry='-main' in row['argv'] and row['argv'][row['argv'].index('-main')+1]==fn;invalid=any('got status invalid' in x for x in item['log']['named_false_alarm_lines']);cut=bool(csv_cuts)or item['log']['pointer_pruning']or bool(item['log']['requirement_cut_lines'])or bool(item['log']['runtime_cut_lines']);item['negative_controls'][fn]={'source':str(source),'source_sha256':h(source),**decl,'property_row':matched[0]if matched else None,'selected_entry':is_entry,'named_alarm_observed':invalid,'target_end_blocks':blocks,'recognized_nonbottom_exit':nonbottom,'earlier_or_parallel_requirement_or_runtime_cut':cut,'runtime_cut_lines':item['log']['runtime_cut_lines'],'csv_unresolved_cuts':csv_cuts,'unresolved_loop_hypothesis':bool(item['log']['loop_cut_lines']),'effective_invalid':bool(is_entry and status['returncode']==0 and status['timeout']is False and matched and matched[0][5]=='Invalid or unreachable' and invalid and nonbottom and not cut and not item['log']['loop_cut_lines']),'scope':'Conservative finite-control classification including seven-field precondition/invariant/RTE properties, raw invalid/Unknown RTE and stopping-propagation lines. Wrapped lexical warnings cannot erase the property-table cuts. A surviving target end-state after another branch was pruned is not promoted; raw property/alarm/native observations retained. No positive coverage follows from Dead/pruned paths.'}
   item['requirement_controls']=[r for r in rel if r[3] in m.ENTRIES and ('precondition'in r[4]or r[4]=='user assertion')]
   item['from_scope']={'finite_only':row['kind'] in ['finite-eva-from','finite-original-body-eva-from'],'completed_analysis':status['returncode']==0 and status['timeout'] is False,'source_bodies':True,'raw_rows_retained':True,'pruning_or_unknown_cuts':bool(csv_cuts or item['log']['pointer_pruning'] or item['log']['requirement_cut_lines'] or item['log']['runtime_cut_lines'] or item['log']['loop_cut_lines']),'no_helper_closure':True}
  result['stages'][row['name']]=item
 for n,x in result['stages'].items():
  if not x.get('wp',{}).get('completed'):continue
  for k,y in result['stages'].items():
   if k<=n or not y.get('wp',{}).get('completed'):continue
   both=set(map(tuple,x['wp']['goal_keys']))&set(map(tuple,y['wp']['goal_keys']))
   if both:result['overlaps'].append({'stages':[n,k],'keys':sorted(both),'aggregate_allowed':False})
 dependency_postcheck={}
 for group,bindings in consumption['dependencies'].items():
  dependency_postcheck[group]=[]
  for path,digest in bindings.items():
   assert h(path)==digest,('Consumed dependency changed',group,path)
   dependency_postcheck[group].append({'path':path,'resolved':str(Path(path).resolve()),'sha256':digest})
 result['dependency_postcheck']={'bindings':dependency_postcheck,'consumption_sha256':h(ns.consumption),'scope':'Every original preparation dependency rehashed after fixed formal stages, matching the same captured manifest checked by the immutable driver before its first analyzer. The generated profile header and prepared views are explicitly captured by this task map. This postcheck additionally rehashes each actual consumed dependency against the immutable driver precheck; no historical capture coverage is inferred. Prepared symlink aliases are distinguished from resolved content paths.'}
 a.out.mkdir(parents=True);(a.out/'result.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps({'stages':len(stages),'wp':{n:[x['wp'].get('passed'),x['wp'].get('total'),x['wp']['completed']]for n,x in result['stages'].items()if 'wp'in x},'overlap_pairs':len(result['overlaps'])}))
if __name__=='__main__':main()
