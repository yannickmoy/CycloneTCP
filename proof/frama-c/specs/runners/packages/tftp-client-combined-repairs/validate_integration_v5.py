"""Read-only combined-repair validator; incomplete exports remain nonpositive."""
from pathlib import Path
import argparse,json,hashlib,sys,re,collections,shlex
p=argparse.ArgumentParser();p.add_argument('--root',required=True,type=Path);p.add_argument('--out',required=True,type=Path);z=p.parse_args();R=Path.cwd();A=z.root.resolve();O=z.out.resolve();assert not O.exists();O.mkdir();sys.path.insert(0,str(R/'proof/frama-c/specs/runners/packages/tftp-client-io'));from csv_properties import read_report
sys.path.insert(0,str(R/'proof/frama-c/specs/runners/packages/tftp-client-open'));from source_span import function_span
sys.path.insert(0,str(R/'proof/frama-c/specs/tools'));import import_contracts as ic
J=lambda p:json.loads(p.read_text());cache={};inputs={}
def H(p):
 p=Path(p);s=p.stat();key=(str(p),s.st_size,s.st_mtime_ns,s.st_ctime_ns)
 if key not in cache:cache[key]=hashlib.sha256(p.read_bytes()).hexdigest()
 return cache[key]
def read(p):inputs[str(p)]=H(p);return J(p)
def pair(d,stem):
 b=read(d/(stem+'-before.json'));a=read(d/(stem+'-after.json'));assert b and b==a
 for f,h in b.items():assert H(f)==h,(f,'current captured input changed')
 return {'files':len(b),'before_sha256':H(d/(stem+'-before.json')),'after_sha256':H(d/(stem+'-after.json'))}
def capture(P,expected=0):
 S=P.with_name(P.name+'-sdk');T=P.with_name(P.name+'-runtime');t=read(T/'status.json');f=read(T/'freeze.json');s=read(S/'status.json');q=read(P/'status.json');assert t['exit']==expected and f['unchanged']and s['child_exit']==expected and s['inputs_unchanged']and q['inputs_unchanged'];out={}
 for d,stems in [(P,['inputs']+(['models']if(P/'models-before.json').exists()else[])),(S,['inputs','sdk','installed']),(T,['inputs'])]:
  for stem in stems:
   x=pair(d,stem);out[str(d)+'/'+stem]=x
   if stem in ['models','installed']:assert x['files']==751
   if stem=='sdk':assert x['files']==32376
 return out
summary={'reviewed':False,'accepted':False,'certified':False,'captures':{},'formal':{},'native':{},'limitations':['Finite native observations do not establish complete API correctness or a successful network transport.','Malloc injection returns NULL only while enabled; every noninjected allocation delegates to real libc malloc.','Independent/combined attempts use unchanged broad candidate/helper interfaces; unproved helpers/model/alias/frame cuts remain.','Historical failed preparation and missing-swapInt32 linker attempt remain nonpositive.']};argv=[];goals={};csv={};final=A/'final-01';plan=read(final/'plan.json');statuses=read(final/'status.json');assert len(statuses)==8 and all(x['exit']==0 for x in statuses);assert [x['name']for x in statuses]==[x['name']for x in plan['plans']]
assert all(x['argv']==y['argv']and x['out']==y['out']for x,y in zip(statuses,plan['plans']))
AS=A/'alias-final-01';ap=read(AS/'plan.json');ar=read(AS/'status.json');assert len(ar)==2 and all(x['exit']==0 for x in ar);assert all(x['argv']==y['argv']and x['out']==y['out']for x,y in zip(ar,ap['plans']));assert [x['name']for x in ar]==['alias-eva','alias-wp'];statuses+=ar
revision=read(A/'alias-assets-01/alias-revision.json');assert revision['changes']==['callers.c'];assert H(revision['old']['path'])==revision['old']['sha256']and H(revision['new']['path'])==revision['new']['sha256']
old=Path(revision['old']['path']).read_text();new=Path(revision['new']['path']).read_text();assert old.replace('assert e==NO_ERROR && c.inDataPos==4;','assert e==NO_ERROR && c.inDataPos==2;',1)==new
summary['alias_fixture_revision']={'revision':revision,'original_assertion':'inDataPos==4 is false after the local-counter repair; retained fixed-sequence outcome is diagnostic, not an implementation regression.','corrected_assertion':'inDataPos==2; only this caller rerun through fresh Eva and target-containing WP. No target/helper clause or body revision.'}
for row in statuses:
 P=Path(row['out']);summary['captures'][row['name']]=capture(P);cs=read(P/'commands.json');st=read(P/'status.json');assert st['commands']==len(cs)and st.get('failed_commands',[])==[x['name']for x in cs if x['exit']!=0]if 'failed_commands'in st else st['commands']==len(cs)
 for c in cs:
  d=P/c['name'];assert read(d/'argv.json')==c['argv']and read(d/'status.json')==c;inputs[str(d/'command.log')]=H(d/'command.log');argv.append({'phase':row['name'],**c,'log_sha256':H(d/'command.log')})
  if(d/'actual-inputs-before.json').exists():pair(d,'actual-inputs')
 if row['name'].endswith('-import'):
  con=read(P/'consumption.json');assert con['source_body_tokens_unchanged']and all(x['normalized_interface_equal']for x in con['matched']);assert H(P/'contracts.acsl')==con['contracts_sha256'];assert all(H(f)==h for f,h in con['view_inputs'].items());summary.setdefault('imports',{})[row['name']]={'matched':con['matched'],'consumption_sha256':H(P/'consumption.json'),'contracts_sha256':H(P/'contracts.acsl')};continue
 if not row['name'].endswith(('-eva','-wp')):continue
 slug=row['name'].split('-')[0];target='tftpClientOpenFile'if slug=='open'else'tftpClientReadFile';F=['proofFileAbsent','proofFileNullName','proofFileReadReady','proofFileWriteReady','proofFileRejected','proofFileFull','proofFileLongRead','proofFileLongWrite']if slug=='open'else['proofReadRejected','proofReadZero','proofReadCopy','proofReadAlias','proofReadEof'];F=['proofReadAlias']if slug=='alias'else F;is_eva=row['name'].endswith('-eva');expected=[f+'-eva'for f in F]if is_eva else([]if slug=='alias'else['false-target',target+'-independent'])+[f+'-combined'for f in F if not(P/(f+'-combined-skipped.json')).exists()];assert [c['name']for c in cs]==expected
 inv=read(P/'invocation.json');ia=inv['argv'];B=Path(ia[ia.index('--run')+1]);D=Path(ia[ia.index('--assets')+1]);I=Path(ia[ia.index('--imports')+1]);M=read(D/'source-lineage.json');pr=B/'tftp__tftp_client.c';name='tftpClientOpenFile'if slug=='open'else'tftpClientWriteFile';base=shlex.split((pr/name/'command.txt').read_text());base=base[:base.index('-then')];strategies=[str((R/x).resolve())for x in base if x.endswith('.c')and'strategies.c'in x];expected_c=[str(I/'imported'/rel.replace('.c','-unit.c'))for rel in M['units']]+strategies
 stats={'wp':{},'eva':{},'warnings':{},'from':[]}
 for c in cs:
  n=c['name'];cmd=c['argv'];raw=(P/n/'command.log').read_text();stats['warnings'][n]=['\n'.join(raw.splitlines()[i:i+5])for i,l in enumerate(raw.splitlines())if re.search(r'Warning:|warning:|unsound|unsupported|skipp|error:|Fatal|User Error|assigns:missing',l,re.I)]
  if '-load'in cmd:
   e=Path(ia[ia.index('--eva')+1]);assert cmd[cmd.index('-load')+1]==str(e/(n.removesuffix('-combined')+'-eva.sav'));assert not any(x.endswith('.c')for x in cmd)
  else:
   assert [x for x in cmd if x.endswith('.c')]==expected_c+([str(D/'callers.c')]if is_eva else[]);assert cmd[cmd.index('-acsl-import')+1]==str(I/('false-contracts.acsl'if n=='false-target'else'contracts.acsl'))
  if '-wp'in cmd:
   select=[target]if n in ['false-target',target+'-independent']else[n.removesuffix('-combined'),target];assert cmd[cmd.index('-wp-fct')+1]==','.join(select);assert cmd[cmd.index('-rte-initialized')+1]==','.join(select);assert cmd[cmd.index('-wp-model')+1]=='Typed'and cmd[cmd.index('-wp-par')+1]=='1'and cmd[cmd.index('-wp-timeout')+1]=='1';jp=Path(cmd[cmd.index('-wp-report-json')+1]);rec={'complete':False,'exit':c['exit'],'timeout':c['timeout'],'selected':select,'console_scheduled':re.findall(r'\[wp\] (\d+) goals? scheduled',raw)}
   if jp.exists():
    inputs[str(jp)]=H(jp);rec['json_sha256']=H(jp)
    try:g=J(jp)
    except ValueError:g=None
    if c['exit']==0 and not c['timeout']and isinstance(g,list)and g:
     assert all(type(x.get('passed'))is bool and all(isinstance(x.get(k),str)for k in ['goal','function','property'])and isinstance(x.get('behavior',''),str)for x in g);k2=[(x['goal'],x.get('behavior',''))for x in g];k4=[(*a,x['function'],x['property'])for a,x in zip(k2,g)];assert len(g)==len(set(k2))==len(set(k4));assert all(x['passed']==(x.get('verdict')=='valid')and x['function']in select for x in g);rec.update(complete=True,total=len(g),valid=sum(x['passed']for x in g),rte=sum('_rte_'in x['goal']for x in g),unproved=[x for x in g if not x['passed']],functions_without_goals=sorted(set(select)-{x['function']for x in g}),console_matches_export=str(len(g))in rec['console_scheduled']);goals[row['name']+'/'+n]=k4
     if n=='false-target':rec['false_post_pieces']=[x for x in g if 'false_post'in x['property']];rec['whole_false_post_proved']=bool(rec['false_post_pieces'])and all(x['passed']for x in rec['false_post_pieces'])
    else:rec['diagnostic']='Empty/malformed/failed-command export remains nonpositive.'
   else:rec['diagnostic']='Missing JSON, nonpositive.'
   stats['wp'][n]=rec
  if is_eva:stats['eva'][n]={'completed':c['exit']==0 and not c['timeout'],'exit':c['exit'],'saved_context':(P/(n+'.sav')).exists(),'qualification':'Finite caller; Dead and contract-pruned paths are not full API coverage.'}
  if '-report-csv'in cmd:
   cp=Path(cmd[cmd.index('-report-csv')+1])
   if cp.exists():
    try:rows,meta=read_report(cp)
    except(AssertionError,UnicodeError)as e:
     if c['exit']==0 and not c['timeout']:raise
     rows=[];meta={'raw_sha256':H(cp),'rows':None,'failure':str(e)}
    selected=[x for x in rows if x['function']in[target,*F]];meta.update(selected_rows=selected,statuses=dict(collections.Counter(x['status']for x in selected)),from_rows=[x for x in rows if x['property kind']=='from clause']);stats['from']+=meta['from_rows'];csv[str(cp)]=meta;inputs[str(cp)]=H(cp)
 summary['formal'][row['name']]=stats
# Native schedules and oracles are bound to actual recorded processes.
T=A/'transient-02';summary['captures']['transient-02']=capture(T);cs=read(T/'commands.json');assert len(cs)==52 and read(T/'status.json')['failed_commands']==['original-fixed-oracle-run'];assert all(c['exit']==0 for c in cs if c['name']!='original-fixed-oracle-run')
for c in cs:
 d=T/c['name'];assert read(d/'argv.json')==c['argv']and read(d/'status.json')==c;argv.append({'phase':'transient-02',**c,'log_sha256':H(d/'command.log')})
identity=read(T/'body-identities.json');assert identity and all(x['body_tokens_equal']for x in identity)
for name in ['original','combined-retry']:
 raw=(T/(name+'-run')/'command.log').read_text();assert 'transient checks=92 scenarios=4 failed_allocations=16 libc_allocations=4'in raw;summary['native'][name]={'checks':92,'scenarios':4,'failed_malloc_calls':16,'real_libc_allocations':4,'log_sha256':H(T/(name+'-run')/'command.log')}
N=final/'open-native';assert read(N/'status.json')['failed_commands']==['original-fixed-oracle-run'];assert 'checks=1678 ignored_send_errors=4'in(N/'repaired-run/command.log').read_text();assert 'checks=1686 ignored_send_errors=4'in(N/'original-run/command.log').read_text();summary['native']['permanent']={'original_checks':1686,'combined_checks':1678,'rejected_modes':4,'stale_print_label':'ignored_send_errors counts four exercised cases; combined actually propagates INVALID_PARAMETER.'}
N=final/'read-native';assert read(N/'status.json')['failed_commands']==['original-witness-run'];raw=(N/'original-witness-run/command.log').read_text();assert 'stack-buffer-overflow'in raw and 'WRITE of size 1'in raw and 'tftpClientReadFile'in raw
fault=re.search(r'#1 .*? in tftpClientReadFile ([^\n]+):(\d+)\n',raw);assert fault
fault_source=Path(fault[1]);fault_line=int(fault[2]);assert fault_source==A/'native-assets-03/io-repair/original-unit.c';assert 'osMemcpy(data,'in fault_source.read_text().splitlines()[fault_line-1]
region=re.search(r'\[(\d+), (\d+)\) \'count\'.*?offset (\d+)',raw);assert region
lo,hi,invalid=map(int,region.groups());assert hi-lo==8 and invalid==hi
summary['native']['read_original_first_fault']={'source':str(fault_source),'source_sha256':H(fault_source),'line':fault_line,'literal':fault_source.read_text().splitlines()[fault_line-1],'access':'WRITE','width':1,'stack_region':[lo,hi],'invalid_stack_offset':invalid,'invalid_object_offset':invalid-lo,'qualification':'Actual memcpy first diagnostic frame then target callsite; eight-byte declared size_t count also used as data destination.'}
for stem in ['original','repaired']:
 pp=[(N/(stem+'-'+suffix+'-pp')/'command.log').read_text()for suffix in ['full','unit']];pieces=[]
 for text in pp:
  a,b=function_span(text,'tftpClientReadFile');pieces.append(''.join(text.splitlines(True)[a-1:b]))
 assert ic.c_tokens(pieces[0])==ic.c_tokens(pieces[1])
summary['native']['read']={name:{'log':str(N/(name+'-run')/'command.log'),'sha256':H(N/(name+'-run')/'command.log'),'output':(N/(name+'-run')/'command.log').read_text()}for name in ['repaired-witness','repaired-alias','repaired-matrix']}
for name,expected in [('repaired-witness','error=0 count=8 pos=8'),('repaired-alias','alias_capacity_checks=36'),('repaired-matrix','checks=1050917 write_cases=131359 read_cases=131359 alias_cases=33 error_cases=5 sparse_cases=10 helper_cases=4')]:
 assert (N/(name+'-run/command.log')).read_text().strip()==expected
# Match both changed executable definitions to the pinned combined source in
# every full/extracted original/candidate/false profile view actually imported.
combined=A/'combined-retry-01/forward/tftp/tftp_client.c';text=combined.read_text();identities=[]
for slug in ['open','io']:
 for view in ['original','candidate','false']:
  for suffix in ['.c','-unit.c']:
   f=A/'combined-retry-01'/(slug+'-assets')/view/('tftp/tftp_client'+suffix);t=f.read_text()
   for function in ['tftpClientOpenFile','tftpClientReadFile']:
    a,b=function_span(text,function);c,d=function_span(t,function)
    assert ic.c_tokens(''.join(text.splitlines(True)[a-1:b]))==ic.c_tokens(''.join(t.splitlines(True)[c-1:d]))
    identities.append({'function':function,'view':str(f),'sha256':H(f),'combined_sha256':H(combined),'body_tokens_equal':True})
summary['combined_body_identities']=identities
summary['runtime_capture_qualification']='Legacy runtime-v4 explicitly excludes __pycache__ under project/tool/input roots and enumerates supplied Why3 configs rather than the newer main default-config discovery. The separate complete Python stdlib root includes its caches. These captures do not inherit later main runtime-discovery coverage; -B prevents bytecode writes, not all cache reads.'
summary['limitations'].append(summary['runtime_capture_qualification'])
allocator_sources=[]
for view,name in [('original','original'),('candidate','combined-retry')]:
 src=A/'native-assets-03/transient'/view/'core/net_mem.c';assert src.read_bytes()==(R/'core/net_mem.c').read_bytes()
 build=read(T/(name+'-build')/'argv.json');assert str(src)in build and '-O1'in build and '-ffunction-sections'in build and '-Wl,--gc-sections'in build
 allocator_sources.append({'path':str(src),'sha256':H(src),'project_sha256':H(R/'core/net_mem.c'),'actual_build_argv_sha256':H(T/(name+'-build')/'argv.json')})
summary['native']['allocator_symbol_qualification']={'sources':allocator_sources,'qualification':'The actual unchanged whole net_mem.c is compiled with O1/function-sections/GC. memPoolAlloc has no standalone final nm symbol. Exact source/build inputs and osAllocMem/__wrap_malloc symbols are checked; no independent memPoolAlloc symbol-level reachability claim. The first validator incorrectly required that standalone symbol and is preserved as failed postprocessing.'}
# Existing successful nm/ldd processes are checked without rerunning them.
for directory,names,required in [
 (T,['original','combined-retry'],['tftpClientOpenFile','socketSendTo','udpSendDatagram','netBufferAlloc','osAllocMem','__wrap_malloc','tftpClientProcessEvents','tftpClientRetransmitPacket']),
 (final/'open-native',['original','repaired'],['tftpClientOpenFile','tftpClientOpenConnection','tftpClientSendRrqPacket','tftpClientSendWrqPacket']),
 (final/'read-native',['original-witness','repaired-witness','repaired-alias','repaired-matrix'],['tftpClientReadFile'])]:
 for name in names:
  nm=directory/(name+'-nm');ld=directory/(name+'-ldd');assert read(nm/'status.json')['exit']==0 and read(ld/'status.json')['exit']==0
  text=(nm/'command.log').read_text();assert all(re.search(r'(?m)^\w+\s+[TWtw]\s+'+re.escape(fn)+r'$',text)for fn in required),(str(directory),name,'missing actual linked symbol')
  assert 'libc.so.6'in(ld/'command.log').read_text()and'libasan.so'in(ld/'command.log').read_text()
summary['combined_source']={'path':str(A/'combined-retry-01/forward/tftp/tftp_client.c'),'sha256':H(A/'combined-retry-01/forward/tftp/tftp_client.c'),'patch':str(A/'combined-retry-01/combined.patch'),'patch_sha256':H(A/'combined-retry-01/combined.patch')};assert summary['combined_source']['sha256']=='79a423dd9a58cec872e4ce8ae7ae8d6bf5816b3992d69bcb8551e7039c1de4e5';summary['totals']={'complete_wp':sum(x['complete']for p in summary['formal'].values()for x in p['wp'].values()),'incomplete_wp':sum(not x['complete']for p in summary['formal'].values()for x in p['wp'].values()),'completed_eva':sum(x['completed']for p in summary['formal'].values()for x in p['eva'].values()),'failed_eva':sum(not x['completed']for p in summary['formal'].values()for x in p['eva'].values()),'csv_files':len(csv),'csv_rows':sum(x['rows']or 0 for x in csv.values()),'commands':len(argv)}
for name,data in [('summary.json',summary),('actual-argv.json',argv),('goal-identities.json',goals),('literal-csv-reports.json',csv)]: (O/name).write_text(json.dumps(data,indent=2)+'\n')
(O/'inputs-before.json').write_text(json.dumps(inputs,indent=2)+'\n');after={f:H(f)for f in inputs};(O/'inputs-after.json').write_text(json.dumps(after,indent=2)+'\n');assert after==inputs;(O/'status.json').write_text(json.dumps({'inputs_unchanged':True,'reviewed':False,'accepted':False,'certified':False,'totals':summary['totals']},indent=2)+'\n');print(json.dumps(summary['totals']))
