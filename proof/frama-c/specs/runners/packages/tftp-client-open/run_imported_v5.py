import pathlib,json,sys,os,argparse,subprocess,shlex,signal,time,hashlib
sys.dont_write_bytecode=True
p=argparse.ArgumentParser();p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--assets',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--phase',required=True,choices=['assess-eva','assess-wp','final-eva','final-wp']);p.add_argument('--eva',type=pathlib.Path);p.add_argument('--imports',type=pathlib.Path,required=True);z=p.parse_args();R=pathlib.Path.cwd();A=z.assets.resolve();B=z.run.resolve();I=z.imports.resolve();O=z.out.resolve();O.mkdir();sys.path.insert(0,str(R/'proof/frama-c/codebase'));import verify_response_body as v
J=lambda p:json.loads(p.read_text());M=J(A/'source-lineage.json');cons=J(I/'consumption.json');assert J(I/'status.json')['inputs_unchanged'] and cons['source_body_tokens_unchanged'];assert all(x['normalized_interface_equal'] for x in cons['matched']);assert v.digest(I/'contracts.acsl')==cons['contracts_sha256'];assert all(v.digest(pathlib.Path(k))==h for k,h in cons['view_inputs'].items());env=dict(os.environ);env['PATH']=str(R.parent/'.proof-tools/bin')+':/home/moy/.opam/default/bin:'+env['PATH'];env['PYTHONDONTWRITEBYTECODE']='1';env['ASAN_OPTIONS']='detect_leaks=0:abort_on_error=1';env['UBSAN_OPTIONS']='halt_on_error=1:print_stacktrace=1'
for x in M['files'].values():assert v.digest(pathlib.Path(x['path']))==x['sha256']
prof=B/'tftp__tftp_client.c';base=shlex.split((prof/'tftpClientOpenFile/command.txt').read_text());base=base[:base.index('-then')];strategies=[str((R/x).resolve())for x in base if x.endswith('.c')and'strategies.c'in x];base=[x for x in base if not x.endswith('.c')];ci=next(i for i,x in enumerate(base)if x.startswith('-cpp-extra-args='));cpp=base[ci].split('=',1)[1];native=shlex.split((prof/'native-command.txt').read_text());gcc=native[:native.index('-fsyntax-only')]
def front(view):
 c=base.copy();c[ci]='-cpp-extra-args='+shlex.join(['-include',str(prof/'config/net_config.h'),'-iquote',str(I/'imported'),'-I'+str(I/'imported'),'-I'+str(I/'imported/Common')])+' '+cpp;return c+['-acsl-import-keep-unused-symbols','-acsl-import',str(I/('false-contracts.acsl' if view=='false' else 'contracts.acsl'))]
def ng(view):return[gcc[0],'-include',str(prof/'config/net_config.h'),'-iquote',str(A/view),'-I'+str(A/view),'-I'+str(A/view/'Common'),*gcc[1:]]
def units(view,native=False):return[str(I/'imported'/f.replace('.c','-unit.c'))for f in M['units']if not(native and f=='core/net.c')]
flags=['-Wformat=2','-Werror=format','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration'];records=[]
models={p for d in ['/opt/frama-c/share/frama-c','/opt/frama-c/share/why3','/home/moy/.opam/default/share/why3']for p in pathlib.Path(d).rglob('*')if p.is_file()};extra=models|{p for p in A.rglob('*')if p.is_file()}|{p for p in B.rglob('*')if p.is_file()and p.suffix in('.c','.h','.conf','.json','.txt')}
extra|={p for p in I.rglob('*') if p.is_file()}
if z.eva:extra|={p for p in z.eva.resolve().rglob('*')if p.is_file()}
before=v.inputs(extra);v.write_json(O/'inputs-before.json',before);v.write_json(O/'models-before.json',{str(p):before[str(p)]for p in sorted(models)});v.write_json(O/'invocation.json',{'argv':[sys.executable,*sys.argv],'cwd':str(R),'phase':z.phase,'catalog_sha256':v.digest(A/'catalog.json'),'environment':{k:env.get(k)for k in ['PATH','ASAN_OPTIONS','UBSAN_OPTIONS']}})
if z.eva:
 E=z.eva.resolve();assert J(E/'status.json')['inputs_unchanged'];assert J(E/'inputs-before.json')==J(E/'inputs-after.json');assert all(before.get(k)==h for k,h in J(E/'inputs-before.json').items());assert J(E/'invocation.json')['catalog_sha256']==v.digest(A/'catalog.json')
def execute(name,cmd):
 d=O/name;d.mkdir();v.write_json(d/'argv.json',cmd);(d/'command.txt').write_text(shlex.join(cmd)+'\n');finputs={str(pathlib.Path(x).resolve()):v.digest(pathlib.Path(x))for x in cmd if '/'in x and not x.startswith('-')and pathlib.Path(x).is_file()};v.write_json(d/'actual-inputs-before.json',finputs);start=time.time();timed=False
 with(d/'command.log').open('w')as stream:
  q=subprocess.Popen(cmd,cwd=R,env=env,stdout=stream,stderr=subprocess.STDOUT,start_new_session=True)
  try:code=q.wait(timeout=120)
  except subprocess.TimeoutExpired:timed=True;os.killpg(q.pid,signal.SIGKILL);code=q.wait()
 after={k:v.digest(pathlib.Path(k))for k in finputs};assert finputs==after;v.write_json(d/'actual-inputs-after.json',after);rec={'name':name,'argv':cmd,'exit':code,'timeout':timed,'seconds':time.time()-start};records.append(rec);v.write_json(d/'status.json',rec);v.write_json(O/'commands.json',records);print(name,code,flush=True);return code
F=['proofOpenAvailable','proofOpenFull','proofFileAbsent','proofFileNullName','proofFileReadReady','proofFileWriteReady','proofFileRejected','proofFileFull','proofFileLongRead','proofFileLongWrite'];scopes={f:['tftpClientOpenConnection','tftpClientCloseConnection'] if f.startswith('proofOpen') else ['tftpClientOpenFile','tftpClientOpenConnection','tftpClientCloseConnection'] for f in F}
def wp(name,f,view='candidate',fixture=None,load=None,prop=None):
 c=front(view)+units(view)+strategies+([str(A/fixture)]if fixture else[])if load is None else['frama-c','-wp-why3-config',str(B/'why3.conf'),'-load',str(load)]
 execute(name,c+['-then','-wp','-wp-model','Typed','-wp-rte','-wp-fct',f,'-rte-initialized',f,'-warn-invalid-pointer','-wp-init-const','-wp-no-init-summarize-array','-wp-literals','-wp-split','-wp-no-pruning','-wp-cache','none','-wp-par','1','-wp-timeout','1','-wp-prover','qed,alt-ergo,z3,cvc5','-wp-session',str(O/(name+'-session')),'-wp-out',str(O/(name+'-goals')),'-wp-report-json',str(O/(name+'.json'))]+(['-wp-prop',prop]if prop else[])+['-then','-report','-report-csv',str(O/(name+'.csv'))])
try:
 if z.phase=='setup':
  for view in ['original','candidate','false']:execute(view+'-parse',front(view)+units(view)+strategies+['-print-libc','-print','-ocode',str(O/(view+'-parsed.c'))])
  for f in ['callers.c','negative.c']:execute(f+'-parse',front('candidate')+units('candidate')+strategies+[str(A/f),'-print-libc','-print','-ocode',str(O/(f+'-parsed.c'))])
  for view in ['original','candidate']:
   execute(view+'-native-fixtures',ng(view)+flags+['-fsyntax-only',str(A/'native.c'),str(A/'backends.c'),str(A/'callers.c'),str(A/'negative.c'),*units(view,native=True)])
   for rel in M['units']:
    tag=rel.replace('/','_');execute(view+'-'+tag+'-whole',ng(view)+flags+['-fsyntax-only',str(A/view/rel)])
    execute(view+'-'+tag+'-whole-pp',ng(view)+['-E','-P',str(A/view/rel)])
    execute(view+'-'+tag+'-unit-pp',ng(view)+['-E','-P',str(A/view/rel.replace('.c','-unit.c'))])
   execute(view+'-dependencies',ng(view)+['-M',str(A/'native.c'),str(A/'backends.c'),*units(view,native=True)])
  execute('profile',ng('candidate')+['-E','-dM',str(A/'candidate/tftp/tftp_client.c')])
 elif z.phase.endswith('eva'):
  for f in F:
   name=f+'-eva';sel=','.join([f,*scopes[f]]);execute(name,front('candidate')+units('candidate')+strategies+[str(A/'callers.c'),'-main',f,'-no-lib-entry','-then','-rte','-rte-select',sel,'-rte-initialized',sel,'-warn-invalid-pointer','-then','-no-rte','-deps','-show-indirect-deps','-from-verify-assigns','-eva','-eva-precision','4','-eva-no-remove-redundant-alarms','-then','-report','-report-csv',str(O/(name+'.csv')),'-save',str(O/(name+'.sav'))])
 elif z.phase.endswith('wp'):
  assert z.eva
  if z.phase=='assess-wp':
   for name,f in [('locks','osAcquireMutex,osReleaseMutex,netLock,netUnlock'),('clock-events','osGetSystemTime,osSetEvent,osResetEvent,osWaitForEvent'),('ports','udpIsPortInUse,udpGetDynamicPort'),('window','tcpComputeWindowScaleFactor'),('tcp-fallback','tcpKillOldestConnection'),('allocator','socketAllocate'),('open-setters','socketOpenEx,socketSetInterface,socketSetTimeout'),('socket-close','socketClose'),('connection','tftpClientCloseConnection'),('udp-receive','udpReceiveDatagram,udpUpdateEvents'),('socket-receive','socketReceiveFrom')]:wp('helper-'+name,f)
   wp('false-targets',','.join(M['targets']),'false');wp('missing','badOpenNull,badOpenUninitialized,badFileStorage,badFileUninitialized,admittedOpenSocket,admittedOpenNetwork,admittedFileSocket',fixture='negative.c')
   for f in F:wp(f+'-modular',f,fixture='callers.c')
  if z.phase=='final-wp':wp('false-targets',','.join(M['targets']),'false',prop='false_post')
  for f in M['targets']:wp(f+'-independent',f)
  for f in F:
   en=f+'-eva';state=z.eva.resolve()/(en+'.sav');rec=J(z.eva.resolve()/en/'status.json')
   if state.exists()and rec['exit']==0 and not rec['timeout']:wp(f+'-combined',','.join([f,*scopes[f]]),load=state)
   else:v.write_json(O/(f+'-combined-skipped.json'),{'eva_status':rec,'qualification':'No successful saved context; nonpositive.'})
 elif z.phase=='native':
  for view in ['original','candidate']:
   binary=O/(view+'-native');code=execute(view+'-build',ng(view)+flags+['-O1','-g','-fno-omit-frame-pointer','-fsanitize=address,undefined','-fno-pie','-no-pie','-ffunction-sections','-fdata-sections',str(A/'native.c'),str(A/'backends.c'),*units(view,native=True),'-Wl,--gc-sections','-o',str(binary)])
   if code==0:
    execute(view+'-nm',['nm',str(binary)]);execute(view+'-ldd',['ldd',str(binary)]);assert execute(view+'-positive',[str(binary)])==0
    if view=='candidate':
     for mode in ['deinit-invalid','deinit-readonly','file-invalid','file-readonly','deinit-socket','file-socket','deinit-network','file-network']:execute(mode,[str(binary),mode])
finally:
 after=v.inputs(extra);v.write_json(O/'inputs-after.json',after);v.write_json(O/'models-after.json',{str(p):after[str(p)]for p in sorted(models)});v.write_json(O/'status.json',{'inputs_unchanged':before==after,'commands':len(records),'failed_commands':[x['name']for x in records if x['exit']!=0],'reviewed':False,'accepted':False,'certified':False});assert before==after
 for f in O.rglob('*'):
  if f.is_file():
   with f.open('rb')as stream:os.fsync(stream.fileno())
 fd=os.open(O,os.O_RDONLY);os.fsync(fd);os.close(fd)
