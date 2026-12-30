"""Future replay wrapper: complete installed share files plus snapshot/task/config inputs.
This does not extend any historical freeze retroactively. Run from CycloneTCP.
"""
import argparse,pathlib,json,sys,subprocess,hashlib,os,re,shutil,sysconfig
p=argparse.ArgumentParser();p.add_argument('--root',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--config',type=pathlib.Path,action='append',default=[]);p.add_argument('--input-root',type=pathlib.Path,action='append',default=[]);p.add_argument('command',nargs=argparse.REMAINDER);a=p.parse_args();r=a.root.resolve();w=pathlib.Path(__file__).resolve().parent;out=a.out.resolve();assert not out.is_relative_to(w);out.mkdir();cmd=a.command[1:] if a.command[:1]==['--'] else a.command;assert cmd
sys.path.insert(0,str(r/'proof/frama-c/codebase'));import verify_response_body as v
shares=[pathlib.Path('/opt/frama-c/share/frama-c'),pathlib.Path('/opt/frama-c/share/why3'),pathlib.Path('/home/moy/.opam/default/share/why3')]
assert all(x.is_dir() for x in shares)
env=dict(os.environ);env['PATH']=str(r.parent/'.proof-tools/bin')+':/home/moy/.opam/default/bin:'+env['PATH'];configs=[x.resolve() for x in a.config];readonly_roots=[x.resolve() for x in a.input_root];assert all(x.is_dir() for x in readonly_roots);assert all(not out.is_relative_to(x) for x in readonly_roots)
compiler=shutil.which('gcc',path=env['PATH']);native_headers=[pathlib.Path('/usr/include')]
for option in ['-print-file-name=include','-print-file-name=include-fixed']:
 header=pathlib.Path(subprocess.check_output([compiler,option],text=True).strip())
 if header.is_absolute() and header.is_dir():native_headers.append(header)
# The advertised library path may name helper tools rather than native plugins.
frama_binary=pathlib.Path(shutil.which('frama-c',path=env['PATH'])).resolve()
advertised_lib=subprocess.check_output([str(frama_binary),'-print-lib-path'],text=True).strip()
installed_lib=frama_binary.parent.parent/'lib'
plugin_roots=[installed_lib/'frama-c']+sorted(installed_lib.glob('frama-c-*'))
tool_paths={name:pathlib.Path(shutil.which(name,path=env['PATH'])).resolve() for name in ['frama-c','gcc','why3','alt-ergo','z3','cvc5','python3','nm','ldd','bash']}
assert tool_paths['python3']==pathlib.Path(sys.executable).resolve()
compiler_root=tool_paths['gcc'].parent.parent
python_stdlib=pathlib.Path(sysconfig.get_path('stdlib')).resolve()
complete_runtime_roots=[frama_binary.parent.parent,pathlib.Path('/home/moy/.opam/default/lib'),compiler_root,python_stdlib]
compiler_discovery=[];compiler_extra_files=set()
for mode,names in [('program',['cc1','collect2','as','ld','lto-wrapper']),('file',['crt1.o','Scrt1.o','crti.o','crtn.o','crtbegin.o','crtbeginS.o','crtend.o','crtendS.o','libc.so','libc_nonshared.a','libgcc.a','libgcc_s.so','libstdc++.so','libubsan.so','libubsan_preinit.o'])]:
 for name in names:
  option=('-print-prog-name=' if mode=='program' else '-print-file-name=')+name
  command=[str(tool_paths['gcc']),option];value=subprocess.check_output(command,text=True,env=env).strip()
  located=pathlib.Path(value) if pathlib.Path(value).is_absolute() else (pathlib.Path(shutil.which(value,path=env['PATH'])) if mode=='program' and shutil.which(value,path=env['PATH']) else None)
  found=located.resolve() if located is not None and located.is_file() else None
  if mode=='program':assert found,(name,value)
  if found:compiler_extra_files.add(found)
  compiler_discovery.append({'argv':command,'stdout':value,'resolved':str(found) if found else None,'kind':mode})

assert all(x.is_dir() for x in complete_runtime_roots)
assert plugin_roots and all(x.is_dir() for x in plugin_roots)
assert any((x/'core/wp.cmxs').is_file() for x in plugin_roots)
assert any((x/'core/eva.cmxs').is_file() for x in plugin_roots)
assert any((x/'core/from.cmxs').is_file() for x in plugin_roots)
# Pin transitive OCaml libraries (including Why3/Qed), private libz/libgmp,
# and ELF dependencies of the executable and all installed native plugins.
runtime_candidates=set(tool_paths.values())|compiler_extra_files
for runtime_root in complete_runtime_roots:
 for pattern in ['*.cmxs','*.so','*.so.*']:runtime_candidates.update(x.resolve() for x in runtime_root.rglob(pattern) if x.is_file())
elf_inputs=[];non_elf_inputs=[]
for candidate in sorted(runtime_candidates):
 with candidate.open('rb') as stream:header=stream.read(18)
 if header[:4]==b'\x7fELF':
  assert header[5] in (1,2),candidate
  kind=int.from_bytes(header[16:18],'little' if header[5]==1 else 'big')
  if kind in (2,3):elf_inputs.append(candidate)
  else:
   assert kind==1,(candidate,kind)
   non_elf_inputs.append(str(candidate))  # Captured ELF relocatable linker input, not a loaded runtime object.
 else:non_elf_inputs.append(str(candidate))

def has_dynamic_segment(path):
 with path.open('rb') as stream:
  h=stream.read(64);assert h[:4]==b'\x7fELF' and h[4] in (1,2) and h[5] in (1,2),path
  endian='little' if h[5]==1 else 'big'
  if h[4]==2:offset=int.from_bytes(h[32:40],endian);stride=int.from_bytes(h[54:56],endian);count=int.from_bytes(h[56:58],endian)
  else:offset=int.from_bytes(h[28:32],endian);stride=int.from_bytes(h[42:44],endian);count=int.from_bytes(h[44:46],endian)
  assert stride>=4 and 0<count<65535 and offset+stride*count<=path.stat().st_size,path
  types=[]
  for i in range(count):stream.seek(offset+i*stride);types.append(int.from_bytes(stream.read(4),endian))
  return 2 in types
elf_dependencies=set();elf_discovery=[]
for executable in elf_inputs:
 result=subprocess.run(['ldd',str(executable)],text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,env=env)
 static_no_loader=(result.returncode==1 and result.stdout.strip()=='not a dynamic executable' and not has_dynamic_segment(executable))
 assert result.returncode==0 or static_no_loader,(executable,result.stdout)
 assert 'not found' not in result.stdout,(executable,result.stdout)
 found=[]
 for name in re.findall(r'(?:=>[ \t]+|^[ \t]*)(/[^ \t\n]+)',result.stdout,re.M):
  dependency=pathlib.Path(name).resolve();assert dependency.is_file();elf_dependencies.add(dependency);found.append(str(dependency))
 elf_discovery.append({'argv':['ldd',str(executable)],'exit':result.returncode,'stdout':result.stdout,'resolved_files':found,'static_no_dynamic_segment':static_no_loader})
def capture():
 extra={p for root in shares+native_headers for p in root.rglob('*') if p.is_file()};extra.update(p for p in w.rglob('*') if p.is_file());extra.update(configs)
 for runtime_root in complete_runtime_roots:extra.update(p for p in runtime_root.rglob('*') if p.is_file())
 extra.update(elf_dependencies);extra.update(tool_paths.values());extra.update(compiler_extra_files)
 for root in readonly_roots:
  assert root.is_dir();extra.update(p for p in root.rglob('*') if p.is_file())
 for config in configs:
  for name in re.findall(r'^\s*driver\s*=\s*"([^"]+)"',config.read_text(),re.M):
   path=pathlib.Path(name);candidates=[path] if path.is_absolute() else [config.parent/path]+[root/path for root in shares]+[root/'drivers'/path for root in shares]+[root/'drivers'/(name+'.drv') for root in shares]
   found=[x for x in candidates if x.is_file()];assert found,('unresolved driver',config,name);extra.update(found)
 for tool in ['frama-c','gcc','why3','alt-ergo','z3','cvc5','python3','nm','ldd','bash']:
  located=shutil.which(tool,path=env['PATH']);assert located;extra.add(pathlib.Path(located).resolve())
 return v.inputs(extra)
before=capture();v.write_json(out/'inputs-before.json',before);v.write_json(out/'argv.json',cmd);v.write_json(out/'capture-scope.json',{'share_roots':[str(x) for x in shares],'all_share_files':True,'native_system_header_roots':[str(x) for x in native_headers],'native_system_headers_all_files':True,'native_header_discovery':[[compiler,'-print-file-name=include'],[compiler,'-print-file-name=include-fixed']],'configurations':[str(x) for x in configs],'readonly_input_roots':[str(x) for x in readonly_roots],'readonly_input_roots_all_files_including_pycache':True,'historical_runs_not_retroactively_covered':True,'advertised_lib_path':advertised_lib,'advertised_lib_exists':pathlib.Path(advertised_lib).exists(),'explicit_installed_plugin_roots':[str(x) for x in plugin_roots],'installed_plugin_roots_all_files':True,'complete_runtime_roots':[str(x) for x in complete_runtime_roots],'complete_runtime_roots_all_files':True,'elf_discovery':elf_discovery,'resolved_tools':{k:str(v) for k,v in tool_paths.items()},'compiler_toolchain_root':str(compiler_root),'python_stdlib_root':str(python_stdlib),'compiler_discovery':compiler_discovery,'non_elf_runtime_inputs':non_elf_inputs,'tool_runtime_scope':'Whole Frama-C installation, Opam lib, GCC toolchain, Python stdlib; resolved tools/compiler children/start files and ldd transitive dependencies. No historical coverage claim.','execution_path_environment':{k:env.get(k) for k in ['PATH','LD_LIBRARY_PATH','LIBRARY_PATH','CPATH','C_INCLUDE_PATH','CPLUS_INCLUDE_PATH','GCC_EXEC_PREFIX','COMPILER_PATH','PYTHONHOME','PYTHONPATH','LANG','LC_ALL']}})
try:
 with (out/'command.log').open('w') as stream:rc=subprocess.run(cmd,cwd=r,env=env,stdout=stream,stderr=subprocess.STDOUT).returncode
 v.write_json(out/'status.json',{'exit':rc})
finally:
 after=capture();v.write_json(out/'inputs-after.json',after);v.write_json(out/'freeze.json',{'unchanged':before==after,'count':len(before)});assert before==after
print('Full-share wrapped command exit:',rc);sys.exit(rc)
