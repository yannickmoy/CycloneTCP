import pathlib,json,hashlib,sys,os,argparse,subprocess,shlex,signal,time
sys.dont_write_bytecode=True
R=pathlib.Path.cwd();sys.path.insert(0,str(R/'proof/frama-c/codebase'));import verify_response_body as v
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parent.parent));from source_span import function_span
sys.path.insert(0,str(R/'proof/frama-c/specs/tools'));import import_contracts as ic
p=argparse.ArgumentParser();p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--assets',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);z=p.parse_args();A=z.assets.resolve();B=z.run.resolve();O=z.out.resolve();O.mkdir();J=lambda p:json.loads(p.read_text());M=J(A/'source-lineage.json');env=dict(os.environ);env['PATH']=str(R.parent/'.proof-tools/bin')+':/home/moy/.opam/default/bin:'+env['PATH'];env['ASAN_OPTIONS']='detect_leaks=0:abort_on_error=1';env['UBSAN_OPTIONS']='halt_on_error=1:print_stacktrace=1'
extra={p for root in [A,B,pathlib.Path(__file__).parent] for p in root.rglob('*') if p.is_file()};before=v.inputs(extra);v.write_json(O/'inputs-before.json',before);v.write_json(O/'invocation.json',{'argv':[sys.executable,*sys.argv],'cwd':str(R)})
prof=B/'tftp__tftp_client.c';args=shlex.split((prof/'native-command.txt').read_text());gcc=args[:args.index('-fsyntax-only')];records=[]
def execute(name,cmd):
 d=O/name;d.mkdir();v.write_json(d/'argv.json',cmd);start=time.time();timed=False
 with(d/'command.log').open('w')as f:
  q=subprocess.Popen(cmd,cwd=R,env=env,stdout=f,stderr=subprocess.STDOUT,start_new_session=True)
  try:rc=q.wait(timeout=120)
  except subprocess.TimeoutExpired:timed=True;os.killpg(q.pid,signal.SIGKILL);rc=q.wait()
 row={'name':name,'argv':cmd,'exit':rc,'timeout':timed,'seconds':time.time()-start};records.append(row);v.write_json(d/'status.json',row);v.write_json(O/'commands.json',records);print(name,rc,flush=True);return rc
try:
 identities=[]
 for view in ['original','candidate']:
  flags=[gcc[0],'-include',str(prof/'config/net_config.h'),'-iquote',str(A/view),'-I'+str(A/view),'-I'+str(A/view/'Common'),*gcc[1:]]
  for suffix in ['.c','-unit.c']:
   assert execute(view+suffix+'-pp',flags+['-E','-P',str(A/view/('tftp/tftp_client'+suffix))])==0
  texts=[(O/(view+suffix+'-pp')/'command.log').read_text()for suffix in ['.c','-unit.c']]
  parts=[]
  for text in texts:
   lo,hi=function_span(text,'tftpClientOpenFile');parts.append(''.join(text.splitlines(keepends=True)[lo-1:hi]))
  assert ic.c_tokens(parts[0])==ic.c_tokens(parts[1]);identities.append({'view':view,'body_tokens_equal':True,'raw_equal':parts[0]==parts[1],'pp_hashes':[v.digest(O/(view+s+'-pp')/'command.log')for s in ['.c','-unit.c']]})
  units=[str(A/view/(f if f=='core/net_misc.c' else f.replace('.c','-unit.c')))for f in M['units'] if f!='core/net.c']
  variants=[('original',[]) ,('original-fixed-oracle',['-DEXPECT_FIXED=1'])]if view=='original'else[('repaired',['-DEXPECT_FIXED=1'])]
  for tag,defs in variants:
   binary=O/(tag+'-native');cmd=flags+['-Wformat=2','-Werror=format','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration','-O1','-g','-fno-omit-frame-pointer','-fsanitize=address,undefined','-fno-pie','-no-pie','-ffunction-sections','-fdata-sections',*defs,str(A/'native.c'),str(A/'backends.c'),*units,'-Wl,--gc-sections','-o',str(binary)]
   assert execute(tag+'-build',cmd)==0;assert execute(tag+'-nm',['nm',str(binary)])==0;assert execute(tag+'-ldd',['ldd',str(binary)])==0
   code=execute(tag+'-run',[str(binary)]);assert code!=0 if tag=='original-fixed-oracle' else code==0
 v.write_json(O/'body-identities.json',identities)
finally:
 after=v.inputs(extra);v.write_json(O/'inputs-after.json',after);v.write_json(O/'status.json',{'inputs_unchanged':before==after,'commands':len(records),'failed_commands':[x['name'] for x in records if x['exit']!=0],'reviewed':False,'accepted':False,'certified':False});assert before==after
