#!/usr/bin/env python3
"""Outer SDK/tool/source capture; runs an unchanged inner replay command once."""
import argparse,pathlib,json,sys,os,subprocess,shutil,hashlib
sys.dont_write_bytecode=True
p=argparse.ArgumentParser();p.add_argument('--baseline',required=True,type=pathlib.Path);p.add_argument('--assets',required=True,type=pathlib.Path);p.add_argument('--child-out',required=True,type=pathlib.Path);p.add_argument('--out',required=True,type=pathlib.Path);p.add_argument('command',nargs=argparse.REMAINDER);args=p.parse_args()
r=pathlib.Path.cwd();a=args.assets.resolve();baseline=args.baseline.resolve();child_out=args.child_out.resolve();out=args.out.resolve();assert not child_out.exists();out.mkdir(exist_ok=False)
command=args.command[1:]if args.command and args.command[0]=='--'else args.command;assert command and all(isinstance(x,str)for x in command)
assert out not in [a,baseline,child_out]and baseline not in out.parents and child_out not in out.parents
sys.path.insert(0,str(r/'proof/frama-c/codebase'));import verify_response_body as v
v.write_json(out/'outer-invocation.json',{'argv':[sys.executable,*sys.argv],'cwd':str(r),'declared_assets':str(a),'child_out':str(child_out),'out':str(out)})
J=lambda p:json.loads(p.read_text());fp=J(baseline/'run-inputs.json')['fingerprint'];gcc=pathlib.Path(fp['executables']['gcc']['path']).resolve();assert v.digest(gcc)==fp['executables']['gcc']['sha256']
env=dict(os.environ);env['PATH']=str(r.parent/'.proof-tools/bin')+':/home/moy/.opam/default/bin:'+env['PATH']
queries={}
def query(name,argv):
 q=subprocess.run(argv,cwd=r,env=env,input='',text=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE,check=True)
 queries[name]={'argv':argv,'stdout':q.stdout,'stderr':q.stderr,'exit':q.returncode};v.write_json(out/'queries.json',queries);return q.stdout,q.stderr
_,err=query('include-search',[str(gcc),'-E','-v','-x','c','-'])
search=[];active=False
for line in err.splitlines():
 if '#include <...> search starts here:'in line:active=True;continue
 if active and 'End of search list.'in line:break
 if active:
  path=pathlib.Path(line.strip().removesuffix(' (framework directory)'));assert path.is_dir(),line;search.append(path)
assert search
toolchain=gcc.parent.parent;assert(toolchain/'bin').is_dir()and(toolchain/'lib').is_dir()
roots=[pathlib.Path('/usr/include'),pathlib.Path('/usr/local/include'),toolchain,*search]
roots=list(dict.fromkeys(str(p)for p in roots if p.is_dir()))
subtools={}
for name in ['cc1','collect2','as','ld','lto-wrapper']:
 value,_=query(name,[str(gcc),'-print-prog-name='+name]);value=value.strip();path=pathlib.Path(value)if'/'in value else pathlib.Path(shutil.which(value,path=env['PATH'])or value)
 assert path.is_file(),(name,value);subtools[name]={'reported':value,'resolved':str(path.resolve()),'sha256':v.digest(path.resolve())}
plugin,_=query('lto-plugin',[str(gcc),'-print-file-name=liblto_plugin.so']);plugin=pathlib.Path(plugin.strip())
if plugin.is_file():subtools['lto-plugin']={'reported':str(plugin),'resolved':str(plugin.resolve()),'sha256':v.digest(plugin.resolve())}
else:queries['lto-plugin']['qualification']='No regular plugin file reported. LTO is not requested by these C replay commands; compiler tree and actual cc1/collect2/as/ld/lto-wrapper remain captured.';v.write_json(out/'queries.json',queries)
resolved={k:{'path':x['path'],'resolved':str(pathlib.Path(x['path']).resolve()),'sha256':v.digest(pathlib.Path(x['path']).resolve())}for k,x in fp['executables'].items()}
resolved['python']={'path':sys.executable,'resolved':str(pathlib.Path(sys.executable).resolve()),'sha256':v.digest(pathlib.Path(sys.executable).resolve())}
for name in ['nm','ldd','addr2line','llvm-symbolizer']:
 if shutil.which(name,path=env['PATH']) is None:continue
 path=pathlib.Path(shutil.which(name,path=env['PATH']));resolved[name]={'path':str(path),'resolved':str(path.resolve()),'sha256':v.digest(path.resolve())}
shares=['/opt/frama-c/share/frama-c','/opt/frama-c/share/why3','/home/moy/.opam/default/share/why3']
def files_under(paths):
 files=set();seen=set()
 for root in paths:
  for directory,dirs,names in os.walk(root,followlinks=True):
   real=str(pathlib.Path(directory).resolve())
   if real in seen:dirs[:]=[];continue
   seen.add(real)
   for name in names:
    f=pathlib.Path(directory)/name
    if f.is_file():files.add(f.resolve())
 return files
def inventory():
 sdk=files_under(roots);models={p for d in shares for p in pathlib.Path(d).rglob('*')if p.is_file()}
 fixed={pathlib.Path(__file__).resolve(),a/'selection.json',pathlib.Path('/lib/x86_64-linux-gnu/libc.so.6')}
 for plugin_root in ['/opt/frama-c/lib/frama-c','/opt/frama-c/lib/frama-c-acsl-importer']:
  fixed|={p for p in pathlib.Path(plugin_root).rglob('*') if p.is_file()}
 fixed|={p for p in (r/'proof/frama-c/specs').rglob('*') if p.is_file()}
 fixed|={p for p in a.rglob('*')if p.is_file()and child_out not in p.parents and out not in p.parents and p.suffix in('.c','.h','.py','.patch','.acsl','.json')}
 fixed|={p for p in a.glob('scheduler-*')if p.is_file()}
 fixed|={p for p in (a.parent/'contracts').rglob('*')if p.is_file()}
 fixed|={p for p in [a.parent/'source-lineage.json',a.parent/'native-plan.json']if p.is_file()}
 fixed|={p for p in baseline.rglob('*')if p.is_file()and p.suffix in('.c','.h','.conf','.json','.txt')}
 fixed|={p for p in(r/'proof/frama-c/codebase').glob('*.json')if p.is_file()}
 fixed|={pathlib.Path(x['resolved'])for x in[*resolved.values(),*subtools.values()]}
 return sdk,models,v.inputs(sdk|models|fixed)
v.write_json(out/'queries.json',queries);v.write_json(out/'roots.json',{'system_header_search_roots':list(map(str,search)),'enumerated_roots':roots,'compiler_toolchain_root':str(toolchain),'resolved_tools':resolved,'compiler_subtools':subtools,'environment':{k:env.get(k)for k in ['PATH','CPATH','C_INCLUDE_PATH','COMPILER_PATH','GCC_EXEC_PREFIX','LIBRARY_PATH','LD_LIBRARY_PATH','LD_PRELOAD','ASAN_OPTIONS','LSAN_OPTIONS','UBSAN_OPTIONS','ASAN_SYMBOLIZER_PATH','LANG','LC_ALL','LC_CTYPE']},'scope':'Entire GCC toolchain and native include roots plus resolved subtools; not a whole-host/dynamic-library/Python-module freeze.'});v.write_json(out/'child-argv.json',command)
sdk,models,before=inventory();v.write_json(out/'inputs-before.json',before);v.write_json(out/'sdk-before.json',{str(p):before[str(p)]for p in sorted(sdk)});v.write_json(out/'installed-before.json',{str(p):before[str(p)]for p in sorted(models)})
print(json.dumps({'stage':'captured before child','sdk_files':len(sdk),'installed_files':len(models),'inputs':len(before)}),flush=True)
code=None
try:
 with(out/'child.log').open('w')as stream:code=subprocess.run(command,cwd=r,env=env,stdout=stream,stderr=subprocess.STDOUT).returncode
finally:
 sdk2,models2,after=inventory();v.write_json(out/'inputs-after.json',after);v.write_json(out/'sdk-after.json',{str(p):after[str(p)]for p in sorted(sdk2)});v.write_json(out/'installed-after.json',{str(p):after[str(p)]for p in sorted(models2)})
 status={'reviewed':False,'accepted':False,'certified':False,'child_exit':code,'inputs_unchanged':before==after,'sdk_paths_unchanged':sdk==sdk2,'installed_paths_unchanged':models==models2,'sdk_files':len(sdk),'installed_files':len(models),'roots':roots,'baseline_sdk_input_sha256':fp.get('sdk_input_sha256'),'no_retroactive_primary_or_parse_capture':True};v.write_json(out/'status.json',status)
for p in out.rglob('*'):
 if p.is_file():
  with p.open('rb') as f:os.fsync(f.fileno())
fd=os.open(out,os.O_RDONLY);os.fsync(fd);os.close(fd)
print(json.dumps(status));sys.exit(0 if code==0 and before==after and sdk==sdk2 and models==models2 else 1)
