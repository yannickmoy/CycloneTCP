"""Read-only raw accounting. No synthetic prover report or acceptance decision."""
import argparse,pathlib,json,hashlib,re,collections,os
H=['directory','file','line','function','property kind','status','property']
NIC_CONTINUATIONS=['∀ ℤ k; 0 ≤ k < (interface->netContext)->numInterfaces ∧ nicLogicalReached(interface, node, k) ⇒ \\valid_read((char *)(&node->macAddr) + (0 .. 5)) ∧ \\initialized((char *)(&node->macAddr) + (0 .. 5))', '∀ ℤ k; 0 ≤ k < (interface->netContext)->numInterfaces ∧ nicLogicalReached(interface, node, k) ∧ nicLogicalZero(node) ⇒ \\valid_read(&node->parent) ∧ \\initialized(&node->parent) ∧ (node->parent ≡ \\null ∨ \\object_pointer(node->parent))']
NIC_HEAD='∀ struct _NetInterface *node;'
NIC_KINDS={('nicGetLogicalInterface','precondition'),('slaacParsePrefixInfoOption','precondition of nicGetLogicalInterface'),('slaacGenerateLinkLocalAddr','precondition of nicGetLogicalInterface')}
def sha(p):return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()
def csv_rows(p):
 raw=p.read_text();lines=raw.splitlines();assert lines and lines[0].split('\t')==H,(p,'header');rows=[];continuations=[]
 for n,line in enumerate(lines[1:],2):
  cells=line.split('\t')
  if len(cells)==7:rows.append(cells)
  else:
   assert len(cells)==1 and rows,(p,n,line)
   behavior=rows[-1][4] in ['complete behaviors','disjoint behaviors'] and re.fullmatch(r' [A-Za-z_][A-Za-z_0-9]*(?:, [A-Za-z_][A-Za-z_0-9]*)*',line)
   nic=tuple(rows[-1][3:5]) in NIC_KINDS and rows[-1][6]==NIC_HEAD and line in NIC_CONTINUATIONS
   assert behavior or nic,(p,n,line)
   rows[-1][6]+='\n'+line;continuations.append({'line':n,'literal':line})
 assert '\n'.join(['\t'.join(H)]+['\t'.join(x) for x in rows])+'\n'==raw,p
 return rows,continuations
TARGETS=['ipv6SkipExtensionHeaders','ipv6ParseOptions']
HELPERS=['netBufferAt','netBufferGetLength','swapInt16','swapInt32']
WRAPPERS=['skipEmpty','optionsEmpty','skipActive','optionsActive','helperAt','helperLength','helperSwap','falseSkip','falseOptions','falseAt','falseLength','negativeCountPointer','negativeCountInit','negativeSingle','negativePayload','negativeInitialized','negativeOutputs','negativeOutputSeparation','negativeAction','negativeAncillarySeparation','negativeWrap','laterChunkChallenge','ipv6ParseHopByHopOptHeader','ipv6ParseDestOptHeader','icmpv6SendErrorMessage']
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
 receipt=d/'reuse-run.json';before=d/'reuse-inputs-before.json';after=d/'reuse-inputs-after.json'
 s['inner_capture']={'receipt_present':receipt.is_file(),'before_sha256':sha(before) if before.exists() else None,'after_sha256':sha(after) if after.exists() else None,'unchanged':json.loads(before.read_text())==json.loads(after.read_text()) if before.exists() and after.exists() else None}
 if wrapper['wrapper_exit']==0:
  assert s['inner_capture']['receipt_present'] and s['inner_capture']['unchanged'] is True,(d,'completed wrapper missing stable inner capture')
 s['announced_goal_counts']=[int(n) for n in re.findall(r'\[wp\] (\d+) goals? scheduled',text)]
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

