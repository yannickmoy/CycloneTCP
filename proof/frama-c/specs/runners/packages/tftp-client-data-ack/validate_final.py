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
 P=P.resolve();S=S.resolve();T=T.resolve();expected_capture_exit=0;assert J(T/'freeze.json')['unchanged'] and J(T/'status.json')['exit']==expected_capture_exit;rt=J(T/'inputs-before.json');assert rt==J(T/'inputs-after.json') and all(H(f)==h for f,h in rt.items());st=J(P/'status.json');ost=J(S/'status.json');assert st['inputs_unchanged']and ost['child_exit']==expected_capture_exit and ost['inputs_unchanged'];captures={}
 for d,stems in [(P,['inputs','models']),(S,['inputs','sdk','installed'])]:
  for stem in stems:
   x=J(d/(stem+'-before.json'));assert x and x==J(d/(stem+'-after.json'))and all(H(f)==h for f,h in x.items());captures[str(d)+'/'+stem]={'files':len(x),'before':H(d/(stem+'-before.json')),'after':H(d/(stem+'-after.json'))}
   if stem in ['models','installed']:assert len(x)==751
   if stem=='sdk':assert len(x)==32376
 inv=J(P/'invocation.json');D=pathlib.Path(inv['argv'][inv['argv'].index('--assets')+1]).resolve();M=J(D/'source-lineage.json');assert inv['catalog_sha256']==H(D/'catalog.json');wrapped=J(S/'child-argv.json');python_args=wrapped[1:];python_flags=[]
 if python_args and python_args[0]=='-B':python_flags=['-B'];python_args=python_args[1:]
 assert python_args==inv['argv'][1:];summary.setdefault('python_invocation_binding',{})[str(P)]={'actual_outer_argv':wrapped,'inner_sys_argv':inv['argv'],'interpreter_flags':python_flags,'qualification':'Python removes its -B switch from sys.argv; outer argv is preserved verbatim.'};cs=J(P/'commands.json');assert st['commands']==len(cs)and st['failed_commands']==[c['name']for c in cs if c['exit']!=0];mode=inv['phase'];assert label not in summary['phases'];assert mode==({'initial-native':'native','final-native':'native'}.get(label,label));F=['proofDataZero','proofDataWrap','proofAck','proofUnsupported','proofPublicWrite','proofPublicRead','proofPublicFlush','proofSocketNull']
 if mode.endswith('eva'):assert [c['name']for c in cs]==[f+'-eva'for f in F]
 if mode.endswith('wp'):
  expected=['helper-'+x for x in ['locks','clock','endian','send-null']]+['false-targets','missing']+([f+'-modular'for f in F]if mode=='assess-wp'else[])+['tftpClientSendDataPacket-independent','tftpClientSendAckPacket-independent']
  actual=[c['name']for c in cs];assert actual[:len(expected)]==expected
  for f in F:
   name=f+'-combined'
   assert (name in actual) != (P/(name+'-skipped.json')).exists()
  assert all(n in expected+[f+'-combined'for f in F]for n in actual)
 if '--imports'in inv['argv']:
  imp=pathlib.Path(inv['argv'][inv['argv'].index('--imports')+1]).resolve();con=J(imp/'consumption.json');assert con['source_body_tokens_unchanged']and all(x['normalized_interface_equal']for x in con['matched']);assert H(imp/'contracts.acsl')==con['contracts_sha256'];assert all(H(k)==h for k,h in con['view_inputs'].items());assert J(imp/'status.json')['inputs_unchanged'];summary.setdefault('imported_consumption',{})[mode]={'directory':str(imp),'sha256':H(imp/'consumption.json'),'contracts_sha256':H(imp/'contracts.acsl'),'effective_interfaces':con['matched'],'sizeof_typedef_audit':con['sizeof_typedef_audit'],'scalar_cast_audit':con.get('scalar_cast_audit',{}),'pointer_cast_audit':con.get('pointer_cast_audit',{}),'exact_address_grouping':con.get('exact_address_grouping')}
 pr={'output':str(P),'assets':str(D),'capture':captures,'runtime_capture':{'path':str(T),'before_sha256':H(T/'inputs-before.json'),'after_sha256':H(T/'inputs-after.json'),'count':len(rt),'scope_sha256':H(T/'capture-scope.json')},'wp':{},'eva':{},'warnings':{},'csv':{}};summary['phases'][label]=pr
 for c in cs:
  n=c['name'];d=P/n;cmd=c['argv'];assert c==J(d/'status.json')and cmd==J(d/'argv.json')and (d/'command.txt').read_text()==shlex.join(cmd)+'\n';fi=J(d/'actual-inputs-before.json');assert fi==J(d/'actual-inputs-after.json')and all(H(f)==h for f,h in fi.items());raw=(d/'command.log').read_text();allcmd.append({'phase':str(P),**c,'log_sha256':H(d/'command.log')});pr['warnings'][n]=['\n'.join(raw.splitlines()[i:i+6])for i,l in enumerate(raw.splitlines())if re.search(r'Warning:|warning:|unsound|unsupported|skipp|error:|Fatal|User Error|assigns:missing',l,re.I)]
  if '-acsl-import' in cmd:
   assert '--imports' in inv['argv']; sidecar=imp/('false-contracts.acsl' if n=='false-targets' else 'contracts.acsl');assert cmd[cmd.index('-acsl-import')+1]==str(sidecar)
   basecmd=shlex.split((B/'tftp__tftp_client_misc.c/tftpClientSendDataPacket/command.txt').read_text());basecmd=basecmd[:basecmd.index('-then')]
   strategy=[str((pathlib.Path.cwd()/x).resolve())for x in basecmd if x.endswith('.c')and 'strategies.c'in x]
   expected_c=[str(imp/'imported'/rel.replace('.c','-unit.c'))for rel in M['units']]+strategy
   if n=='missing':expected_c+=[str(D/'negative.c')]
   elif n.endswith(('-modular','-eva')):expected_c+=[str(D/'callers.c')]
   assert [x for x in cmd if x.endswith('.c')]==expected_c,(n,'ordered formal source census')
   assert all(str(pathlib.Path(f).resolve())in J(P/'inputs-before.json')for f in expected_c)
  elif '-load' in cmd:
   assert not any(x.endswith('.c')for x in cmd);ctx=pathlib.Path(cmd[cmd.index('-load')+1]);e=pathlib.Path(inv['argv'][inv['argv'].index('--eva')+1]);assert ctx==e/(n.removesuffix('-combined')+'-eva.sav')and str(ctx)in J(P/'inputs-before.json')
  if mode=='native' and n.endswith('-build'):
   view=n.removesuffix('-build');expected_c=[str(D/'native.c'),str(D/'backends.c'),str(D/'profile_guard.c')]+[str(D/view/rel.replace('.c','-unit.c'))for rel in M['units']];assert [x for x in cmd if x.endswith('.c')]==expected_c,(n,'ordered native source census');assert all(str(pathlib.Path(f).resolve())in J(P/'inputs-before.json')for f in expected_c)
  if '-wp'in cmd:
   if n=='helper-send-null':assert cmd[cmd.index('-wp-bhv')+1]=='absent_no_count,absent_count'
   if n=='false-targets':assert cmd[cmd.index('-wp-prop')+1]=='false_post'
   assert cmd[cmd.index('-wp-model')+1]=='Typed'and cmd[cmd.index('-wp-par')+1]=='1'and cmd[cmd.index('-wp-timeout')+1]=='1';jp=pathlib.Path(cmd[cmd.index('-wp-report-json')+1]);rec={'complete':False,'exit':c['exit'],'timeout':c['timeout'],'selected':cmd[cmd.index('-wp-fct')+1].split(','),'console_scheduled':re.findall(r'\[wp\] (\d+) goals? scheduled',raw)}
   if jp.exists():
    rec['json_sha256']=H(jp)
    try:g=J(jp)
    except ValueError:g=None
    if c['exit']==0 and not c['timeout']and isinstance(g,list)and g:
     assert all(type(x.get('passed'))is bool and all(isinstance(x.get(k),str)for k in ['goal','function','property'])and isinstance(x.get('behavior',''),str)for x in g);k2=[(x['goal'],x.get('behavior',''))for x in g];k4=[(*a,x['function'],x['property'])for a,x in zip(k2,g)];assert len(g)==len(set(k2))==len(set(k4));assert all(x['passed']==(x.get('verdict')=='valid')for x in g)and all(x['function']in rec['selected']for x in g);rec['console_matches_export']=str(len(g))in rec['console_scheduled'];rec.update(complete=True,total=len(g),valid=sum(x['passed']for x in g),rte=sum('_rte_'in x['goal']for x in g),unproved=[x for x in g if not x['passed']],functions_without_goals=sorted(set(rec['selected'])-set(x['function']for x in g)));goals[label+'/'+n]=k4;rec['by_function']={fn:{'total':sum(x['function']==fn for x in g),'valid':sum(x['function']==fn and x['passed']for x in g)}for fn in sorted({x['function']for x in g})}
     if n.startswith('false'):
      rec['false_control']=[x for x in g if 'false_post'in x['property']];assert set(x['function']for x in rec['false_control'])==set(M['targets']);rec['false_control_valid']=sum(x['passed']for x in rec['false_control']);rec['false_by_function']={fn:{'pieces':sum(x['function']==fn for x in rec['false_control']),'valid_pieces':sum(x['function']==fn and x['passed']for x in rec['false_control']),'whole_false_post_proved':all(x['passed']for x in rec['false_control']if x['function']==fn)}for fn in M['targets']};rec['false_control_classification']='A complete function false post closed: ineffective control requiring scope/model review' if any(x['whole_false_post_proved']for x in rec['false_by_function'].values()) else 'Neither whole false post proved. Individual Valid split-path pieces may be infeasible or contract-pruned; their aggregate alone is not an unsoundness finding.'
     if n=='helper-send-null':
      rec['behavior_partition']={'behaviors':sorted({x.get('behavior','')for x in g}),'properties':sorted({x['property']for x in g}),'qualification':'Behavior filter selects assigns/ensures only; no default RTE/termination coverage can be inferred from common flags.'};assert set(x.get('behavior','')for x in g)<={'absent_count','absent_no_count'}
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
  native={};by={x['name']:x for x in cs};modes=['data-null','ack-null','data-readonly','ack-readonly','data-short','ack-short','data-socket','ack-socket','helper-written','false-data','false-ack','false-data-capacity','false-data-math']
  assert [c['name']for c in cs]==[v+'-'+n for v in ['original','candidate']for n in ['build','nm','ldd','positive']]+modes
  for view in ['original','candidate']:
   assert all(by[view+'-'+x]['exit']==0 and not by[view+'-'+x]['timeout']for x in ['build','nm','ldd','positive'])
   symbols=(P/(view+'-nm')/'command.log').read_text();assert 'libc.so'in(P/(view+'-ldd')/'command.log').read_text()
   linked={};ldd_text=(P/(view+'-ldd')/'command.log').read_text();captured={**J(S/'inputs-before.json'),**rt}
   for dep in re.findall(r'(/[^\s()]+)',ldd_text):
    f=pathlib.Path(dep);assert f.is_file();keys=[str(f),str(f.resolve())];key=next((k for k in keys if k in captured),None);assert key is not None,(view,'uncaptured linked library',dep);assert H(f)==captured[key];linked[dep]={'resolved':str(f.resolve()),'captured_as':key,'sha256':H(f)}
   assert linked and any('libasan' in x for x in linked) and any('libubsan' in x for x in linked)

   required=['tftpClientSendDataPacket','tftpClientSendAckPacket','socketSendTo','osGetSystemTime','swapInt16','tftpClientWriteFile','tftpClientReadFile','tftpClientFlushFile','socketReceiveFrom','udpReceiveDatagram','netLock','netUnlock','tftpClientRetransmitPacket','IP_ADDR_ANY','IP_ADDR_UNSPECIFIED']
   assert all(re.search(r'\b'+fn+r'$',symbols,re.M)for fn in required)
   output=(P/(view+'-positive')/'command.log').read_text();observed=dict((k,int(v))for k,v in re.findall(r'(\w+)=(\d+)',output));expected={'checks':262258,'null_cases':131105,'edge_cases':33,'unsupported_cases':8,'sparse_cases':2,'helper_cases':2,'public_cases':3};assert observed==expected,(observed,expected)
   native[view]={**observed,'linked_libraries':linked,'required_symbols':required,'nm_sha256':H(P/(view+'-nm')/'command.log'),'ldd_sha256':H(P/(view+'-ldd')/'command.log'),'qualification':'Finite unchanged bodies, every block byte value, modulo size edges, NULL and actual UNUSED socket errors, sparse ACK and public Write/Read/Flush contexts. No general active-transport theorem, session reachability or volatile equality bridge.'}
  native['controls']={}
  for n in modes:
   text=(P/n/'command.log').read_text();assert by[n]['exit']!=0 and not by[n]['timeout'];rec={'exit':by[n]['exit'],'raw_log':text,'log_sha256':H(P/n/'command.log')};native['controls'][n]=rec
   if n.startswith('false-'):
    m=re.search(r'check \d+ line (\d+)',text);assert m;line=int(m[1]);literal=(D/'native.c').read_text().splitlines()[line-1];assert n in literal and 'CHECK('in literal;rec.update(classification='deliberately false return/capacity/nonwrapping oracle',line=line,literal=literal,source_sha256=H(D/'native.c'));continue
   rec['classification']='admitted unsafe candidate-domain witness'if n.endswith('-socket')else'excluded storage/initialized-access control'
   assert re.search(r'AddressSanitizer|runtime error:',text)
   frames=[]
   for line in text.splitlines():
    m=re.search(r'('+re.escape(str(D))+r'/[^ :]+):(\d+)(?::(\d+))?',line)
    if m:
     path=pathlib.Path(m[1]);number=int(m[2]);literal=path.read_text().splitlines()[number-1];frames.append({'diagnostic':line,'source':str(path),'sha256':H(path),'line':number,'literal':literal})
   assert frames,(n,'missing exact project fault site')
   target='tftpClientSendAckPacket'if n.startswith('ack-')else'tftpClientSendDataPacket';packet='ackPacket'if n.startswith('ack-')else'dataPacket'
   if n.endswith('-null'):fn=target;literal=packet+' = (Tftp'+('Ack'if n.startswith('ack-')else'Data')+'Packet *) context->outPacket;';diag='member access within null pointer'
   elif n.endswith('-readonly'):fn=target;literal=packet+'->opcode = HTONS(TFTP_OPCODE_'+('ACK'if n.startswith('ack-')else'DATA')+');';diag='WRITE memory access'
   elif n.endswith('-short'):fn=target;literal=packet+'->block = htons(context->block);';diag='heap-buffer-overflow'
   elif n.endswith('-socket'):fn='socketSendTo';literal='netLock(socket->netContext);';diag='misaligned address 0x000000000001'
   else:assert n=='helper-written';fn='socketSendTo';literal='*written = 0;';diag='misaligned address 0x000000000001'
   first=frames[0];assert first['literal'].strip()==literal and diag in text
   top=next(x.strip()for x in text.splitlines()if re.match(r'\s*#0 ',x));site=first['source']+':'+str(first['line']);assert fn in top and site in top
   rec['first_fault_source_binding']={'expected_function':fn,'expected_literal':literal,'actual_first_project_frame':first,'top_frame':top,'matched':True}
   if n.endswith('-short'):
    access=re.search(r'WRITE of size (\d+) at (0x[0-9a-f]+)',text);reg=re.search(r'(0x[0-9a-f]+) is located (\d+) bytes after (\d+)-byte region \[(0x[0-9a-f]+),(0x[0-9a-f]+)\)',text);assert access and reg
    width,invalid=int(access[1]),int(access[2],16);reported,offset,size,start,end=int(reg[1],16),int(reg[2]),int(reg[3]),int(reg[4],16),int(reg[5],16)
    assert width==2 and size==619 and end-start==size and offset==0 and reported==end and invalid==end-1
    rec['geometry']={'reported_width':width,'reported_write_start':invalid,'separate_region_reported_invalid_address':reported,'allocation_base':start,'allocation_end':end,'allocation_size':size,'source_derived_write_start':end-1,'qualification':'Actual WRITE report gives start=end-1; the separate region diagnostic reports invalid=end. Allocation is619bytes (offsetof(outPacket)+3); two-byte block write crosses its end. These controls also violate later metadata storage and are not isolated single-precondition tests.'}
   rec['reported_project_frames']=frames;rec['reported_accesses']=re.findall(r'(?:READ|WRITE) of size \d+[^\n]*',text);rec['reported_regions']=[x for x in text.splitlines()if 'region ['in x or 'located 'in x]
  summary.setdefault('native_by_phase',{})[label]=native;summary['native']=native
assert summary['imported_consumption']['final-eva']==summary['imported_consumption']['final-wp'];final=summary['phases'];assert 'final-eva'in final and 'final-wp'in final and final['final-eva']['assets']==final['final-wp']['assets'];assert all(f+'-independent'in final['final-wp']['wp']for f in ['tftpClientSendDataPacket','tftpClientSendAckPacket']);summary['totals']={'phases':len(final),'initial_support_only':False,'argv':len(allcmd),'complete_wp':sum(q['complete']for x in final.values()for q in x['wp'].values()),'incomplete_wp':sum(not q['complete']for x in final.values()for q in x['wp'].values()),'completed_eva':sum(q['completed']for x in final.values()for q in x['eva'].values()),'failed_eva':sum(not q['completed']for x in final.values()for q in x['eva'].values()),'csv_files':len(CSV),'csv_rows':sum(x['rows']or 0 for x in CSV.values())}
for name,obj in [('summary.json',summary),('actual-argv.json',allcmd),('goal-identities.json',goals),('literal-csv-reports.json',CSV)]: (O/name).write_text(json.dumps(obj,indent=2)+'\n')
print(json.dumps(summary['totals']))
