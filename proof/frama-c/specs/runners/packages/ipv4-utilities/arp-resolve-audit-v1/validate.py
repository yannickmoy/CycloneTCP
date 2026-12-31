"""Read-only explicit-phase validator; stream large Eva output, preserve exact CSV and WP scope."""
from pathlib import Path
import argparse,collections,hashlib,importlib.util,json,re,sys
from readers02 import h,rows,wp,source_witness
TARGETS=['arpResolve']
EXIT_VARIABLES=[]
HELPERS=['osGetSystemTime','arpFindEntry','arpChangeState','arpCreateEntry','arpSendRequest','arpFlushQueuedPackets','nicGetLogicalInterface','ipv4SelectSourceAddr']
NEGATIVE_TARGETS={'resolveFalsePending':'arpResolve'}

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
 # Only a standalone finite returned status in this target's own final state.
 # Unknown/grouped/wrapped fields and other variables/functions are not evidence.
 for block in blocks:
  if block.get('function')!='arpResolve':continue
  if any('NON TERMINATING FUNCTION' in line for line in block['lines']):continue
  if any(re.fullmatch(r'\s*'+re.escape(variable)+r' ∈ \{(?:ERROR_INVALID_ADDRESS|ERROR_IN_PROGRESS|ERROR_OUT_OF_RESOURCES|NO_ERROR|0)\}\s*',line) for variable in EXIT_VARIABLES for line in block['lines']):return True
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
 p=argparse.ArgumentParser();p.add_argument('--formal',type=Path,required=True);p.add_argument('--map',type=Path,required=True);p.add_argument('--out',type=Path,required=True);p.add_argument('--freeze',type=Path,action='append',default=[]);a=p.parse_args();assert not a.out.exists();mapping=json.loads(a.map.read_text());capture_argv=mapping['argv'];argv=mapping.get('inner_argv',capture_argv[capture_argv.index('--')+1:]);capture_dir=Path(capture_argv[capture_argv.index('--out')+1]);formal_inputs=json.loads((capture_dir/'inputs-before.json').read_text());assert formal_inputs==json.loads((capture_dir/'inputs-after.json').read_text()) and json.loads((capture_dir/'freeze.json').read_text())['unchanged'];driver=Path(argv[2]);spec=importlib.util.spec_from_file_location('replay_bound',driver);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
 def opt(name):return Path(argv[argv.index(name)+1])
 ns=argparse.Namespace(consumption=opt('--consumption'),why3=opt('--why3'),out=opt('--out'),contexts=driver.parent/'contexts.c',variants=opt('--variants')if '--variants'in argv else None);assert ns.out==a.formal;expected=m.schedule(ns);stages=json.loads((a.formal/'schedule.json').read_text());expected_count=mapping.get('expected_stage_count',len(expected));assert type(expected_count)is int and expected_count==len(expected);assert stages==expected and len(stages)==expected_count and len({r['name']for r in stages})==expected_count;assert mapping.get('planned_schedule',mapping.get('planned',stages))==stages
 source=ns.contexts;lines=source.read_text().splitlines();negatives={}
 consumption=json.loads(ns.consumption.read_text());target_source=Path(consumption['root'])/'ipv4/arp.c';target_text=target_source.read_bytes().decode('latin1');same_tu=[]
 for name in TARGETS:
  definitions=list(re.finditer(r'^error_t\s+('+name+r')\s*\([^;{}]*\)\s*\{',target_text,re.M));assert len(definitions)==1
  definition=definitions[0];same_tu.append({'function':name,'offset':definition.start(1),'line':target_text[:definition.start(1)].count('\n')+1,'signature':definition[0]})
  body=target_text[definition.end():target_text.index('\n}',definition.end())]
  assert body.index('arpFindEntry(')<body.index('entry->state == ARP_STATE_INCOMPLETE')<body.index('entry->state == ARP_STATE_STALE')<body.index('interface->enableArp')<body.index('arpCreateEntry(')<body.index('entry->ipAddr = ipAddr')<body.index('arpSendRequest(')<body.index('ARP_STATE_INCOMPLETE);')
  assert 'if(interface == NULL)' not in body
 effective=a.formal/'parse-candidate/effective.c';effective_text=effective.read_text();definition=re.search(r'^error_t arpResolve\([^;]+?\)\n\{',effective_text,re.M);assert definition
 normalized_body=effective_text[definition.end():effective_text.index('\n}',definition.end())];returns=re.findall(r'\breturn\s+(\w+)\s*;',normalized_body);assert len(returns)==1
 global EXIT_VARIABLES
 EXIT_VARIABLES=returns
 exit_binding={'effective_file':str(effective),'sha256':h(effective),'return_variable':returns[0],'source':str(target_source),'source_sha256':h(target_source),'scope':'Standalone finite status is recognized only for the actual printed target return variable; no caller or absent-cut inference.'}


 for match in re.finditer(r'/\*@ ensures negative_post: \\false; \*/\s*void (\w+)\(',source.read_text()):
  fn=match[1];line=source.read_text()[:match.start()].count('\n')+1;negatives[fn]={'line':line,'text':source.read_text().splitlines()[line-1]}
 assert set(negatives)==set(NEGATIVE_TARGETS)
 quantifier_binding=source_witness(Path(consumption['candidate_interface']),formal_inputs)
 result={'quantified_property_continuation_witness':quantifier_binding,'formal_input_binding':{'capture':str(capture_dir),'before_sha256':h(capture_dir/'inputs-before.json'),'after_sha256':h(capture_dir/'inputs-after.json'),'count':len(formal_inputs),'scope':'Every completed WP goal source is rehashed against its actual pre-analysis input capture; raw reported file/line and missing generated locations retained.'},'target_exit_binding':exit_binding,'same_tu_call_scan_supplement':{'source':str(target_source),'sha256':h(target_source),'matches':same_tu,'scope':'Actual Find before output access, INCOMPLETE early result, STALE output/state writes, no-match enable test, borrowed-slot Create and ignored SendRequest status before INCOMPLETE transition are source-bound. No NULL interface guard exists. Full ipv4SendPacket caller setup is blocked by canonical sprintf_va_1 specialization; direct helper scope does not replace caller closure.'},'driver':str(driver),'driver_sha256':h(driver),'stages':{},'overlaps':[],'capture_integrity':[],'scope':'Same final frozen input set; actual helper, finite contexts, constructed caller and independent targets remain separate. No whole-function sum or inherited closure.','reviewed':False,'accepted':False,'certified':False}
 for directory in a.freeze:
  b=json.loads((directory/'inputs-before.json').read_text());assert b==json.loads((directory/'inputs-after.json').read_text());f=json.loads((directory/'freeze.json').read_text());assert f.get('stable',f.get('unchanged')) is True;result['capture_integrity'].append({'path':str(directory),'inputs':len(b),'before_sha256':h(directory/'inputs-before.json'),'after_sha256':h(directory/'inputs-after.json'),'historical_stable':True,'current_rehash':'not inferred'})
 for row in stages:
  stage=a.formal/row['name'];assert json.loads((stage/'command.json').read_text())==row;status=json.loads((stage/'status.json').read_text());assert h(stage/'proof.log')==status['log_sha256'];assert status['report_exists']==(stage/'report.json').exists() and status['csv_exists']==(stage/'properties.csv').exists();item={'status':status,'kind':row['kind'],'argv':row['argv'],'control_variant':row.get('variant'),'log':stream_log(stage/'proof.log')}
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
   data=export['data'];item['properties']=data;csv_cuts=[r for r in data['rows'] if r[5] in ['Unknown','Invalid or unreachable'] and ('precondition' in r[4] or r[4] in ['loop invariant','initialization','mem_access','pointer_value','pointer_alignment','signed_overflow','unsigned_overflow','division_by_zero'] or (r[4]=='user assertion' and ('\\valid' in r[6] or '\\initialized' in r[6])))];item['csv_unresolved_cuts']=csv_cuts;item['dead_property_rows']=[r for r in data['rows'] if r[5] in ['Dead','Dead code']];selected=set(TARGETS+HELPERS+m.ENTRIES);rel=[r for r in data['rows']if r[3]in selected];item['selected_status_counts']={f:dict(collections.Counter(r[5]for r in rel if r[3]==f))for f in sorted({r[3]for r in rel})};item['from_rows']=[r for r in rel if r[4]=='from clause'];item['nonpositive_rows']=[r for r in rel if r[5]not in ['Valid','Considered valid']];item['negative_controls']={}
   for fn,decl in negatives.items():
    matched=[r for r in rel if r[3]==fn and r[4]=='postcondition' and r[6]==r'negative_post: \false' and r[2]==str(decl['line']) and (Path(r[0])/r[1]).resolve()==source.resolve()];assert len(matched)<=1
    target=NEGATIVE_TARGETS[fn];blocks=[b for b in item['log']['target_end_blocks']if b['function']==target];texts=['\n'.join(b['lines'])for b in blocks];nonbottom=bool(recognized_target_exit(blocks));is_entry='-main' in row['argv'] and row['argv'][row['argv'].index('-main')+1]==fn;invalid=any('got status invalid' in x for x in item['log']['named_false_alarm_lines']);cut=bool(csv_cuts)or item['log']['pointer_pruning']or bool(item['log']['requirement_cut_lines'])or bool(item['log']['runtime_cut_lines']);item['negative_controls'][fn]={'source':str(source),'source_sha256':h(source),**decl,'property_row':matched[0]if matched else None,'selected_entry':is_entry,'named_alarm_observed':invalid,'target_end_blocks':blocks,'recognized_nonbottom_exit':nonbottom,'earlier_or_parallel_requirement_or_runtime_cut':cut,'runtime_cut_lines':item['log']['runtime_cut_lines'],'csv_unresolved_cuts':csv_cuts,'unresolved_loop_hypothesis':bool(item['log']['loop_cut_lines']),'effective_invalid':bool(is_entry and status['returncode']==0 and status['timeout']is False and matched and matched[0][5]=='Invalid or unreachable' and invalid and nonbottom and not cut and not item['log']['loop_cut_lines']),'scope':'Conservative finite-control classification including seven-field precondition/invariant/RTE properties, raw invalid/Unknown RTE and stopping-propagation lines. Wrapped lexical warnings cannot erase the property-table cuts. A surviving target end-state after another branch was pruned is not promoted; raw property/alarm/native observations retained. No positive coverage follows from Dead/pruned paths.'}
   item['requirement_controls']=[r for r in rel if r[3] in m.ENTRIES and ('precondition'in r[4]or r[4]=='user assertion')]
   item['from_scope']={'finite_only':row['kind'] in ['finite-eva-from','finite-original-eva-from'],'completed_analysis':status['returncode']==0 and status['timeout'] is False,'source_bodies':True,'raw_rows_retained':True,'pruning_or_unknown_cuts':bool(csv_cuts or item['log']['pointer_pruning'] or item['log']['requirement_cut_lines'] or item['log']['runtime_cut_lines'] or item['log']['loop_cut_lines']),'no_helper_closure':True}
  if row.get('variant'):
   variants=json.loads(ns.variants.read_text());binding=variants['variants'][row['variant']];assert binding['sha256']==h(binding['path']);
   if 'variant_sha256' in row:assert row['variant_sha256']==binding['sha256']
   assert row['argv'][row['argv'].index('-acsl-import')+1]==binding['path'];item['target_control_binding']=binding
   if row['variant']=='false_post':
    source_lines=Path(binding['path']).read_text().splitlines();named=[i+1 for i,line in enumerate(source_lines) if re.fullmatch(r'\s*ensures negative_post: \\false;\s*',line)];assert len(named)==1;binding={**binding,'source_line':named[0]}
    own=[g for g in item.get('wp',{}).get('goals',[])if g['function']==TARGETS[0] and g['property']==TARGETS[0]+'_ensures_negative_post']
    for g in own:assert Path(g['file']).resolve()==Path(binding['path']).resolve() and g['line']==binding['source_line']
    props=item.get('properties',{}).get('rows',[]);ownrows=[r for r in props if r[3]==TARGETS[0]and r[4]=='postcondition'and r[6]==r'negative_post: \false'and r[2]==str(binding['source_line'])and(Path(r[0])/r[1]).resolve()==Path(binding['path']).resolve()];assert len(ownrows)<=1
    cuts=item.get('csv_unresolved_cuts',[]);raw=item['log'];nonbottom=recognized_target_exit(raw['target_end_blocks']);alarm=any('got status invalid'in line for line in raw['named_false_alarm_lines']);blocked=bool(cuts or raw['pointer_pruning']or raw['requirement_cut_lines']or raw['runtime_cut_lines']or raw['loop_cut_lines']);item['target_false_control']={'binding':binding,'named_goals':own,'property_rows':ownrows,'nonbottom_target_exit':nonbottom,'invalid_alarm':alarm,'cut_or_pruning':blocked,'effective_invalid':bool(row['kind']=='negative-target-eva'and status['returncode']==0 and status['timeout']is False and ownrows and ownrows[0][5]=='Invalid or unreachable'and alarm and nonbottom and not blocked),'scope':'Source-bound named target false post. A failed proof is not a refutation; Eva effectiveness additionally needs this target own non-bottom exit and no unresolved earlier/parallel runtime/helper cut. No positive coverage or accepted helper closure.'}
  result['stages'][row['name']]=item
 for n,x in result['stages'].items():
  if not x.get('wp',{}).get('completed'):continue
  for k,y in result['stages'].items():
   if k<=n or not y.get('wp',{}).get('completed'):continue
   both=set(map(tuple,x['wp']['goal_keys']))&set(map(tuple,y['wp']['goal_keys']))
   if both:result['overlaps'].append({'stages':[n,k],'keys':sorted(both),'aggregate_allowed':False})
 dependency_postcheck={}
 for group,bindings in [('generated',json.loads(Path(consumption['generated_inputs']).read_text())),('source',consumption['source_sha256'])]:
  dependency_postcheck[group]=[]
  for path,digest in bindings.items():
   assert h(path)==digest,('Consumed dependency changed',group,path)
   resolved=str(Path(path).resolve());assert formal_inputs.get(path,formal_inputs.get(resolved))==digest,('Not captured at formal start',path)
   dependency_postcheck[group].append({'path':path,'resolved':resolved,'sha256':digest})
 result['dependency_postcheck']={'bindings':dependency_postcheck,'consumption_sha256':h(ns.consumption),'scope':'Exact preparation generated/source manifests rehashed and bound to actual formal before-manifest. Full private runtime/source capture remains separate. No historical or unconsumed header coverage inferred.'}
 a.out.mkdir(parents=True);(a.out/'result.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps({'stages':len(stages),'wp':{n:[x['wp'].get('passed'),x['wp'].get('total'),x['wp']['completed']]for n,x in result['stages'].items()if 'wp'in x},'overlap_pairs':len(result['overlaps'])}))
if __name__=='__main__':main()
