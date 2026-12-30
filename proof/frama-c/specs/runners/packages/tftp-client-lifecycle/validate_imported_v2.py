"""Read-only explicit-phase validator; incomplete exports remain diagnostics."""
import argparse,pathlib,json,sys,hashlib,re,collections,shlex
sys.dont_write_bytecode=True
from csv_properties import read_report
p=argparse.ArgumentParser();p.add_argument('--assets',type=pathlib.Path,required=True);p.add_argument('--baseline',type=pathlib.Path,required=True);p.add_argument('--phase',type=pathlib.Path,action='append',required=True);p.add_argument('--sdk',type=pathlib.Path,action='append',required=True);p.add_argument('--out',type=pathlib.Path,required=True);z=p.parse_args();A=z.assets.resolve();B=z.baseline.resolve();O=z.out.resolve();O.mkdir();J=lambda p:json.loads(p.read_text());cache={}
def H(p):
 p=pathlib.Path(p);s=p.stat();key=(str(p),s.st_size,s.st_mtime_ns,s.st_ctime_ns)
 if key not in cache:cache[key]=hashlib.sha256(p.read_bytes()).hexdigest()
 return cache[key]
assert len(z.phase)==len(z.sdk);summary={'reviewed':False,'accepted':False,'certified':False,'phases':{},'baseline':{'fingerprint':H(B/'run-inputs.json'),'sdk_fingerprint':J(B/'run-inputs.json')['fingerprint'].get('sdk_input_sha256')}};goals={};CSV={};allcmd=[]
for P,S in zip(z.phase,z.sdk):
 P=P.resolve();S=S.resolve();st=J(P/'status.json');ost=J(S/'status.json');assert st['inputs_unchanged']and ost['child_exit']==0 and ost['inputs_unchanged'];captures={}
 for d,stems in [(P,['inputs','models']),(S,['inputs','sdk','installed'])]:
  for stem in stems:
   x=J(d/(stem+'-before.json'));assert x and x==J(d/(stem+'-after.json'))and all(H(f)==h for f,h in x.items());captures[str(d)+'/'+stem]={'files':len(x),'before':H(d/(stem+'-before.json')),'after':H(d/(stem+'-after.json'))}
   if stem in ['models','installed']:assert len(x)==751
   if stem=='sdk':assert len(x)==32376
 inv=J(P/'invocation.json');D=pathlib.Path(inv['argv'][inv['argv'].index('--assets')+1]).resolve();M=J(D/'source-lineage.json');assert inv['catalog_sha256']==H(D/'catalog.json');wrapped=J(S/'child-argv.json');python_args=wrapped[1:];python_flags=[]
 if python_args and python_args[0]=='-B':python_flags=['-B'];python_args=python_args[1:]
 assert python_args==inv['argv'][1:];summary.setdefault('python_invocation_binding',{})[str(P)]={'actual_outer_argv':wrapped,'inner_sys_argv':inv['argv'],'interpreter_flags':python_flags,'qualification':'Python removes its -B switch from sys.argv; outer argv is preserved verbatim.'};cs=J(P/'commands.json');assert st['commands']==len(cs)and st['failed_commands']==[c['name']for c in cs if c['exit']!=0];mode=inv['phase'];assert mode not in summary['phases'];F=['proofInitNull','proofInit','proofCloseNull','proofCloseReadonly','proofCloseUdp','proofDeinit','proofCloseFile']
 if mode.endswith('eva'):assert [c['name']for c in cs]==[f+'-eva'for f in F]
 if mode.endswith('wp'):
  expected=(['helper-accessor','helper-locks','helper-socket','original-targets','false-targets','missing']+[f+'-modular'for f in F]if mode=='assess-wp'else(['helper-accessor','helper-locks','helper-socket','false-targets','missing']+[f+'-modular'for f in F]if mode=='final-wp'else[]))+['tftpClientInit-independent','tftpClientCloseConnection-independent']
  actual=[c['name']for c in cs];assert actual[:len(expected)]==expected
  for f in F:
   name=f+'-combined'
   assert (name in actual) != (P/(name+'-skipped.json')).exists()
  assert all(n in expected+[f+'-combined'for f in F]for n in actual)
 if '--imports'in inv['argv']:
  imp=pathlib.Path(inv['argv'][inv['argv'].index('--imports')+1]).resolve();con=J(imp/'consumption.json');assert con['source_body_tokens_unchanged']and all(x['normalized_interface_equal']for x in con['matched']);assert H(imp/'contracts.acsl')==con['contracts_sha256'];assert all(H(k)==h for k,h in con['view_inputs'].items());assert J(imp/'status.json')['inputs_unchanged'];summary.setdefault('imported_consumption',{})[mode]={'directory':str(imp),'sha256':H(imp/'consumption.json'),'contracts_sha256':H(imp/'contracts.acsl'),'effective_interfaces':con['matched'],'sizeof_typedef_audit':con['sizeof_typedef_audit']}
 pr={'output':str(P),'assets':str(D),'capture':captures,'wp':{},'eva':{},'warnings':{},'csv':{}};summary['phases'][mode]=pr
 for c in cs:
  n=c['name'];d=P/n;cmd=c['argv'];assert c==J(d/'status.json')and cmd==J(d/'argv.json')and (d/'command.txt').read_text()==shlex.join(cmd)+'\n';fi=J(d/'actual-inputs-before.json');assert fi==J(d/'actual-inputs-after.json')and all(H(f)==h for f,h in fi.items());raw=(d/'command.log').read_text();allcmd.append({'phase':str(P),**c,'log_sha256':H(d/'command.log')});pr['warnings'][n]=['\n'.join(raw.splitlines()[i:i+6])for i,l in enumerate(raw.splitlines())if re.search(r'Warning:|warning:|unsound|unsupported|skipp|error:|Fatal|User Error|assigns:missing',l,re.I)]
  if '-wp'in cmd:
   assert cmd[cmd.index('-wp-model')+1]=='Typed'and cmd[cmd.index('-wp-par')+1]=='1'and cmd[cmd.index('-wp-timeout')+1]=='1';jp=pathlib.Path(cmd[cmd.index('-wp-report-json')+1]);rec={'complete':False,'exit':c['exit'],'timeout':c['timeout'],'selected':cmd[cmd.index('-wp-fct')+1].split(','),'console_scheduled':re.findall(r'\[wp\] (\d+) goals? scheduled',raw)}
   if jp.exists():
    rec['json_sha256']=H(jp)
    try:g=J(jp)
    except ValueError:g=None
    if c['exit']==0 and not c['timeout']and isinstance(g,list)and g:
     assert all(type(x.get('passed'))is bool and all(isinstance(x.get(k),str)for k in ['goal','function','property'])and isinstance(x.get('behavior',''),str)for x in g);k2=[(x['goal'],x.get('behavior',''))for x in g];k4=[(*a,x['function'],x['property'])for a,x in zip(k2,g)];assert len(g)==len(set(k2))==len(set(k4));assert all(x['passed']==(x.get('verdict')=='valid')for x in g)and all(x['function']in rec['selected']for x in g);assert str(len(g))in rec['console_scheduled'];rec.update(complete=True,total=len(g),valid=sum(x['passed']for x in g),rte=sum('_rte_'in x['goal']for x in g),unproved=[x for x in g if not x['passed']],functions_without_goals=sorted(set(rec['selected'])-set(x['function']for x in g)));goals[mode+'/'+n]=k4;rec['by_function']={fn:{'total':sum(x['function']==fn for x in g),'valid':sum(x['function']==fn and x['passed']for x in g)}for fn in sorted({x['function']for x in g})}
     if n.startswith('false'):rec['false_control']=[x for x in g if 'false_post'in x['property']]
     if n=='missing':rec['requirements']=[x for x in g if 'requires'in x['property']or'_requires'in x['goal']]
    else:rec['diagnostic']='Empty/malformed/failed-command export is nonpositive.'
   else:rec['diagnostic']='No JSON export; nonpositive.'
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
  native={}
  for view in ['original','candidate']:
   by={x['name']:x for x in cs};build=by[view+'-build'];r={'build':build};native[view]=r
   if build['exit']==0:
    for suffix in ['nm','ldd','positive']:assert by[view+'-'+suffix]['exit']==0
    symbols=(P/(view+'-nm')/'command.log').read_text();assert all(re.search(r'\b'+fn+r'$',symbols,re.M)for fn in ['tftpClientInit','tftpClientCloseConnection','tftpClientCloseFile','tftpClientDeinit','socketClose','netGetDefaultContext','netLock','netUnlock']);r['checks']=int(re.search(r'checks=(\d+)',(P/(view+'-positive')/'command.log').read_text())[1]);r['symbols_sha256']=H(P/(view+'-nm')/'command.log');r['ldd_sha256']=H(P/(view+'-ldd')/'command.log')
   else:r['qualification']='Build failed; all executable-dependent observations nonpositive.'
  native['controls']={n:{'exit':c['exit'],'log_sha256':H(P/n/'command.log'),'raw_log':(P/n/'command.log').read_text(),'classification':'admitted unsafe candidate-domain witness'if n in ['close-socket','close-network']else'excluded storage input','effective_diagnostic':c['exit']!=0 and bool(re.search(r'AddressSanitizer|runtime error:',(P/n/'command.log').read_text()))}for c in cs if(n:=c['name'])in ['init-invalid','close-null','close-socket','close-network']};summary['native']=native
  expected_sites={'init-invalid':('tftp/tftp_client-unit.c','osMemset(context, 0, sizeof(TftpClientContext));'),'close-null':('tftp/tftp_client_misc-unit.c','if(context->socket != NULL)'),'close-socket':('core/socket-unit.c','netLock(socket->netContext);'),'close-network':('core/net-unit.c','osAcquireMutex(&context->mutex);')}
  for n,(rel,literal)in expected_sites.items():
   text=native['controls'][n]['raw_log'];file=D/'candidate'/rel;hit=re.search(re.escape(str(file))+r':(\d+)',text);assert hit,(n,'missing exact source site');line=int(hit[1]);actual=file.read_text().splitlines()[line-1].strip();assert actual==literal,(n,actual);top=next(x.strip()for x in text.splitlines()if re.match(r'\s*#0 ',x));native['controls'][n]['first_fault_attribution']={'top_frame':top,'source':str(file),'source_sha256':H(file),'line':line,'literal':actual,'match':True,'qualification':'First fault is libc memset WRITE SEGV at address 1; this is its actual project call site, not a byte-width report.'if n=='init-invalid'else'First diagnostic is the exact NULL/misaligned member expression; UBSan reports no access width or allocated-region geometry.'}
  if all('checks'in native[v]for v in ['original','candidate']):assert native['original']['checks']==native['candidate']['checks']>0
assert summary['imported_consumption']['final-eva']==summary['imported_consumption']['final-wp'];final=summary['phases'];assert 'final-eva'in final and 'final-wp'in final and final['final-eva']['assets']==final['final-wp']['assets'];assert all(f+'-independent'in final['final-wp']['wp']for f in ['tftpClientInit','tftpClientCloseConnection']);summary['totals']={'phases':len(final),'argv':len(allcmd),'complete_wp':sum(q['complete']for x in final.values()for q in x['wp'].values()),'incomplete_wp':sum(not q['complete']for x in final.values()for q in x['wp'].values()),'completed_eva':sum(q['completed']for x in final.values()for q in x['eva'].values()),'failed_eva':sum(not q['completed']for x in final.values()for q in x['eva'].values()),'csv_files':len(CSV),'csv_rows':sum(x['rows']or 0 for x in CSV.values())}
for name,obj in [('summary.json',summary),('actual-argv.json',allcmd),('goal-identities.json',goals),('literal-csv-reports.json',CSV)]: (O/name).write_text(json.dumps(obj,indent=2)+'\n')
print(json.dumps(summary['totals']))
