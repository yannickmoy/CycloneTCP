"""Finite actual-body transport-error/retry regression; error-only malloc injection."""
import argparse,pathlib,json,sys,os,shlex,subprocess,signal,time,hashlib
p=argparse.ArgumentParser();p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--assets',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);z=p.parse_args();R=pathlib.Path.cwd();A=z.assets.resolve();B=z.run.resolve();O=z.out.resolve();assert not O.exists();O.mkdir();P=pathlib.Path(__file__).resolve().parent;sys.path.insert(0,str(R/'proof/frama-c/codebase'));import verify_response_body as v
sys.path.insert(0,str(R/'proof/frama-c/specs/runners/packages/tftp-client-open'));from source_span import function_span
sys.path.insert(0,str(R/'proof/frama-c/specs/tools'));import import_contracts as ic
J=lambda p:json.loads(p.read_text());M=J(A/'source-lineage.json');pr=B/'tftp__tftp_client.c';args=shlex.split((pr/'native-command.txt').read_text());gcc=args[:args.index('-fsyntax-only')];extra={f for d in [A,B,P]for f in d.rglob('*')if f.is_file()};before=v.inputs(extra);v.write_json(O/'inputs-before.json',before);v.write_json(O/'invocation.json',{'argv':[sys.executable,*sys.argv],'cwd':str(R)});env=dict(os.environ);env.update(ASAN_OPTIONS='detect_leaks=0:abort_on_error=1',UBSAN_OPTIONS='halt_on_error=1:print_stacktrace=1',PYTHONDONTWRITEBYTECODE='1');cmds=[];identities=[]
def run(n,cmd):
 d=O/n;d.mkdir();v.write_json(d/'argv.json',cmd);start=time.time();timed=False
 with(d/'command.log').open('w')as f:
  q=subprocess.Popen(cmd,cwd=R,env=env,stdout=f,stderr=subprocess.STDOUT,start_new_session=True)
  try:rc=q.wait(timeout=120)
  except subprocess.TimeoutExpired:timed=True;os.killpg(q.pid,signal.SIGKILL);rc=q.wait()
 row={'name':n,'argv':cmd,'exit':rc,'timeout':timed,'seconds':time.time()-start};cmds.append(row);v.write_json(d/'status.json',row);v.write_json(O/'commands.json',cmds);print(n,rc,flush=True);return rc
flags=['-Wformat=2','-Werror=format','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration','-O1','-g','-fno-omit-frame-pointer','-fsanitize=address,undefined','-fno-pie','-no-pie','-ffunction-sections','-fdata-sections']
def piece(s,n):
 a,b=function_span(s,n);return ''.join(s.splitlines(True)[a-1:b])
try:
 for view in ['original','candidate']:
  ng=[gcc[0],'-include',str(pr/'config/net_config.h'),'-iquote',str(A/view),'-I'+str(A/view),'-I'+str(A/view/'Common'),*gcc[1:]]
  units=[str(A/view/(f if f in ['core/net_misc.c','core/net_mem.c']else f.replace('.c','-unit.c')))for f in M['units']]
  assert run(view+'-syntax',ng+flags+['-fsyntax-only',str(A/'native.c'),str(A/'backends.c'),*units])==0
  assert run(view+'-dependencies',ng+['-M',str(A/'native.c'),str(A/'backends.c'),*units])==0
  census={'tftp/tftp_client.c':['tftpClientOpenFile']}
  if view=='candidate':census['tftp/tftp_client.c'].append('tftpClientReadFile')
  for x in M['native_additions']:
   if x['view']==view:census.setdefault(x['rel'],[]).append(x['function'])
  for rel,names in census.items():
   texts=[];paths=[]
   for suffix in ['full','unit']:
    file=A/view/(rel if suffix=='full'else rel.replace('.c','-unit.c'));tag=view+'-'+rel.replace('/','_')+'-'+suffix;assert run(tag,ng+['-E','-P',str(file)])==0;log=O/tag/'command.log';texts.append(log.read_text());paths.append({'path':str(log),'sha256':v.digest(log)})
   for n in names:
    parts=[piece(s,n)for s in texts];eq=ic.c_tokens(parts[0])==ic.c_tokens(parts[1]);identities.append({'view':view,'relative_source':rel,'function':n,'body_tokens_equal':eq,'raw_equal':parts[0]==parts[1],'pp':paths,'instrumentation':'none'});assert eq,(view,n)
  defs=[('original',[]) ,('original-fixed-oracle',['-DEXPECT_FIXED=1'])]if view=='original'else[('combined',['-DEXPECT_FIXED=1'])]
  for name,mac in defs:
   b=O/(name+'-native');assert run(name+'-build',ng+flags+mac+[str(A/'native.c'),str(A/'backends.c'),*units,'-Wl,--gc-sections','-Wl,--wrap=malloc','-o',str(b)])==0;assert run(name+'-nm',['nm',str(b)])==0;assert run(name+'-ldd',['ldd',str(b)])==0
   rc=run(name+'-run',[str(b)]);assert (rc!=0 and 'check 'in(O/(name+'-run')/'command.log').read_text())if name=='original-fixed-oracle'else rc==0
 v.write_json(O/'body-identities.json',identities)
finally:
 after=v.inputs(extra);v.write_json(O/'inputs-after.json',after);v.write_json(O/'status.json',{'inputs_unchanged':before==after,'commands':len(cmds),'failed_commands':[x['name']for x in cmds if x['exit']!=0],'reviewed':False,'accepted':False,'certified':False});assert before==after
