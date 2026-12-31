"""Read-only raw accounting. No synthetic prover report or acceptance decision."""
import argparse,pathlib,json,hashlib,re,collections,os
H=['directory','file','line','function','property kind','status','property']
def sha(p):return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()
def csv_rows(p):
 raw=p.read_text();lines=raw.splitlines();assert lines and lines[0].split('\t')==H,(p,'header');rows=[];continuations=[]
 for n,line in enumerate(lines[1:],2):
  cells=line.split('\t')
  if len(cells)==7:rows.append(cells)
  else:
   assert len(cells)==1 and rows,(p,n,line)
   assert rows[-1][4] in ['complete behaviors','disjoint behaviors'] and re.fullmatch(r' [A-Za-z_][A-Za-z_0-9]*(?:, [A-Za-z_][A-Za-z_0-9]*)*',line),(p,n,line)
   rows[-1][6]+='\n'+line;continuations.append({'line':n,'literal':line})
 assert '\n'.join(['\t'.join(H)]+['\t'.join(x) for x in rows])+'\n'==raw,p
 return rows,continuations
TARGETS=['slaacInit','slaacStop']
HELPERS=['osAcquireMutex','osReleaseMutex','netLock','netUnlock','slaacGetDefaultSettings']
WRAPPERS=['proofSettings','proofLifecycle','proofMutex','proofLock','proofInit','proofStop','proofReadonlyEarly','proofNegative','proofFalseInit','proofFalseStop','proofFalseMutex','proofFalseSettings','proofFalseSeparation']
def read_stage(d,wrapper):
 s={'name':d.name,'wrapper_exit':wrapper['exit'],'reports':{},'warnings':[],'wp_requested':'-wp' in wrapper['argv']}
 status=d/'analysis.status.json';s['analysis_status']=json.loads(status.read_text()) if status.exists() else None
 command=d/'analysis.argv.json';s['actual_command']=json.loads(command.read_text()) if command.exists() else None
 def command_text(value):
  for old,new in [(str(d),'<stage>'),(str(d.parents[1]),'<evidence>'),(str(pathlib.Path.cwd()),'<project>'),(str(pathlib.Path.cwd().parent),'<snapshot>')]:value=value.replace(old,new)
  return value
 if s['actual_command'] is not None:
  record=s['actual_command'];assert set(record)=={'argv','cwd'} and isinstance(record['cwd'],str) and isinstance(record['argv'],list) and all(isinstance(x,str) for x in record['argv'])
  s['semantic_command']={'argv':[command_text(x) for x in record['argv']],'cwd':command_text(record['cwd'])}
 else:s['semantic_command']=None

 log=d/'analysis.log';s['analysis_log_sha256']=sha(log) if log.exists() else None
 if log.exists():
  text=log.read_text(errors='replace');s['warnings']=[x for x in text.splitlines() if re.search(r'\[(?:wp|kernel|eva)[^]]*\].*(?:Warning|Failure|Error)',x)]
 else:text=''
 p=d/'report.json';s['wp_export_sha256']=sha(p) if p.exists() else None
 if p.exists():
  goals=json.loads(p.read_text());assert isinstance(goals,list),p
  pairs=[];full=[]
  for g in goals:
   assert isinstance(g['passed'],bool) and g['passed']==(g['verdict']=='valid'),(p,g)
   assert all(isinstance(g[k],str) and g[k] for k in ['goal','property','function']),g
   assert isinstance(g.get('behavior',''),str),g
   assert not g.get('smoke',False),g
   pairs.append((g['goal'],g.get('behavior','')));full.append(tuple(g.get(k,'') for k in ['goal','behavior','property','function']))
  assert len(set(pairs))==len(pairs) and len(set(full))==len(full),p
  scheduled=[int(n) for n in re.findall(r'\[wp\] (\d+) goals? scheduled',text)]
  assert not scheduled or len(scheduled)==1,(p,scheduled)
  assert not scheduled or scheduled[0]==len(goals),(p,len(goals),scheduled)
  expected=d.name.split('-',1)[1] if d.name.startswith(('context-','independent-','modular-','ordinary-')) else ('proofFalse'+d.name.rsplit('-',1)[1] if d.name.startswith('false-wp-') else None)
  assert not goals or (expected and all(g['function']==expected for g in goals)),(d,expected)
  complete=wrapper['exit']==0 and (d/'run.json').exists() and s['analysis_status']=={'returncode':0} and bool(goals) and scheduled==[len(goals)]
  if (d/'run.json').exists():
   for stem in ['inputs','analysis-inputs']:
    assert json.loads((d/(stem+'-before.json')).read_text())==json.loads((d/(stem+'-after.json')).read_text()),(d,stem)
  s['wp']={'classification':'completed_nonempty' if complete else ('empty_not_certificate' if not goals else 'diagnostic_partial'),'passed':sum(g['passed'] for g in goals),'total':len(goals),'keys':full,'open':[g for g in goals if not g['passed']],'scheduled':scheduled}
 else:s['wp']={'classification':'missing_export' if s['wp_requested'] else 'not_requested','total':None,'passed':None,'keys':[],'open':[]}
 for name in ['eva-properties.csv','properties.csv']:
  p=d/name
  if not p.exists():continue
  rows,cont=csv_rows(p);counts=collections.Counter(tuple(x) for x in rows)
  selected=[dict(zip(H,x)) for x in rows if x[3] in TARGETS+HELPERS+WRAPPERS]
  def semantic(row):
   row=list(row)
   for source,replacement in [(str(d),'<stage>'),(str(d.parents[1]),'<evidence>'),(str(pathlib.Path.cwd()),'<project>')]:
    if row[0]==source or row[0].startswith(source+'/'):row[0]=replacement+row[0][len(source):];break
   return row
  s['reports'][name]={'raw_seven_column_rows':rows,'semantic_seven_column_rows':[semantic(x) for x in rows],'directory_normalization':'Exact captured stage/evidence/project directory prefixes only; all six other fields unchanged, no builtin-directory exception', 'sha256':sha(p),'literal_rows':len(p.read_text().splitlines())-1,'logical_rows':len(rows),'continuations':cont,'duplicate_keys':sum(n-1 for n in counts.values()),'selected_rows':selected,'selected_statuses':dict(collections.Counter(x['status'] for x in selected)),'selected_from':dict(collections.Counter(x['status'] for x in selected if x['property kind']=='from clause'))}
 return s

def main():
 p=argparse.ArgumentParser();p.add_argument('--evidence',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);a=p.parse_args();e=a.evidence.resolve();out=a.out.resolve();assert not out.exists() and 'specs' not in out.parts;out.mkdir()
 result={'reviewed':False,'accepted':False,'certified':False,'primary_targets':TARGETS,'support_helpers':HELPERS,'phases':{},'freezes':{},'controls':[]}
 for phase in ['assess1','final1','controls1','callers1']:
  statuses=json.loads((e/phase/'stages.json').read_text());assert len(statuses)=={'assess1':14,'final1':14,'controls1':16,'callers1':6}[phase];assert len({x['name'] for x in statuses})==len(statuses);result['phases'][phase]=[read_stage(e/phase/s['name'],s) for s in statuses]
 # Read every completed capture, retaining setup failures separately.
 for f in sorted(e.glob('*-full/freeze.json')):
  freeze=json.loads(f.read_text());parent=f.parent
  if parent.name.startswith('baseline'):
   result['freezes'][parent.name]={'unchanged':freeze['unchanged'],'qualification':'Historical diagnostic only; explicit baseline profile qualification required','freeze_sha256':sha(f)};continue
  assert freeze['unchanged'] and json.loads((parent/'inputs-before.json').read_text())==json.loads((parent/'inputs-after.json').read_text()),parent
  result['freezes'][parent.name]={'unchanged':freeze['unchanged'],'count':freeze['before_count'],'freeze_sha256':sha(f),'exit':json.loads((parent/'status.json').read_text())['exit']}
 labels=['reached_interface','reached_net','reached_flags','reached_callbacks','reached_net','context_settings_separation']
 for s in result['phases']['controls1']:
  name=s['name'];rows=s['reports'].get('eva-properties.csv',{}).get('selected_rows',[]);d=e/'controls1'/name;log=(d/'analysis.log').read_text(errors='replace') if (d/'analysis.log').exists() else '';alarms=list(re.finditer(r'\[eva:alarm\]',log));first=log[alarms[0].start():(alarms[1].start() if len(alarms)>1 else alarms[0].start()+1400)] if alarms else ''
  if name.startswith('negative-'):
   label=labels[int(name.split('-')[-1])];intended=[r for r in rows if label+':' in r['property'] and r['function']=='proofNegative'];bad=[r for r in intended if r['status']=='Invalid or unreachable'];effective=s['analysis_status']=={'returncode':0} and bool(bad) and label in first
   result['controls'].append({'phase':'controls1','name':name,'label':label,'effective':effective,'intended_rows':intended,'first_alarm':first,'log_sha256':s['analysis_log_sha256'],'qualification':'Candidate-precondition rejection; not an API safety theorem'})
  elif name.startswith('false-wp-'):
   goals=[k for k in s['wp']['keys'] if 'false_control' in k[0] or 'false_control' in k[2]];opens=[g for g in s['wp']['open'] if 'false_control' in g['goal'] or 'false_control' in g['property']]
   result['controls'].append({'phase':'controls1','name':name,'effective':s['wp']['classification']=='completed_nonempty' and bool(goals) and len(opens)==len(goals),'named_false_goals':goals,'named_open_goals':opens})
  elif name.startswith('false-eva-'):
   fn='proofFalse'+name.split('-')[-1];bad=[r for r in rows if r['function']==fn and r['property kind']=='postcondition' and 'false_control' in r['property'] and r['status']=='Invalid or unreachable'];state_match=re.search(r'\[eva:final-states\][ \t]*(?:\n[ \t]*)?Values at end of function '+re.escape(fn)+r':',log);state_block=(re.split(r'\n\[',log[state_match.end():],maxsplit=1)[0] if state_match else '');target_states=state_match is not None and not re.search(r'BOTTOM|bottom|⊥|UNREACHABLE|unreachable|NON TERMINATING FUNCTION',state_block);effective=s['analysis_status']=={'returncode':0} and bool(bad) and 'false_control' in first and target_states
   result['controls'].append({'phase':'controls1','name':name,'effective':effective,'intended_rows':bad,'first_alarm':first,'own_final_state_header_present':state_match is not None,'own_final_state_block':state_block,'nonbottom_target_exit':target_states,'qualification':'Reached early/finite wrapper false post only; inspect final state block and native witness, no stronger-domain consistency claim'})
  else:
   result['controls'].append({'phase':'controls1','name':name,'effective':False,'classification':'separate constructed ordinary-domain or separation diagnostic','selected_rows':rows,'first_alarm':first})
 native=e/'native1';identity=json.loads((native/'native-identity.json').read_text());stages=json.loads((native/'stages.json').read_text());assert len({x['name'] for x in stages})==len(stages);assert len(identity['definitions'])==14
 native_helpers=HELPERS;assert sorted(x for group in identity['selection'].values() for x in group)==sorted(TARGETS+native_helpers)
 positives={'early':'EARLY primary=6\n','init':'INIT primary=64\n','stop':'STOP primary=64\n','partial':'PARTIAL primary=2\n','readonly':'READONLY primary=2\n','helpers':'HELPERS direct=6\n','lifecycle':'LIFECYCLE constructed_primary=16\n'}
 aborts={'direct-link':'CALLBACK_LINK','direct-parse':'CALLBACK_PARSE','false-init':'FALSE_INIT','false-stop':'FALSE_STOP','false-settings':'FALSE_SETTINGS','false-mutex':'FALSE_MUTEX'}
 expected_native_names=set()
 for variant in ['original','candidate']:
  for source in identity['selection']:
   stem=source.replace('/','_')
   for kind in ['pp','deps','whole-strict','selected-strict','compile']:expected_native_names.add(variant+'-'+kind+'-'+stem)
   selected=native/(variant+'-selected-strict-'+stem)
   if json.loads((selected/'status.json').read_text())['exit']!=0:
    assert source=='CycloneTCP/core/net.c' and 'netDefaultContext' in (selected/'stderr.log').read_text() and 'unused-variable' in (selected/'stderr.log').read_text()
    name=variant+'-selected-qualified-'+stem;expected_native_names.add(name);assert json.loads((native/name/'status.json').read_text())['exit']==0
   compiled=native/(variant+'-compile-'+stem)
   if json.loads((compiled/'status.json').read_text())['exit']!=0:
    assert source=='CycloneTCP/core/net.c' and 'netDefaultContext' in (compiled/'stderr.log').read_text() and 'unused-variable' in (compiled/'stderr.log').read_text()
    name=variant+'-compile-qualified-'+stem;expected_native_names.add(name);assert json.loads((native/name/'status.json').read_text())['exit']==0
  for kind in ['fixture-deps','build','binary-ldd']+list(positives)+list(aborts):expected_native_names.add(variant+'-'+kind)
 assert expected_native_names=={x['name'] for x in stages}
 for variant in ['original','candidate']:
  for mode,text in positives.items():
   d=native/(variant+'-'+mode);assert json.loads((d/'status.json').read_text())['exit']==0;assert (d/'stdout.log').read_text()==text and (d/'stderr.log').read_bytes()==b''
  for mode,marker in aborts.items():
   d=native/(variant+'-'+mode);assert json.loads((d/'status.json').read_text())['exit']==-6;assert marker in (d/'stderr.log').read_text()
 for fn in TARGETS+native_helpers:
  assert identity['definitions']['original/'+fn]['definition_tokens_sha256']==identity['definitions']['candidate/'+fn]['definition_tokens_sha256']
 for variant in ['original','candidate']:
  runtime=json.loads((native/(variant+'-native-runtime.json')).read_text());before=json.loads((e/'native1-full/inputs-before.json').read_text());assert runtime['all_runtime_dependencies_in_before_capture']
  for dependency in runtime['dependencies']:assert before[dependency['path']]==dependency['sha256']
 import sys
 sys.path.insert(0,str(pathlib.Path.cwd()/'proof/frama-c'));import verify
 pp_tokens={}
 for variant in ['original','candidate']:
  for source in identity['selection']:
   pp=native/(variant+'-pp-'+source.replace('/','_'))/'stdout.log'
   pp_tokens[variant+'/'+source]=hashlib.sha256(json.dumps(verify.tokens(pp.read_text())).encode()).hexdigest()
 result['native']={'identity':identity,'stages':stages,'source_identity_file_sha256':sha(native/'native-identity.json'),'outputs_independently_checked':True,'full_preprocessing_token_hashes':pp_tokens}
 for phase,rows in result['phases'].items():
  result.setdefault('accounting',{})[phase]={'completed_nonempty':sum(x['wp']['classification']=='completed_nonempty' for x in rows),'empty':sum(x['wp']['classification']=='empty_not_certificate' for x in rows),'missing':sum(x['wp']['classification']=='missing_export' for x in rows),'wp_not_requested':sum(x['wp']['classification']=='not_requested' for x in rows),'csv_files':sum(len(x['reports']) for x in rows),'no_goal_sum_across_modes_or_profiles':True}
 result['runtime_provenance']='Prospective copied integrated runtime_inputs and full source/runtime/shares/SDK freezes, including Python bytecode and actual binary ELF dependencies. Baseline Git-index changes separately qualified; no historical coverage upgrade.'
 result['baseline_qualification']=json.loads((e/'baseline2-profile-qualification.json').read_text())
 result['outer_default_config_qualification']=json.loads((e/'outer-default-config-qualification.json').read_text())
 result['preparation_history']=json.loads((e/'native-fixture-correction.json').read_text())
 (out/'result.json').write_text(json.dumps(result,indent=2)+'\n');os.sync();print(json.dumps(result['accounting'],indent=2))
if __name__=='__main__':main()
