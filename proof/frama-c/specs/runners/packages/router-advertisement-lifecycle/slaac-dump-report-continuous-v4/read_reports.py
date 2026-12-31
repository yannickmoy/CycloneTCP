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
TARGETS=['slaacDumpConfig']
HELPERS=['osSuspendAllTasks','osResumeAllTasks','swapInt16','swapInt32','ipv6AddrToString']
WRAPPERS=['proofDump','proofDumpNull','proofDumpMissingInterface','proofDumpMissingAddress','proofDumpMissingPrefixLength','proofDumpMissingMtu','proofDumpFalse','proofFormatter','proofFormatterFalse','slaacParseRouterAdv']
def read_stage(d,wrapper):
 s={'name':d.name,'wrapper_exit':wrapper['wrapper_exit'],'reports':{},'warnings':[],'wp_requested':False}
 status=d/'analysis.status.json';s['analysis_status']=json.loads(status.read_text()) if status.exists() else None
 command=d/'analysis.argv.json';s['actual_command']=json.loads(command.read_text()) if command.exists() else None
 if s['actual_command']:s['wp_requested']='-wp' in s['actual_command']['argv']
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
  actual_args=s['actual_command']['argv'] if s['actual_command'] else []
  expected=actual_args[actual_args.index('-wp-fct')+1] if '-wp-fct' in actual_args else None
  assert not goals or (expected and all(g['function']==expected for g in goals)),(d,expected)
  complete=wrapper['wrapper_exit']==0 and (d/'reuse-run.json').exists() and s['analysis_status']=={'returncode':0} and bool(goals) and scheduled==[len(goals)]
  if (d/'reuse-run.json').exists():
   receipt=json.loads((d/'reuse-run.json').read_text())
   assert receipt['mode']=='verified-original-body-materialization-reuse' and receipt['catalog_normalization_rerun'] is False and receipt['saved_state_loaded'] is False
   assert receipt['reviewed'] is False and receipt['accepted'] is False and receipt['certified'] is False
   assert receipt['analysis']==s['analysis_status']
   if s['analysis_status']=={'returncode':0}:assert receipt['dependencies_equal'] is True
   for stem in ['reuse-inputs']:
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
 for phase,n in [('assess1',12),('final1',12),('controls1',9),('callers1',3)]:
  statuses=json.loads((e/phase/'stages.json').read_text());assert len(statuses)==n and len({x['name'] for x in statuses})==n
  result['phases'][phase]=[read_stage(e/phase/s['name'],s) for s in statuses]
 for p in sorted(e.glob('*-full/freeze.json')):
  x=json.loads(p.read_text());before=json.loads((p.parent/'inputs-before.json').read_text());after=json.loads((p.parent/'inputs-after.json').read_text());assert x['unchanged']==(before==after)
  if p.parent.name!='baseline1-full':assert x['unchanged'],p
  result['freezes'][p.parent.name]={'freeze_sha256':sha(p),'unchanged':x['unchanged'],'count':len(before),'exit':json.loads((p.parent/'status.json').read_text())['exit']}
 labels={'proofDumpNull':'reached_context','proofDumpMissingInterface':'reached_interface_pointer','proofDumpMissingAddress':'reached_addresses','proofDumpMissingPrefixLength':'reached_prefix_lengths','proofDumpMissingMtu':'reached_mtu'}
 for s in result['phases']['controls1']:
  name=s['name'];rows=s['reports'].get('eva-properties.csv',{}).get('selected_rows',[]);d=e/'controls1'/name;log=(d/'analysis.log').read_text(errors='replace') if (d/'analysis.log').exists() else '';alarms=list(re.finditer(r'\[eva:alarm\]',log));first=log[alarms[0].start():(alarms[1].start() if len(alarms)>1 else alarms[0].start()+1400)] if alarms else ''
  if name in labels:
   label=labels[name];intended=[r for r in rows if r['function']==name and label+':' in r['property']];bad=[r for r in intended if r['status']=='Invalid or unreachable'];effective=s['analysis_status']=={'returncode':0} and bool(bad) and label in first
   result['controls'].append({'name':name,'label':label,'effective':effective,'intended_rows':intended,'first_alarm':first,'log_sha256':s['analysis_log_sha256'],'qualification':'Reached candidate-precondition control only when intended first alarm matches; earlier unknown/bottom paths remain ineffective.'})
  elif name.startswith('false-wp-'):
   goals=[k for k in s['wp']['keys'] if 'false_control' in k[0] or 'false_control' in k[2]];opened=[g for g in s['wp']['open'] if 'false_control' in g['goal'] or 'false_control' in g['property']]
   result['controls'].append({'name':name,'effective':s['wp']['classification']=='completed_nonempty' and bool(goals) and len(opened)==len(goals),'named_false_goals':goals,'named_open_goals':opened})
  else:
   fn=name[len('false-eva-'):];bad=[r for r in rows if r['function']==fn and r['property kind']=='postcondition' and 'false_control' in r['property'] and r['status']=='Invalid or unreachable'];m=re.search(r'\[eva:final-states\][ \t]*(?:\n[ \t]*)?Values at end of function '+re.escape(fn)+r':',log);block=re.split(r'\n\[',log[m.end():],maxsplit=1)[0] if m else '';reachable=m is not None and not re.search(r'BOTTOM|bottom|⊥|UNREACHABLE|unreachable|NON TERMINATING FUNCTION',block)
   result['controls'].append({'name':name,'effective':s['analysis_status']=={'returncode':0} and bool(bad) and 'false_control' in first and reachable,'intended_rows':bad,'first_alarm':first,'own_final_state':block,'nonbottom_target_exit':reachable,'qualification':'Earlier alarms or missing target exit prevent efficacy; no native/other-profile control transfer.'})
 for phase,rows in result['phases'].items():
  result.setdefault('accounting',{})[phase]={'wp_classifications':dict(collections.Counter(s['wp']['classification'] for s in rows)),'csv_files':sum(len(s['reports']) for s in rows),'literal_rows':sum(v['literal_rows'] for s in rows for v in s['reports'].values()),'no_goal_union_across_modes':True}
 result['model_qualifications']=['Typed model and original libc recognition retained; unresolved variadic, alias/union/alignment/initialization and actual helper effects are not hidden','Materialization reused only after exact checked setup, per-stage hash/dependency checks, fresh original-C import process; catalog normalization not rerun each stage','Eva initial-state display suppressed prospectively; final states, alarms and all seven-column properties retained','Default/explicit Why3 config union, actual runtime/toolchain/SDK/Python/ELF captured; baseline Git-index failure remains qualified separately','Readonly partially initialized contexts admitted only with all reached fields initialized; no full-object padding guarantee','No whole-context frame, formatted-string initialization bridge, general stdio/RTOS guarantee or ordinary ParseRouterAdv closure inferred']
 result['model_qualifications'].append('swapInt32 is absent from the actual formatter callgraph; the context schedule does not establish that helper was reached, regardless of emitted WP goals')
 result['baseline_qualification']=json.loads((e/'baseline1-profile-qualification.json').read_text())
 (out/'result.json').write_text(json.dumps(result,indent=2)+'\n');os.sync();print(json.dumps(result['accounting'],indent=2))
if __name__=='__main__':main()
