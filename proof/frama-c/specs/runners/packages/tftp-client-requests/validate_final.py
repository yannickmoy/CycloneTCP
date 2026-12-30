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
 P=P.resolve();S=S.resolve();T=T.resolve();expected_capture_exit=1 if label=='initial-native'else 0;assert J(T/'freeze.json')['unchanged'] and J(T/'status.json')['exit']==expected_capture_exit;rt=J(T/'inputs-before.json');assert rt==J(T/'inputs-after.json') and all(H(f)==h for f,h in rt.items());st=J(P/'status.json');ost=J(S/'status.json');assert st['inputs_unchanged']and ost['child_exit']==expected_capture_exit and ost['inputs_unchanged'];captures={}
 for d,stems in [(P,['inputs','models']),(S,['inputs','sdk','installed'])]:
  for stem in stems:
   x=J(d/(stem+'-before.json'));assert x and x==J(d/(stem+'-after.json'))and all(H(f)==h for f,h in x.items());captures[str(d)+'/'+stem]={'files':len(x),'before':H(d/(stem+'-before.json')),'after':H(d/(stem+'-after.json'))}
   if stem in ['models','installed']:assert len(x)==751
   if stem=='sdk':assert len(x)==32376
 inv=J(P/'invocation.json');D=pathlib.Path(inv['argv'][inv['argv'].index('--assets')+1]).resolve();M=J(D/'source-lineage.json');assert inv['catalog_sha256']==H(D/'catalog.json');wrapped=J(S/'child-argv.json');python_args=wrapped[1:];python_flags=[]
 if python_args and python_args[0]=='-B':python_flags=['-B'];python_args=python_args[1:]
 assert python_args==inv['argv'][1:];summary.setdefault('python_invocation_binding',{})[str(P)]={'actual_outer_argv':wrapped,'inner_sys_argv':inv['argv'],'interpreter_flags':python_flags,'qualification':'Python removes its -B switch from sys.argv; outer argv is preserved verbatim.'};cs=J(P/'commands.json');assert st['commands']==len(cs)and st['failed_commands']==[c['name']for c in cs if c['exit']!=0];mode=inv['phase'];assert label not in summary['phases'];assert mode==({'initial-native':'native','final-native':'native'}.get(label,label));F=['proofRrqEmpty','proofWrqEmpty','proofRrqBoundary','proofWrqBoundary','proofRrqRejected','proofWrqRejected','proofPublicReadLong','proofPublicWriteLong']
 if mode.endswith('eva'):assert [c['name']for c in cs]==[f+'-eva'for f in F]
 if mode.endswith('wp'):
  expected=(['helper-'+x for x in ['locks','clock','endian','send']]+['false-targets','missing']+[f+'-modular'for f in F] if mode=='assess-wp' else ['helper-retransmit','missing','false-targets'])+['tftpClientSendRrqPacket-independent','tftpClientSendWrqPacket-independent']
  actual=[c['name']for c in cs];assert actual[:len(expected)]==expected
  for f in F:
   name=f+'-combined'
   assert (name in actual) != (P/(name+'-skipped.json')).exists()
  assert all(n in expected+[f+'-combined'for f in F]for n in actual)
 if '--imports'in inv['argv']:
  imp=pathlib.Path(inv['argv'][inv['argv'].index('--imports')+1]).resolve();con=J(imp/'consumption.json');assert con['source_body_tokens_unchanged']and all(x['normalized_interface_equal']for x in con['matched']);assert H(imp/'contracts.acsl')==con['contracts_sha256'];assert all(H(k)==h for k,h in con['view_inputs'].items());assert J(imp/'status.json')['inputs_unchanged'];summary.setdefault('imported_consumption',{})[mode]={'directory':str(imp),'sha256':H(imp/'consumption.json'),'contracts_sha256':H(imp/'contracts.acsl'),'effective_interfaces':con['matched'],'sizeof_typedef_audit':con['sizeof_typedef_audit'],'scalar_cast_audit':con.get('scalar_cast_audit',{})}
 pr={'output':str(P),'assets':str(D),'capture':captures,'runtime_capture':{'path':str(T),'before_sha256':H(T/'inputs-before.json'),'after_sha256':H(T/'inputs-after.json'),'count':len(rt),'scope_sha256':H(T/'capture-scope.json')},'wp':{},'eva':{},'warnings':{},'csv':{}};summary['phases'][label]=pr
 for c in cs:
  n=c['name'];d=P/n;cmd=c['argv'];assert c==J(d/'status.json')and cmd==J(d/'argv.json')and (d/'command.txt').read_text()==shlex.join(cmd)+'\n';fi=J(d/'actual-inputs-before.json');assert fi==J(d/'actual-inputs-after.json')and all(H(f)==h for f,h in fi.items());raw=(d/'command.log').read_text();allcmd.append({'phase':str(P),**c,'log_sha256':H(d/'command.log')});pr['warnings'][n]=['\n'.join(raw.splitlines()[i:i+6])for i,l in enumerate(raw.splitlines())if re.search(r'Warning:|warning:|unsound|unsupported|skipp|error:|Fatal|User Error|assigns:missing',l,re.I)]
  if '-acsl-import' in cmd:
   assert '--imports' in inv['argv']; sidecar=imp/('false-contracts.acsl' if n=='false-targets' else 'contracts.acsl');assert cmd[cmd.index('-acsl-import')+1]==str(sidecar)
   basecmd=shlex.split((B/'tftp__tftp_client_misc.c/tftpClientSendRrqPacket/command.txt').read_text());basecmd=basecmd[:basecmd.index('-then')]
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
 if mode=='native' and label=='initial-native':
  assert [c['name']for c in cs]==['original-build','original-nm','original-ldd','original-positive']
  assert all(c['exit']==0 and not c['timeout']for c in cs[:3])and cs[3]['exit']==-6 and not cs[3]['timeout']
  assert (P/'original-positive/command.log').stat().st_size==0
  assert not (P/'candidate-build').exists()
  summary.setdefault('native_by_phase',{})[label]={'completed':False,'original_positive_exit':-6,'positive_log_bytes':0,'observed_positive_counters':None,'candidate_and_controls_executed':False,'qualification':'Preserved failed native fixture; empty log does not establish actual abort site. Source-derived explanation and final fixture correction are separate. No positive/candidate/control coverage claimed.'}
  continue
 if mode=='native':
  native={};by={x['name']:x for x in cs};modes=['rrq-null-name','wrq-null-mode','rrq-null-context','wrq-readonly','rrq-socket','wrq-socket','rrq-short-string','wrq-overlap','false-rrq','false-wrq']
  assert [c['name']for c in cs]==[v+'-'+n for v in ['original','candidate']for n in ['build','nm','ldd','positive']]+modes
  for view in ['original','candidate']:
   assert all(by[view+'-'+x]['exit']==0 and not by[view+'-'+x]['timeout']for x in ['build','nm','ldd','positive'])
   symbols=(P/(view+'-nm')/'command.log').read_text();assert 'libc.so'in(P/(view+'-ldd')/'command.log').read_text()
   required=['tftpClientSendRrqPacket','tftpClientSendWrqPacket','socketSendTo','osGetSystemTime','tftpClientOpenFile','socketOpenEx','socketAllocate','socketReceiveFrom','udpReceiveDatagram','netLock','netUnlock','tftpClientRetransmitPacket']
   assert all(re.search(r'\b'+fn+r'$',symbols,re.M)for fn in required)
   output=(P/(view+'-positive')/'command.log').read_text();m=re.search(r'checks=(\d+) accepted=(\d+) rejected=(\d+) public_ignored_errors=(\d+)',output);assert m and tuple(map(int,m.groups()))==((37226 if label=='final-native' else 37218),9162,108,4)
   if label=='final-native':assert 'prefix_alias_cases=2'in output
   native[view]={'checks':37226 if label=='final-native'else 37218,'accepted_length_matrix_cases':9162,'rejected_length_matrix_cases':108,'outside_stable_copy_behavior_prefix_alias_cases':2 if label=='final-native'else 0,'public_ignored_error_cases':4,'required_symbols':required,'nm_sha256':H(P/(view+'-nm')/'command.log'),'ldd_sha256':H(P/(view+'-ldd')/'command.log'),'qualification':'Finite original-body NULL-socket/error/readonly/sparse and ordinary long-name caller observations. General network transport and arbitrary callbacks not covered. The known ignored-error caller defect is on the original private snapshot.'}
  native['controls']={}
  for n in modes:
   text=(P/n/'command.log').read_text();assert by[n]['exit']!=0 and not by[n]['timeout'];rec={'exit':by[n]['exit'],'raw_log':text,'log_sha256':H(P/n/'command.log')};native['controls'][n]=rec
   if n.startswith('false-'):
    m=re.search(r'check \d+ line (\d+)',text);assert m;line=int(m[1]);literal=(D/'native.c').read_text().splitlines()[line-1];assert n in literal and 'CHECK('in literal;rec.update(classification='deliberately false return oracle',line=line,literal=literal,source_sha256=H(D/'native.c'));continue
   rec['classification']=('admitted unsafe candidate-domain witness'if n in ['rrq-socket','wrq-socket']or(label=='final-native'and n=='wrq-overlap')else'excluded entry storage/string/separation control')
   assert re.search(r'AddressSanitizer|runtime error:',text)
   frames=[]
   for line in text.splitlines():
    m=re.search(r'('+re.escape(str(D))+r'/[^ :]+):(\d+)(?::(\d+))?',line)
    if m:
     path=pathlib.Path(m[1]);number=int(m[2]);literal=path.read_text().splitlines()[number-1];frames.append({'diagnostic':line,'source':str(path),'sha256':H(path),'line':number,'literal':literal})
   assert frames,(n,'missing exact project fault/call site')
   expected_sites={
    'rrq-null-name':('tftpClientSendRrqPacket','m = osStrlen(filename);','null pointer passed as argument 1'),
    'wrq-null-mode':('tftpClientSendWrqPacket','n = osStrlen(mode);','null pointer passed as argument 1'),
    'rrq-null-context':('tftpClientSendRrqPacket','rrqPacket = (TftpRrqPacket *) context->outPacket;','member access within null pointer'),
    'wrq-readonly':('tftpClientSendWrqPacket','wrqPacket->opcode = HTONS(TFTP_OPCODE_WRQ);','WRITE memory access'),
    'rrq-socket':('socketSendTo','netLock(socket->netContext);','member access within misaligned address 0x000000000001'),
    'wrq-socket':('socketSendTo','netLock(socket->netContext);','member access within misaligned address 0x000000000001'),
    'rrq-short-string':('tftpClientSendRrqPacket','m = osStrlen(filename);','heap-buffer-overflow'),
    'wrq-overlap':('tftpClientSendWrqPacket','osStrcpy(wrqPacket->filename, filename);','strcpy-param-overlap')}
   fn,literal,diagnostic=expected_sites[n];first=frames[0];assert first['literal'].strip()==literal and diagnostic in text
   top=next(x.strip()for x in text.splitlines()if re.match(r'\s*#0 ',x))
   site=str(pathlib.Path(first['source']))+':'+str(first['line'])
   if n in ['rrq-short-string','wrq-overlap']:
    assert 'libasan.so'in top
    fault_call=next(x for x in text.splitlines()if re.match(r'\s*#1 ',x));assert fn in fault_call and site in fault_call
    site_kind='Actual library interceptor fault; first target call site bound separately.'
   else:
    assert fn in top and site in top;site_kind='Actual first fault frame in target/helper source.'
   rec['first_fault_source_binding']={'expected_function':fn,'expected_literal':literal,'actual_first_project_frame':first,'top_frame':top,'site_kind':site_kind,'matched':True}
   if n=='rrq-short-string':
    access=re.search(r'READ of size (\d+) at (0x[0-9a-f]+)',text);reg=re.search(r'(0x[0-9a-f]+) is located (\d+) bytes after (\d+)-byte region \[(0x[0-9a-f]+),(0x[0-9a-f]+)\)',text);assert access and reg
    width,invalid=int(access[1]),int(access[2],16);reported,offset,size,start,end=int(reg[1],16),int(reg[2]),int(reg[3]),int(reg[4],16),int(reg[5],16)
    assert width==2 and size==1 and end-start==1 and offset==0 and invalid==reported==end
    rec['geometry']={'reported_width':width,'reported_invalid_address':invalid,'allocation_base':start,'allocation_end':end,'allocation_size':size,'load_start':None,'qualification':'Interceptor reports invalid address at allocation end; load start is not inferred from that address.'}
   if n=='wrq-overlap':
    ranges=re.search(r'memory ranges \[(0x[0-9a-f]+),(0x[0-9a-f]+)\) and \[(0x[0-9a-f]+),\s*(0x[0-9a-f]+)\)',text);assert ranges
    a,b,c,d=map(lambda x:int(x,16),ranges.groups());assert b-a==d-c==4 and c-a==2 and a<c<b<d
    rec['geometry']={'destination_range':[a,b],'source_range':[c,d],'bytes_each':4,'source_minus_destination':2,'qualification':'Actual strcpy overlap ranges; no out-of-bounds read width is claimed.'}
   rec['reported_project_frames']=frames;rec['top_diagnostic_frame']=next((x.strip()for x in text.splitlines()if re.match(r'\s*#0 ',x)),None);rec['reported_accesses']=re.findall(r'(?:READ|WRITE) of size \d+[^\n]*',text);rec['reported_regions']=[x for x in text.splitlines()if 'region ['in x or 'located 'in x];rec['qualification']='Raw first diagnostic frame is kept separately from project call sites. No access width or object geometry inferred when not reported.'
  summary.setdefault('native_by_phase',{})[label]=native;summary['native']=native
assert summary['imported_consumption']['final-eva']==summary['imported_consumption']['final-wp'];final=summary['phases'];assert 'final-eva'in final and 'final-wp'in final and final['final-eva']['assets']==final['final-wp']['assets'];assert all(f+'-independent'in final['final-wp']['wp']for f in ['tftpClientSendRrqPacket','tftpClientSendWrqPacket']);summary['totals']={'phases':len(final),'initial_support_only':True,'argv':len(allcmd),'complete_wp':sum(q['complete']for x in final.values()for q in x['wp'].values()),'incomplete_wp':sum(not q['complete']for x in final.values()for q in x['wp'].values()),'completed_eva':sum(q['completed']for x in final.values()for q in x['eva'].values()),'failed_eva':sum(not q['completed']for x in final.values()for q in x['eva'].values()),'csv_files':len(CSV),'csv_rows':sum(x['rows']or 0 for x in CSV.values())}
for name,obj in [('summary.json',summary),('actual-argv.json',allcmd),('goal-identities.json',goals),('literal-csv-reports.json',CSV)]: (O/name).write_text(json.dumps(obj,indent=2)+'\n')
print(json.dumps(summary['totals']))
