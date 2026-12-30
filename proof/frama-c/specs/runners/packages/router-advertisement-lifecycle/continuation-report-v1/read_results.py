"""Read-only bounded campaign accounting; exact schedules and lossless raw CSV."""
import pathlib,json,hashlib,re,collections,sys,os
R=pathlib.Path.cwd();W=R.parent/'tmp/repaired-ndp-router-adv-init';A=W/'candidate1';J=lambda p:json.loads(pathlib.Path(p).read_text());H=lambda p:hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()
from csv_tools import rows
import argparse
p=argparse.ArgumentParser();p.add_argument('--task',type=pathlib.Path,required=True);p.add_argument('--prefix',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--expected',type=pathlib.Path);p.add_argument('--baseline',type=pathlib.Path);a=p.parse_args();W=a.task.resolve();A=W/'candidate1';P=a.prefix.resolve();O=a.out.resolve();O.mkdir();functions=list(J(A/'contracts.json'));targets=['ndpRouterAdvInit','ndpRouterAdvDeinit'];data={'reviewed':False,'accepted':False,'certified':False,'targets':targets,'stages':{},'freezes':{},'controls':{},'csv':{},'modes':{},'paths':{'workspace':str(R.parent),'root':str(R),'task':str(W),'prefix':str(P),'baseline':str(a.baseline.resolve() if a.baseline else pathlib.Path(str(P)+'-baseline2/run'))}}
phases=['assess1','controls1','final1','native1']
for phase in phases:
 A=W/'candidate1'
 root=pathlib.Path(str(P)+'-'+phase);cap=pathlib.Path(str(root)+'-full');before=J(cap/'inputs-before.json');assert before==J(cap/'inputs-after.json') and J(cap/'freeze.json')['unchanged'] and J(cap/'status.json')['exit']==0;assert all(H(f)==h for f,h in before.items());data['freezes'][phase]={'count':len(before),'sha256':H(cap/'inputs-before.json'),'argv':J(cap/'argv.json')}
 
 if phase != 'native1':
  consume=J(root/'consumption-manifest.json');assert consume['revisions']=={n:hashlib.sha256(c.encode()).hexdigest() for n,c in J(A/'contracts.json').items()};assert all(H(f)==h for f,h in consume['resolution_evidence'].items());assert consume['pending_central_publication']
 names={f.parent.name for f in root.glob('*/status.json')}
 if phase in ['assess1','final1']:
  expected={'eva-'+fn for fn in functions}|({'independent-'+fn for fn in functions}|{'caller-proofInitOrdinary','caller-proofDeinitOrdinary','caller-proofLifecycle','general-original-ndpRouterAdvInit','general-original-ndpRouterAdvDeinit'} if phase in ['final1'] else set())
  for fn in functions:
   if (root/('context-'+fn)).exists():expected.add('context-'+fn)
   else:assert (root/('context-'+fn+'-blocked.json')).exists()
  assert names==expected,(phase,names^expected)
 elif phase in ['controls1']:assert names=={p+fn for fn in functions for p in ['false-wp-','false-eva-']}|{'negative-'+str(i) for i in range(11)}|{'false-separation'}
 elif phase=='native1':
  native_plan=J(W/'native1/native-plan.json');expected_native=set()
  for variant in ['original','candidate']:
   for source in native_plan['selection']:
    suffix=source.replace('/','_');expected_native|={variant+'-'+kind+'-'+suffix for kind in ['pp','deps','whole-tu-strict']};expected_native|={variant+'-'+kind+'-'+variant+'-'+suffix for kind in ['strict','compile']}
   for fixture in ['native.c','entry.c','negative.c']:expected_native|={variant+'-'+kind+'-'+fixture for kind in ['deps','syntax']}
   expected_native.add(variant+'-build');expected_native|={variant+'-'+mode for mode in list(native_plan['positive_stdout'])+list(native_plan['abort_markers'])}
  assert names==expected_native and len(names)==64,(phase,names^expected_native)
  for name in names:
   rc=J(root/name/'status.json')['exit']
   if any(name==variant+'-'+mode for variant in ['original','candidate'] for mode in native_plan['abort_markers']):assert rc==-6
   elif '-whole-tu-strict-' in name:assert rc in [0,1] # Original strict whole-TU warnings retained, never silently passed.
   else:assert rc==0,(name,rc)
 for status in sorted(root.glob('*/status.json')):
  d=status.parent;key=phase+'/'+d.name;rc=J(status)['exit'];log=(d/'command.log').read_text();row={'exit':rc,'argv':J(d/'argv.json'),'log_sha256':H(d/'command.log'),'consumption_manifest_sha256':H(root/'consumption-manifest.json') if (root/'consumption-manifest.json').exists() else None};row['warning_blocks']=[b for b in re.split(r'(?m)(?=^\[)',log) if 'Warning:' in b.split('\n',1)[0]];row['goal_model_qualifiers']=[line for line in log.splitlines() if re.search(r'\b(?:Degenerated|Stronger|Weaker)\b',line)];report=d/'report.json';csv=d/'properties.csv'
  if report.exists():
   gs=J(report);assert isinstance(gs,list)
   if gs:
    ids=[(g['goal'],g.get('behavior'),g.get('property'),g.get('function')) for g in gs];assert len(set(ids))==len(ids) and len({x[:2] for x in ids})==len(ids);assert all(type(g['passed']) is bool and g['passed']==(g['verdict']=='valid') for g in gs);announced=re.findall(r'\[wp\] (\d+) goals? scheduled',log);assert announced==[str(len(gs))],(key,announced,len(gs));row['wp']={'complete_export':rc==0,'valid':sum(g['passed'] for g in gs),'total':len(gs),'ids':ids,'records':gs,'sha256':H(report),'rte_total':sum('_assert_rte_' in g['goal'] for g in gs)}
   else:row['wp']={'complete_export':False,'reason':'zero goal export','sha256':H(report)}
  elif '-wp' in row['argv']:row['wp']={'complete_export':False,'reason':'missing export','announced':re.findall(r'\[wp\] (\d+) goals? scheduled',log)}
  if csv.exists():
   rr=rows(csv);row['csv']={'sha256':H(csv),'literal_rows':len(rr),'status_counts':dict(collections.Counter(x['status'] for x in rr))};data['csv'][key]=rr;row['selected_from_rows']=[x for x in rr if x['function'] in functions+['proofAcquire','proofRelease','proofLock','proofUnlock','proofInit','proofDeinit','proofInitOrdinary','proofDeinitOrdinary','proofLifecycle'] and x['property kind']=='from clause'];row['selected_from_status_counts']=dict(collections.Counter(x['status'] for x in row['selected_from_rows']));row['selected_property_status_counts']=dict(collections.Counter(x['status'] for x in rr if x['function'] in functions+['proofAcquire','proofRelease','proofLock','proofUnlock','proofInit','proofDeinit','proofInitOrdinary','proofDeinitOrdinary','proofLifecycle']))
  else:rr=[]
  if phase in ['controls1']:
   efficacy=False;reason='No intended reached invalid alarm established';intended=None;alarms=re.findall(r'\[eva:alarm\]([\s\S]*?)(?=\n\[|\Z)',log)
   if d.name.startswith('false-wp-'):
    fn=d.name[len('false-wp-'):];source=A/('false-'+fn+'.c');lines=[i for i,t in enumerate(source.read_text().splitlines(),1) if 'ensures false_control:' in t];assert len(lines)==1;intended={'function':fn,'source':str(source),'source_sha256':H(source),'line':lines[0],'label':'false_control'};matched=[g for g in row.get('wp',{}).get('records',[]) if 'false_control' in g['goal'] and g.get('function')==fn and g.get('file')==str(source) and g.get('line')==lines[0]];efficacy=rc==0 and bool(matched) and all(not g['passed'] for g in matched);reason='Named false-control WP not Valid' if efficacy else reason
   elif d.name.startswith('false-eva-'):
    fn=d.name[len('false-eva-'):];source=A/('false-'+fn+'.c');lines=[i for i,t in enumerate(source.read_text().splitlines(),1) if 'ensures false_control:' in t];assert len(lines)==1;intended={'function':fn,'source':str(source),'source_sha256':H(source),'line':lines[0],'label':'false_control'};matches=[x for x in rr if x['function']==fn and 'false_control' in x['property'] and x['status']=='Invalid or unreachable' and x['directory']==str(source.parent) and x['file']==source.name and x['line']==str(lines[0])];blocks=re.findall(r'\[eva:final-states\][ \t]*(?:\n[ \t]*)?Values at end of function '+re.escape(fn)+r':([\s\S]*?)(?=\[|\Z)',log);own_nonbottom=bool(blocks) and all('NON TERMINATING FUNCTION' not in b and 'BOTTOM' not in b for b in blocks);invalids=[x for x in rr if x['status']=='Invalid or unreachable' and x['property kind']=='assertion'];first_false=next((i for i,x in enumerate(alarms) if 'function '+fn+": postcondition 'false_control' got status invalid" in x),None);earlier=alarms[:first_false] if first_false is not None else alarms;efficacy=rc==0 and bool(matches) and own_nonbottom and first_false is not None and not earlier and str(source)+':'+str(lines[0])+':' in alarms[first_false];row['earlier_alarms']=earlier;reason='Named false post is first Eva alarm and own target exit is nonbottom' if efficacy else 'False post has earlier alarms or lacks own reached nonbottom exit';row['own_target_nonbottom']=own_nonbottom;row['invalid_assertion_rows']=invalids
   elif d.name.startswith('negative-'):
    k=int(d.name.split('-')[-1]);fn,label=[('ndpRouterAdvInit', 'reached_interface'), ('ndpRouterAdvInit', 'output_storage'), ('ndpRouterAdvInit', 'input_maxRtrAdvInterval'), ('ndpRouterAdvInit', 'stack_field'), ('ndpRouterAdvInit', 'stack_storage'), ('ndpRouterAdvInit', 'attachment_storage'), ('ndpRouterAdvInit', 'input_output_separation'), ('ndpRouterAdvDeinit', 'stack_field'), ('ndpRouterAdvDeinit', 'stack_storage'), ('ndpRouterAdvDeinit', 'interface_field'), ('ndpRouterAdvDeinit', 'attachment_storage')][k];intended={'function':fn,'label':label};matches=[x for x in rr if x['function']==fn and label in x['property'] and x['status']=='Invalid or unreachable'];# conservative: no false effectiveness from a CSV alone
    alarm=re.search(r'(?:precondition|requires)[^\n]*'+re.escape(label)+r'[^\n]*invalid',log,re.I);source_lines=(A/'negative.c').read_text().splitlines();guard=next(i for i,s in enumerate(source_lines) if s.strip() in ['#if NEG_CASE=='+str(k),'#elif NEG_CASE=='+str(k)]);end=next((i for i in range(guard+1,len(source_lines)) if source_lines[i].startswith('#')),len(source_lines));calls=[i+1 for i in range(guard+1,end) if fn+'(' in source_lines[i]];assert len(calls)==1;expected_line=calls[0];first=alarms[0] if alarms else '';bound="function "+fn+": precondition '"+label+"' got status invalid";efficacy=rc==0 and bool(matches) and bound in first and 'negative.c:'+str(expected_line)+':' in first;reason='Intended callee/label is first Eva alarm at exact negative source call line' if efficacy else reason
   if d.name=='false-separation':
    efficacy=rc==0 and bool(alarms) and "assertion 'false_separation' got status invalid" in alarms[0] and ('entry.c:'+str(next(i for i,s in enumerate((A/'entry.c').read_text().splitlines(),1) if 'assert false_separation:' in s))+':') in alarms[0];reason='Reached explicit false self-separation assertion; subsequent propagation stops' if efficacy else reason
   data.setdefault('challenges' if d.name in ['ordinary-start-challenge','ordinary-stop-challenge'] else 'controls',{})[phase+'/'+d.name]={'effective':efficacy,'reason':reason,'intended':intended,'exit':rc,'csv_present':csv.exists(),'log_sha256':H(d/'command.log')}
  data['stages'][key]=row
# Native outputs independently checked; identity booleans alone are not evidence.
N=W/'native1';plan=J(N/'native-plan.json');nr=pathlib.Path(str(P)+'-native1');identity=J(nr/'native-identity.json');assert len(identity['extracted_definitions'])==plan['scope']['source_definitions']
for variant in ['original','candidate']:
 for mode,text in plan['positive_stdout'].items():
  d=nr/(variant+'-'+mode);assert J(d/'status.json')['exit']==0 and (d/'stdout.log').read_text()==text and (d/'stderr.log').read_bytes()==b''
 for mode,marker in plan['abort_markers'].items():
  d=nr/(variant+'-'+mode);assert J(d/'status.json')['exit']==-6 and marker in (d/'stderr.log').read_text()
 for source in plan['selection']:
  d=nr/(variant+'-pp-'+source.replace('/','_'));expected=identity['full_preprocessed_hashes' if variant=='original' else 'candidate_full_preprocessed_hashes'][source];assert H(d/'stdout.log')==expected
# Independently re-tokenize full preprocessing.
sys.path.insert(0,str(R/'proof/frama-c'));import verify
for source in plan['selection']:
 p1=nr/('original-pp-'+source.replace('/','_'))/'stdout.log';p2=nr/('candidate-pp-'+source.replace('/','_'))/'stdout.log';assert verify.tokens(p1.read_text())==verify.tokens(p2.read_text())
data['native']={'identity_sha256':H(nr/'native-identity.json'),'plan':plan,'scope':'Finite original/candidate captured-ABI tests, not logical padding/init or universal caller evidence'}
# Strict closure: fresh memcmp/memset/clock/loop and model hypotheses are not silently discharged.
for fn in targets:
 e=data['stages'].get('final1/context-'+fn,{}).get('wp',{});w=data['stages'].get('final1/independent-'+fn,{}).get('wp',{});data['modes'][fn]={'Eva_WP':e,'independent_WP':w,'dependency_closed':False,'reason':'Inspect helper/model/From/alias cuts; no automatic API acceptance'}
# Scope-specific closure accounting; general API and full From clauses remain separate.
needed={fn:['osAcquireMutex','osReleaseMutex','netLock','netUnlock'] for fn in targets}
for fn in targets:
 m=data['modes'][fn];dep={n:data['stages'].get('final1/independent-'+n,{}).get('wp',{}) for n in needed[fn]};open_deps=[n for n,x in dep.items() if not (x.get('complete_export') and x.get('valid')==x.get('total'))];from_rows=[x for x in data['csv'].get('final1/eva-'+fn,[]) if x['function']==fn and x['property kind']=='from clause'];open_from=[x for x in from_rows if x['status']!='Valid'];m['exported_model_hypotheses']={stage:[block for block in data['stages'].get(stage,{}).get('warning_blocks',[]) if 'Memory model hypotheses' in block] for stage in ['final1/context-'+fn,'final1/independent-'+fn]};m['independent_callee_status']={n:{k:x.get(k) for k in ['complete_export','valid','total','reason']} for n,x in dep.items()};m['unclosed_independent_callees']=open_deps;m['open_actual_context_from_rows']=open_from;m['scoped_body_and_callee_wp_closed']=not open_deps and all(x.get('complete_export') and x.get('valid')==x.get('total') for x in [m['Eva_WP'],m['independent_WP']]);m['reason']='Full contract accounting retains From/model qualification; current restricted body/callee WP closure reported separately. General active-path/API closure is not claimed.'
data['sets']={'E':[],'W':[],'intersection':[],'union':[],'E_minus_W':[],'W_minus_E':[],'conditional_green':[fn for fn in targets if any(x.get('complete_export') and x.get('valid')==x.get('total') for x in [data['modes'][fn]['Eva_WP'],data['modes'][fn]['independent_WP']])]}
data['control_phase_counts']={phase:{'effective':sum(x['effective'] for k,x in data['controls'].items() if k.startswith(phase+'/')),'ineffective':sum(not x['effective'] for k,x in data['controls'].items() if k.startswith(phase+'/'))} for phase in ['controls1']}
data['totals']={'completed_wp':sum(x.get('wp',{}).get('complete_export',False) for x in data['stages'].values()),'incomplete_wp':sum('wp' in x and not x['wp']['complete_export'] for x in data['stages'].values()),'csv_files':len(data['csv']),'csv_rows':sum(map(len,data['csv'].values()))}
# Optional fresh replay comparison: exact commands/goal identities and six-field CSV identity,
# while retaining all seven raw fields and genuine status variance explicitly.
if a.expected:
 old=J(a.expected);variance=[]
 def norm(text,paths):
  for name,path in sorted(paths.items(),key=lambda x:len(x[1]),reverse=True):text=text.replace(path,'@'+name.upper())
  return text
 assert set(old['stages'])==set(data['stages'])
 for key,row in data['stages'].items():
  previous=old['stages'][key];assert [norm(x,data['paths']) for x in row['argv']]==[norm(x,old['paths']) for x in previous['argv']],('argv',key)
  ow=previous.get('wp',{});nw=row.get('wp',{})
  if ow.get('complete_export') and nw.get('complete_export'):assert {tuple(x) for x in ow['ids']}=={tuple(x) for x in nw['ids']},('goal identities',key)
  if (row['exit'],nw.get('valid'),nw.get('total'),nw.get('reason'))!=(previous['exit'],ow.get('valid'),ow.get('total'),ow.get('reason')):variance.append({'stage':key,'kind':'solver/export status','previous':{'exit':previous['exit'],'wp':ow},'actual':{'exit':row['exit'],'wp':nw}})
 allowed={x['function'] for rr in old['csv'].values() for x in rr if re.fullmatch(r'/tmp/__fc_machdep[^/]+\.dir',x['directory']) and x['file']=='__fc_builtin_macros.h'}
 def csv_key(x,paths,with_status=False):
  y=dict(x)
  if re.fullmatch(r'/tmp/__fc_machdep[^/]+\.dir',y['directory']):
   assert y['function'] in allowed and y['file']=='__fc_builtin_macros.h';y['directory']='@FC_BUILTIN_DIR'
  return tuple(norm(y[k],paths) for k in ['directory','file','line','function','property kind']+(['status'] if with_status else [])+['property'])
 for key in set(old['csv'])|set(data['csv']):
  if key not in old['csv'] or key not in data['csv']:variance.append({'stage':key,'kind':'missing CSV','old_present':key in old['csv'],'new_present':key in data['csv']});continue
  left=collections.Counter(csv_key(x,old['paths']) for x in old['csv'][key]);right=collections.Counter(csv_key(x,data['paths']) for x in data['csv'][key]);assert left==right,('CSV six-field identities/multiplicity',key)
  if collections.Counter(csv_key(x,old['paths'],True) for x in old['csv'][key])!=collections.Counter(csv_key(x,data['paths'],True) for x in data['csv'][key]):variance.append({'stage':key,'kind':'genuine CSV status variance; raw seven-column rows retained'})
 data['fresh_comparison']={'expected_sha256':H(a.expected),'variances':variance,'raw_statuses_preserved':True,'builtin_directory_function_allowlist':sorted(allowed)}
(O/'results.json').write_text(json.dumps(data,indent=2)+'\n');os.sync();print(json.dumps(data['totals']))
