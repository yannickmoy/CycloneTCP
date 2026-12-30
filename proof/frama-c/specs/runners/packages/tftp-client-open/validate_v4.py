"""Read-only explicit-phase validator; incomplete exports remain diagnostics."""
import argparse,pathlib,json,sys,hashlib,re,collections,shlex
sys.dont_write_bytecode=True
from csv_properties import read_report
p=argparse.ArgumentParser();p.add_argument('--assets',type=pathlib.Path,required=True);p.add_argument('--baseline',type=pathlib.Path,required=True);p.add_argument('--phase',type=pathlib.Path,action='append',required=True);p.add_argument('--sdk',type=pathlib.Path,action='append',required=True);p.add_argument('--label',action='append',required=True);p.add_argument('--runtime',type=pathlib.Path,action='append',required=True);p.add_argument('--out',type=pathlib.Path,required=True);z=p.parse_args();A=z.assets.resolve();B=z.baseline.resolve();O=z.out.resolve();O.mkdir();J=lambda p:json.loads(p.read_text());cache={}
def H(p):
 p=pathlib.Path(p);s=p.stat();key=(str(p),s.st_size,s.st_mtime_ns,s.st_ctime_ns)
 if key not in cache:cache[key]=hashlib.sha256(p.read_bytes()).hexdigest()
 return cache[key]
assert len(z.phase)==len(z.sdk)==len(z.runtime)==len(z.label);summary={'reviewed':False,'accepted':False,'certified':False,'phases':{},'baseline':{'fingerprint':H(B/'run-inputs.json'),'sdk_fingerprint':J(B/'run-inputs.json')['fingerprint'].get('sdk_input_sha256')}};goals={};CSV={};allcmd=[]
for P,S,T,label in zip(z.phase,z.sdk,z.runtime,z.label):
 P=P.resolve();S=S.resolve();T=T.resolve();assert J(T/'freeze.json')['unchanged'] and J(T/'status.json')['exit']==0;rt=J(T/'inputs-before.json');assert rt==J(T/'inputs-after.json') and all(H(f)==h for f,h in rt.items());st=J(P/'status.json');ost=J(S/'status.json');assert st['inputs_unchanged']and ost['child_exit']==0 and ost['inputs_unchanged'];captures={}
 for d,stems in [(P,['inputs','models']),(S,['inputs','sdk','installed'])]:
  for stem in stems:
   x=J(d/(stem+'-before.json'));assert x and x==J(d/(stem+'-after.json'))and all(H(f)==h for f,h in x.items());captures[str(d)+'/'+stem]={'files':len(x),'before':H(d/(stem+'-before.json')),'after':H(d/(stem+'-after.json'))}
   if stem in ['models','installed']:assert len(x)==751
   if stem=='sdk':assert len(x)==32376
 inv=J(P/'invocation.json');D=pathlib.Path(inv['argv'][inv['argv'].index('--assets')+1]).resolve();M=J(D/'source-lineage.json');assert inv['catalog_sha256']==H(D/'catalog.json');wrapped=J(S/'child-argv.json');python_args=wrapped[1:];python_flags=[]
 if python_args and python_args[0]=='-B':python_flags=['-B'];python_args=python_args[1:]
 assert python_args==inv['argv'][1:];summary.setdefault('python_invocation_binding',{})[str(P)]={'actual_outer_argv':wrapped,'inner_sys_argv':inv['argv'],'interpreter_flags':python_flags,'qualification':'Python removes its -B switch from sys.argv; outer argv is preserved verbatim.'};cs=J(P/'commands.json');assert st['commands']==len(cs)and st['failed_commands']==[c['name']for c in cs if c['exit']!=0];mode=inv['phase'];assert label not in summary['phases'];assert mode==({'initial-native':'native','final-native':'native'}.get(label,label));F=['proofOpenAvailable','proofOpenFull','proofFileAbsent','proofFileNullName','proofFileReadReady','proofFileWriteReady','proofFileRejected','proofFileFull']
 if mode.startswith('final'):F+=['proofFileLongRead','proofFileLongWrite']
 if mode.endswith('eva'):assert [c['name']for c in cs]==[f+'-eva'for f in F]
 if mode.endswith('wp'):
  expected=(['helper-'+x for x in ['locks','clock-events','ports','window','tcp-fallback','allocator','open-setters','socket-close','connection','udp-receive','socket-receive']]+['false-targets','missing']+[f+'-modular'for f in F] if mode=='assess-wp' else ['false-targets'])+['tftpClientOpenConnection-independent','tftpClientOpenFile-independent']
  actual=[c['name']for c in cs];assert actual[:len(expected)]==expected
  for f in F:
   name=f+'-combined'
   assert (name in actual) != (P/(name+'-skipped.json')).exists()
  assert all(n in expected+[f+'-combined'for f in F]for n in actual)
 if '--imports'in inv['argv']:
  imp=pathlib.Path(inv['argv'][inv['argv'].index('--imports')+1]).resolve();con=J(imp/'consumption.json');assert con['source_body_tokens_unchanged']and all(x['normalized_interface_equal']for x in con['matched']);assert H(imp/'contracts.acsl')==con['contracts_sha256'];assert all(H(k)==h for k,h in con['view_inputs'].items());assert J(imp/'status.json')['inputs_unchanged'];summary.setdefault('imported_consumption',{})[mode]={'directory':str(imp),'sha256':H(imp/'consumption.json'),'contracts_sha256':H(imp/'contracts.acsl'),'effective_interfaces':con['matched'],'sizeof_typedef_audit':con['sizeof_typedef_audit']}
 pr={'output':str(P),'assets':str(D),'capture':captures,'runtime_capture':{'path':str(T),'before_sha256':H(T/'inputs-before.json'),'after_sha256':H(T/'inputs-after.json'),'count':len(rt),'scope_sha256':H(T/'capture-scope.json')},'wp':{},'eva':{},'warnings':{},'csv':{}};summary['phases'][label]=pr
 for c in cs:
  n=c['name'];d=P/n;cmd=c['argv'];assert c==J(d/'status.json')and cmd==J(d/'argv.json')and (d/'command.txt').read_text()==shlex.join(cmd)+'\n';fi=J(d/'actual-inputs-before.json');assert fi==J(d/'actual-inputs-after.json')and all(H(f)==h for f,h in fi.items());raw=(d/'command.log').read_text();allcmd.append({'phase':str(P),**c,'log_sha256':H(d/'command.log')});pr['warnings'][n]=['\n'.join(raw.splitlines()[i:i+6])for i,l in enumerate(raw.splitlines())if re.search(r'Warning:|warning:|unsound|unsupported|skipp|error:|Fatal|User Error|assigns:missing',l,re.I)]
  if '-acsl-import' in cmd:
   assert '--imports' in inv['argv']; sidecar=imp/('false-contracts.acsl' if n=='false-targets' else 'contracts.acsl');assert cmd[cmd.index('-acsl-import')+1]==str(sidecar)
   basecmd=shlex.split((B/'tftp__tftp_client.c/tftpClientOpenFile/command.txt').read_text());basecmd=basecmd[:basecmd.index('-then')]
   strategy=[str((pathlib.Path.cwd()/x).resolve())for x in basecmd if x.endswith('.c')and 'strategies.c'in x]
   expected_c=[str(imp/'imported'/rel.replace('.c','-unit.c'))for rel in M['units']]+strategy
   if n=='missing':expected_c+=[str(D/'negative.c')]
   elif n.endswith(('-modular','-eva')):expected_c+=[str(D/'callers.c')]
   assert [x for x in cmd if x.endswith('.c')]==expected_c,(n,'ordered formal source census')
   assert all(str(pathlib.Path(f).resolve())in J(P/'inputs-before.json')for f in expected_c)
  elif '-load' in cmd:
   assert not any(x.endswith('.c')for x in cmd);ctx=pathlib.Path(cmd[cmd.index('-load')+1]);e=pathlib.Path(inv['argv'][inv['argv'].index('--eva')+1]);assert ctx==e/(n.removesuffix('-combined')+'-eva.sav')and str(ctx)in J(P/'inputs-before.json')
  if mode=='native' and n.endswith('-build'):
   view=n.removesuffix('-build');expected_c=[str(D/'native.c'),str(D/'backends.c')]+[str(D/view/(rel if rel=='core/net_misc.c' else rel.replace('.c','-unit.c')))for rel in M['units']if rel!='core/net.c'];assert [x for x in cmd if x.endswith('.c')]==expected_c,(n,'ordered native source census');assert all(str(pathlib.Path(f).resolve())in J(P/'inputs-before.json')for f in expected_c)
  if '-wp'in cmd:
   if mode=='final-wp' and n=='false-targets':assert cmd[cmd.index('-wp-prop')+1]=='false_post'
   assert cmd[cmd.index('-wp-model')+1]=='Typed'and cmd[cmd.index('-wp-par')+1]=='1'and cmd[cmd.index('-wp-timeout')+1]=='1';jp=pathlib.Path(cmd[cmd.index('-wp-report-json')+1]);rec={'complete':False,'exit':c['exit'],'timeout':c['timeout'],'selected':cmd[cmd.index('-wp-fct')+1].split(','),'console_scheduled':re.findall(r'\[wp\] (\d+) goals? scheduled',raw)}
   if jp.exists():
    rec['json_sha256']=H(jp)
    try:g=J(jp)
    except ValueError:g=None
    if c['exit']==0 and not c['timeout']and isinstance(g,list)and g:
     assert all(type(x.get('passed'))is bool and all(isinstance(x.get(k),str)for k in ['goal','function','property'])and isinstance(x.get('behavior',''),str)for x in g);k2=[(x['goal'],x.get('behavior',''))for x in g];k4=[(*a,x['function'],x['property'])for a,x in zip(k2,g)];assert len(g)==len(set(k2))==len(set(k4));assert all(x['passed']==(x.get('verdict')=='valid')for x in g)and all(x['function']in rec['selected']for x in g);rec['console_matches_export']=str(len(g))in rec['console_scheduled'];rec.update(complete=True,total=len(g),valid=sum(x['passed']for x in g),rte=sum('_rte_'in x['goal']for x in g),unproved=[x for x in g if not x['passed']],functions_without_goals=sorted(set(rec['selected'])-set(x['function']for x in g)));goals[label+'/'+n]=k4;rec['by_function']={fn:{'total':sum(x['function']==fn for x in g),'valid':sum(x['function']==fn and x['passed']for x in g)}for fn in sorted({x['function']for x in g})}
     if n.startswith('false'):
      rec['false_control']=[x for x in g if 'false_post'in x['property']];assert set(x['function']for x in rec['false_control'])==set(M['targets']);rec['false_control_valid']=sum(x['passed']for x in rec['false_control']);rec['false_by_function']={fn:{'pieces':sum(x['function']==fn for x in rec['false_control']),'valid_pieces':sum(x['function']==fn and x['passed']for x in rec['false_control']),'whole_false_post_proved':all(x['passed']for x in rec['false_control']if x['function']==fn)}for fn in M['targets']};rec['false_control_classification']='A complete function false post closed: ineffective control requiring scope/model review' if any(x['whole_false_post_proved']for x in rec['false_by_function'].values()) else 'Neither whole false post proved. Individual Valid split-path pieces may be infeasible or contract-pruned; their aggregate alone is not an unsoundness finding.'
     if n=='missing':rec['requirements']=[x for x in g if 'requires'in x['property']or'_requires'in x['goal']]
    else:rec['diagnostic']='Empty/malformed/failed-command export is nonpositive.'
   else:rec['diagnostic']='No JSON export; nonpositive.'
   if n in ['proofFileAbsent-modular','proofFileNullName-modular','proofFileReadReady-modular','proofFileWriteReady-modular']:
    formulas=[]
    for gp in sorted((P/(n+'-goals')).rglob('*.ae')):
     text=gp.read_text()
     if 'goal wp_goal : false' in text:formulas.append({'path':str(gp),'sha256':H(gp),'literal':'goal wp_goal : false'})
    rec['constant_false_formula_diagnostic']={'exports':formulas,'missing_active_assigns_warning':"No assigns for (at least) 'active'"in raw,'qualification':'The actual NULL and already-ready branches do not write caller-visible state, but the modular interface lacks a bounded active frame. A literal false exported caller frame is an abstraction gap, not simply insufficient solver time. No false formula is accepted as a theorem.'}
   pr['wp'][n]=rec
  if '-report-csv'in cmd:
   cp=pathlib.Path(cmd[cmd.index('-report-csv')+1])
   if cp.exists():
    try:rows,meta=read_report(cp)
    except(AssertionError,UnicodeError)as e:
     if c['exit']==0 and not c['timeout']:raise
     rows=[];meta={'raw_sha256':H(cp),'rows':None,'failure':str(e)}
    relevant=set(f for fs in M['selected'].values()for f in fs);relevant.update(re.findall(r'(?m)^void (\w+)\(', (D/'callers.c').read_text()+(D/'negative.c').read_text()));sr=[x for x in rows if x['function']in relevant];meta.update(selected_rows=sr,statuses=dict(collections.Counter(x['status']for x in sr)),from_rows=[x for x in sr if x['property kind']=='from clause']);pr['csv'][n]=meta;CSV[str(cp)]=meta
  if n.endswith('-eva'):pr['eva'][n]={'completed':c['exit']==0 and not c['timeout'],'exit':c['exit'],'qualification':'Finite caller body; Dead successors excluded. Missing backend bodies/candidate helper guarantees not closed.'}
 if mode=='native':
  native={};by={x['name']:x for x in cs};modes=['open-null','open-readonly','file-invalid','file-readonly','open-socket','file-socket','open-network','file-name','false-open','false-file']
  assert [c['name']for c in cs]==[v+'-'+n for v in ['original','candidate']for n in ['build','nm','ldd','positive']]+modes
  for view in ['original','candidate']:
   assert all(by[view+'-'+x]['exit']==0 and not by[view+'-'+x]['timeout'] for x in ['build','nm','ldd','positive'])
   symbols=(P/(view+'-nm')/'command.log').read_text();assert 'libc.so' in (P/(view+'-ldd')/'command.log').read_text()
   required=['tftpClientOpenConnection','tftpClientOpenFile','tftpClientCloseConnection','socketOpenEx','socketAllocate','socketSetInterface','socketSetTimeout','socketReceiveFrom','udpReceiveDatagram','osWaitForEvent','osResetEvent','netLock','netUnlock','osGetSystemTime','netGenerateRandRange','tcpKillOldestConnection']
   assert all(re.search(r'\b'+fn+r'$',symbols,re.M)for fn in required)
   output=(P/(view+'-positive')/'command.log').read_text();checks=int(re.search(r'checks=(\d+)',output)[1]);assert checks==(1678 if label=='final-native' else 1686)
   observations=[tuple(map(int,m))for m in re.findall(r'(?:ignored-send|request-error) mode=(\d+) direct=(\d+) actual=(\d+) state=(\d+) block=(\d+)',output)]
   assert observations==([(i,2,2,0,0)for i in range(4)] if label=='final-native' else [(0,2,221,1,1),(1,2,221,2,0),(2,2,221,1,1),(3,2,221,2,0)])
   native[view]={'checks':checks,'ignored_send_observations':observations,'symbols':required,'nm_sha256':H(P/(view+'-nm')/'command.log'),'ldd_sha256':H(P/(view+'-ldd')/'command.log'),'qualification':'Finite allocation/readonly/error observations; actual complete transport paths and arbitrary callbacks excluded by abort-only backends.'}
  sites={'open-null':('tftp/tftp_client_misc-unit.c','tftpClientCloseConnection','if(context->socket != NULL)'),
   'open-readonly':('tftp/tftp_client_misc-unit.c','tftpClientOpenConnection','context->socket = socketOpenEx(context->netContext, SOCKET_TYPE_DGRAM, SOCKET_IP_PROTO_UDP);'),
   'file-invalid':('tftp/tftp_client-unit.c','tftpClientOpenFile','if(context->state == TFTP_CLIENT_STATE_CLOSED)'),
   'file-readonly':('tftp/tftp_client-unit.c','tftpClientOpenFile','context->state = TFTP_CLIENT_STATE_CLOSED;'),
   'open-socket':('core/socket-unit.c','socketClose','netLock(socket->netContext);'),
   'file-socket':('core/socket-unit.c','socketClose','netLock(socket->netContext);'),
   'open-network':('core/net-unit.c','netLock','osAcquireMutex(&context->mutex);'),
   'file-name':('tftp/tftp_client_misc-unit.c','tftpClientSendRrqPacket','m = osStrlen(filename);')}
  from source_span import function_span
  native['controls']={}
  for n in modes:
   text=(P/n/'command.log').read_text();assert by[n]['exit']!=0 and not by[n]['timeout'];rec={'exit':by[n]['exit'],'raw_log':text,'log_sha256':H(P/n/'command.log')};native['controls'][n]=rec
   if n.startswith('false-'):
    m=re.search(r'check \d+ line (\d+)',text);assert m;nline=int(m[1]);literal=(D/'native.c').read_text().splitlines()[nline-1];assert n in literal and 'CHECK(' in literal;rec.update(classification='deliberately false native oracle',line=nline,literal=literal,source_sha256=H(D/'native.c'));continue
   rel,fn,expected=sites[n];file=D/'candidate'/rel;m=re.search(re.escape(str(file))+r':(\d+)',text);assert m;(line,)=map(int,m.groups());lines=file.read_text().splitlines();literal=lines[line-1].strip();lo,hi=function_span(file.read_text(),fn);assert lo<=line<=hi
   # The OpenConnection assignment spans two literal source lines.
   actual=' '.join(x.strip()for x in lines[line-1:line+1])if n=='open-readonly'else literal
   assert actual==expected,(n,actual,expected)
   top=next(x.strip()for x in text.splitlines()if re.match(r'\s*#0 ',x));assert '__strlen_'in top and 'READ memory access'in text if n=='file-name'else str(file)+':'+str(line)in top
   rec.update(classification='excluded entry storage'if n in ['open-null','open-readonly','file-invalid']else'admitted unsafe candidate-domain witness',first_fault={'top':top,'source':str(file),'source_sha256':H(file),'function':fn,'line':line,'literal':actual,'qualification':'First fault is libc strlen READ; exact actual project call site retained, no width/heap geometry inferred.'if n=='file-name'else'Exact first NULL/misaligned member or protected store; no unreported access width/region inferred.'})
  summary.setdefault('native_by_phase',{})[label]=native
  if label=='final-native':summary['native']=native
assert summary['imported_consumption']['final-eva']==summary['imported_consumption']['final-wp'];final=summary['phases'];assert 'final-eva'in final and 'final-wp'in final and final['final-eva']['assets']==final['final-wp']['assets'];assert all(f+'-independent'in final['final-wp']['wp']for f in ['tftpClientOpenConnection','tftpClientOpenFile']);summary['totals']={'phases':len(final),'initial_support_only':True,'argv':len(allcmd),'complete_wp':sum(q['complete']for x in final.values()for q in x['wp'].values()),'incomplete_wp':sum(not q['complete']for x in final.values()for q in x['wp'].values()),'completed_eva':sum(q['completed']for x in final.values()for q in x['eva'].values()),'failed_eva':sum(not q['completed']for x in final.values()for q in x['eva'].values()),'csv_files':len(CSV),'csv_rows':sum(x['rows']or 0 for x in CSV.values())}
for name,obj in [('summary.json',summary),('actual-argv.json',allcmd),('goal-identities.json',goals),('literal-csv-reports.json',CSV)]: (O/name).write_text(json.dumps(obj,indent=2)+'\n')
print(json.dumps(summary['totals']))
