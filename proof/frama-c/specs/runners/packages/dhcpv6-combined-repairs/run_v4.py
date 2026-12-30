"""Strict combined-current-source native matrix; never writes source/specs."""
from pathlib import Path
import argparse, os, sys, json, hashlib, subprocess, signal, time, shlex, re, shutil
from materialize_v2 import tokens, spans
from source_span import function_span
HERE=Path(__file__).resolve().parent
SHARES=('/opt/frama-c/share/frama-c','/opt/frama-c/share/why3','/home/moy/.opam/default/share/why3')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def write(p,x):p.write_text(json.dumps(x,indent=2)+'\n')
def files(root):
 return {p.resolve() for p in root.rglob('*') if p.is_file()} if root.is_dir() else set()
def main():
 p=argparse.ArgumentParser();p.add_argument('--root',type=Path,required=True);p.add_argument('--assets',type=Path,required=True);p.add_argument('--gcc',default='gcc');p.add_argument('--groups',nargs='+',choices=['relay','ia','messages','duid','status'],default=['relay','ia','messages','duid','status']);p.add_argument('--duid-modes',nargs='+',choices=['ethernet','nonethernet','nonethernet-vlan-off'],default=['ethernet','nonethernet','nonethernet-vlan-off']);p.add_argument('--out',type=Path,required=True);z=p.parse_args();R=z.root.resolve();A=z.assets.resolve();O=z.out.resolve()
 assert not O.exists() and not (R/'proof/frama-c/specs') in O.parents;O.mkdir(parents=True)
 env=dict(os.environ);env.update(PYTHONDONTWRITEBYTECODE='1',ASAN_OPTIONS='detect_leaks=0:abort_on_error=1',UBSAN_OPTIONS='halt_on_error=1:print_stacktrace=1')
 env['PATH']='/home/moy/.opam/default/bin:'+env['PATH'];gcc=Path(shutil.which(z.gcc,path=env['PATH'])).resolve()
 mat=json.loads((A/'materialization.json').read_text());assert mat['root']==str(R)
 for name,h in mat['source_files'].items():assert sha(Path(name))==h,name
 for rel,h in mat['expected_after'].items():assert sha(R/rel)==h,rel
 queries={}
 def query(name,cmd):
  q=subprocess.run(cmd,cwd=R,env=env,input='',text=True,capture_output=True,check=True);queries[name]={'argv':list(map(str,cmd)),'exit':q.returncode,'stdout':q.stdout,'stderr':q.stderr};write(O/'sdk-queries.json',queries);return q
 q=query('include-search',[str(gcc),'-E','-v','-x','c','-']);search=[];active=False
 for line in q.stderr.splitlines():
  if '#include <...> search starts here:' in line:active=True;continue
  if active and 'End of search list.' in line:break
  if active:search.append(Path(line.strip().removesuffix(' (framework directory)')))
 assert search and all(p.is_dir() for p in search)
 toolchain=gcc.parent.parent;compiler_root=toolchain/'lib/gcc' if toolchain in (Path('/usr'),Path('/usr/local')) else toolchain;roots={Path('/usr/include'),Path('/usr/local/include'),compiler_root,*search};sdk=set()
 for root in roots:
  # Deduplicate resolved paths and do not follow directory symlink cycles.
  seen=set()
  for directory,dirs,names in os.walk(root,followlinks=True):
   real=Path(directory).resolve()
   if real in seen:dirs[:]=[];continue
   seen.add(real)
   for name in names:
    f=Path(directory)/name
    if f.is_file():sdk.add(f.resolve())
 tools={gcc,Path(sys.executable).resolve(),Path('/lib/x86_64-linux-gnu/libc.so.6').resolve()}
 for name in ('cc1','collect2','as','ld','lto-wrapper'):
  value=query(name,[str(gcc),'-print-prog-name='+name]).stdout.strip();f=Path(value) if '/' in value else Path(shutil.which(value,path=env['PATH']));assert f.is_file();tools.add(f.resolve())
 for name in ('nm','ldd','addr2line'):tools.add(Path(shutil.which(name,path=env['PATH'])).resolve())
 model=set().union(*(files(Path(d)) for d in SHARES));fixed=files(HERE)|files(A)|tools|{Path(x) for x in mat['source_files']}
 # Source closure: all current production C/H plus consumed proof configuration.
 for tree in (R,R.parent/'Common',R.parent/'CycloneCRYPTO',R.parent/'CycloneSSL'):
  for directory,dirs,names in os.walk(tree):
   dirs[:]=[d for d in dirs if not d.startswith('.') and d not in ('proof','fixes')]
   fixed|={Path(directory)/n for n in names if Path(n).suffix in ('.c','.h')}
 fixed|=set().union(*(files(R/'proof/frama-c'/d/'config') for d in ('codebase','core','tcp'))) | files(R/'proof/frama-c/config')
 inventory=lambda:{str(f):sha(f) for f in sorted(fixed|sdk|model)}
 before=inventory();write(O/'inputs-before.json',before);write(O/'sdk-before.json',{str(f):before[str(f)] for f in sorted(sdk)});write(O/'models-before.json',{str(f):before[str(f)] for f in sorted(model)})
 write(O/'invocation.json',{'argv':[sys.executable,*sys.argv],'cwd':str(R),'environment':{k:env.get(k) for k in ('PATH','ASAN_OPTIONS','UBSAN_OPTIONS','LD_PRELOAD','CPATH','C_INCLUDE_PATH')},'gcc':str(gcc),'sdk_roots':list(map(str,roots)),'qualification':'Native finite matrix, no proof acceptance. All source/library/backend boundaries retained.'})
 rec=[];identities=[];dependencies={};runtime={};passed=False
 def execute(name,cmd,expect=0):
  d=O/name;d.mkdir();cmd=list(map(str,cmd));write(d/'argv.json',cmd);start=time.time();timed=False
  with (d/'command.log').open('wb') as f:
   proc=subprocess.Popen(cmd,cwd=R,env=env,stdout=f,stderr=subprocess.STDOUT,start_new_session=True)
   try:code=proc.wait(timeout=120)
   except subprocess.TimeoutExpired:timed=True;os.killpg(proc.pid,signal.SIGKILL);code=proc.wait()
  ok=not timed and (code==0 if expect==0 else code!=0)
  row={'name':name,'argv':cmd,'exit':code,'timeout':timed,'expected':'zero' if expect==0 else 'nonzero control/known strict failure','matches':ok,'seconds':time.time()-start};write(d/'status.json',row);rec.append(row);write(O/'commands.json',rec);print(name,code,flush=True)
  if not ok:raise RuntimeError('Unexpected command result: '+name)
  return (d/'command.log').read_text(errors='replace')
 flags=['-std=c11','-U__linux__','-U__FreeBSD__','-Wformat=2','-Werror=format','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration']
 opt=['-g','-O1','-fsanitize=address,undefined','-fno-sanitize-recover=all','-fno-omit-frame-pointer','-fno-pie','-no-pie','-ffunction-sections','-fdata-sections','-fno-builtin-memcmp']
 def front(g,mode=None):
  D=A/g;config=D/mode/'net_config.h' if mode else D/'net_config.h'
  return [str(gcc),'-include',str(config),'-iquote',str(D),'-I'+str(D),'-I'+str(R),'-I'+str(R.parent/'Common'),'-I'+str(R/'proof/frama-c/config'),'-I'+str(R/'config'),'-I'+str(R.parent/'CycloneCRYPTO'),'-I'+str(R.parent/'CycloneCRYPTO/config'),'-I'+str(R.parent/'CycloneSSL'),'-I'+str(R.parent/'CycloneSSL/config'),*flags]
 def linked(name,command,binary):
  execute(name+'-build',command+['-Wl,--gc-sections','-o',str(binary)])
  symbols=execute(name+'-nm',['nm',str(binary)]);libs=execute(name+'-ldd',['ldd',str(binary)])
  for path in re.findall(r'(?:=>\s+|^\s*)(/\S+)',libs,re.M):
   f=Path(path);assert f.is_file();runtime[str(f.resolve())]=sha(f.resolve())
  write(O/'runtime-before-execution.json',runtime);return symbols
 try:
  for g in z.groups:
   D=A/g;units=sorted(D.glob('*.c'));units=[f for f in units if f.name in ('native-unit.c','unit.c','fixed-direct.c','Common__cpu_endian.c','Common__os_port_none.c','abort-backends.c')]
   modes=z.duid_modes if g=='duid' else [None]
   for mode in modes:
    tag=g+('-'+mode if mode else '');base=front(g,mode)
    execute(tag+'-syntax',base+['-fsyntax-only',*units,*[f for f in D.glob('*.c') if f not in units]])
    deps=execute(tag+'-dependencies',base+['-M',*units,*[f for f in D.glob('*.c') if f not in units]])
    names=shlex.split(deps.replace('\\\n',' '));actual=set()
    for value in names:
     if value.endswith(':'):continue
     f=Path(value) if Path(value).is_absolute() else R/value
     if f.is_file():actual.add(f.resolve())
    absent=[str(f) for f in actual if str(f) not in before];assert not absent,absent
    dependencies[tag]={str(f):before[str(f)] for f in sorted(actual)};write(O/'dependencies.json',dependencies)
    execute(tag+'-profile',base+['-E','-dM',str(units[0])])
    # Token identity under actual preprocessing: compare each active complete body.
    ppunit={};span_cache={}
    for unit in units:
     ppunit[unit.name]=execute(tag+'-'+unit.stem+'-pp',base+['-E','-P',str(unit)])
    rows=[e for e in mat['definitions'] if e['group']==g];ppsource={}
    for src in dict.fromkeys(e['source'] for e in rows):
     ppsource[src]=execute(tag+'-source-'+Path(src).stem+'-pp',base+['-E','-P',src])
    for row in rows:
     us=ppunit[row['unit']];ss=ppsource[row['source']]
     if row['unit'] not in span_cache:span_cache[row['unit']]={n:(a,b) for a,b,n in spans(us)}
     if row['source'] not in span_cache:span_cache[row['source']]={n:(a,b) for a,b,n in spans(ss)}
     un=span_cache[row['unit']];sn=span_cache[row['source']];fn=row['function'];active=fn in un
     if not active and g=='duid' and mode in ('nonethernet','nonethernet-vlan-off') and fn=='nicGetLogicalInterface':
      assert fn in sn and 'dhcpv6ClientGenerateDuid' in un
      ta,tb=un['dhcpv6ClientGenerateDuid'];target=tokens(us[ta:tb])
      assert 'nicGetLogicalInterface(' not in target and 'context->interface->eui64' in target
      identities.append({'group':tag,'function':fn,'active':False,'matched':None,'classification':'Explicit unused helper exclusion in non-Ethernet selected unit; not a compiled-body comparison','target_no_nic_call':True,'target_uses_actual_eui64':True})
      continue
     if not active:
      for source_text in (us,ss):
       try:function_span(source_text,fn)
       except AssertionError:pass
       else:raise AssertionError((tag,fn,'unexpected missing enumeration'))
     assert active==(fn in sn),(tag,fn,'profile mismatch')
     if active:
      a,b=un[fn];c,d=sn[fn];body=us[a:b];hook=row['entry_hook']
      if hook:
       assert tokens(hook) in tokens(body);body=body.replace(hook.strip(),'')
      assert tokens(body)==tokens(ss[c:d]),(tag,fn,'body mismatch')
     identities.append({'group':tag,'function':fn,'active':active,'matched':True,'unit_preprocessed_sha256':hashlib.sha256(us.encode()).hexdigest(),'source_preprocessed_sha256':hashlib.sha256(ss.encode()).hexdigest()})
    write(O/'preprocessed-identities.json',identities)
    if g=='relay':
     binary=O/'relay';linked(tag,base+opt+[D/'native.c',*units],binary);execute('relay-desired',[binary,'desired']);execute('relay-false-oracle',[binary,'observe'],1)
    elif g in ('ia','messages'):
     for fixture in (['witness','regression'] if g=='ia' else ['witness','joint-witness','regression']):
      binary=O/(tag+'-'+fixture);linked(tag+'-'+fixture,base+opt+[D/(fixture+'.c'),*units],binary)
      if fixture=='regression':
       execute(tag+'-regression-run',[binary])
       if g=='messages':
        for control in ('null-context','short-xid-adv','short-xid-reply','admitted-free-adv','admitted-free-reply'):
         diagnostic=execute(tag+'-'+control,[binary,control],1);assert 'AddressSanitizer' in diagnostic or 'runtime error:' in diagnostic,control
      elif g=='ia':execute(tag+'-witness-run',[binary,'1']);execute(tag+'-false-oracle',[binary,'2'],1)
      else:
       for kind in ('advertise','reply','message-advertise','message-reply'):
        execute(tag+'-'+fixture+'-'+kind,[binary,kind,'1']);execute(tag+'-'+fixture+'-false-'+kind,[binary,kind,'2'],1)
       execute(tag+'-'+fixture+'-timer',[binary,'timer','2147483645']);execute(tag+'-'+fixture+'-false-timer',[binary,'timer','4294967295'],1)
    elif g=='duid':
     binary=O/tag;linked(tag,base+opt+[D/'native.c',*units],binary);execute(tag+'-run',[binary])
     for mode2 in ('null','interface','false'):execute(tag+'-'+mode2,[binary,mode2],1)
    elif g=='status':
     execute('status-whole-strict',base+['-fsyntax-only',R/'dhcpv6/dhcpv6_debug.c'],1)
     for fixture in ('native_regression','native_probe_corrected'):
      binary=O/fixture;linked(fixture,base+opt+[D/(fixture+'.c'),*units],binary)
      for mode2 in (('matrix','stream-error','false-oracle') if fixture=='native_regression' else ('positive','rejected')):execute('status-'+mode2,[binary,mode2],mode2=='false-oracle')
  passed=True
 finally:
  after=inventory();write(O/'inputs-after.json',after);write(O/'sdk-after.json',{str(f):after[str(f)] for f in sorted(sdk)});write(O/'models-after.json',{str(f):after[str(f)] for f in sorted(model)});rt={f:sha(Path(f)) for f in runtime};write(O/'runtime-after.json',rt)
  write(O/'status.json',{'schedule_completed':passed,'inputs_unchanged':before==after,'runtime_unchanged':runtime==rt,'sdk_files':len(sdk),'model_files':len(model),'commands':len(rec),'unexpected':[x['name'] for x in rec if not x['matches']],'reviewed':False,'accepted':False,'certified':False})
  for f in O.rglob('*'):
   if f.is_file():
    with f.open('rb') as stream:os.fsync(stream.fileno())
  assert before==after and runtime==rt,'Input changed during matrix'
if __name__=='__main__':main()
