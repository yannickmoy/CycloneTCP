"""Finite exact enabled trace observations; actual formatter, stdio and noRTOS bodies."""
import argparse,pathlib,json,sys,subprocess,shlex,re,resource,hashlib,difflib,os,ipaddress
p=argparse.ArgumentParser();p.add_argument('--baseline',type=pathlib.Path,required=True);p.add_argument('--prepared',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--capture',type=pathlib.Path,required=True);p.add_argument('--profile',type=pathlib.Path,required=True);p.add_argument('--original',type=pathlib.Path,required=True);a=p.parse_args();root=pathlib.Path.cwd();here=pathlib.Path(__file__).resolve().parent;out=a.out.resolve();out.mkdir();sys.path.insert(0,str(root/'proof/frama-c'));import verify
h=lambda b:hashlib.sha256(b).hexdigest();raw=shlex.split((a.baseline/'ipv6__slaac_misc.c/native-command.txt').read_text());native=[x for x in raw[:-1] if x!='-fsyntax-only']+['-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=undefined','-fno-sanitize-recover=all'];selection={'CycloneTCP/ipv6/slaac_misc.c':['slaacDumpConfig'],'CycloneTCP/ipv6/ipv6.c':['ipv6AddrToString'],'Common/os_port_none.c':['osSuspendAllTasks','osResumeAllTasks'],'Common/cpu_endian.c':['swapInt16']};stages=[]
def run(name,cmd):
 d=out/name;d.mkdir();(d/'argv.json').write_text(json.dumps(cmd,indent=2)+'\n')
 with (d/'stdout.log').open('w') as f,(d/'stderr.log').open('w') as e:
  try:rc=subprocess.run(cmd,cwd=root,stdout=f,stderr=e,timeout=100,preexec_fn=lambda:resource.setrlimit(resource.RLIMIT_CORE,(0,0))).returncode
  except subprocess.TimeoutExpired:rc='wall_timeout'
 (d/'status.json').write_text(json.dumps({'exit':rc})+'\n');stages.append({'name':name,'exit':rc});(out/'stages.json').write_text(json.dumps(stages,indent=2)+'\n');print(name,rc,flush=True);return rc
pattern=r'(?m)^[A-Za-z_][^\n;{}]*\bNAME\s*\([^;{}]*\)\s*\{'
def region(text,fn):
 matches=list(re.finditer(pattern.replace('NAME',re.escape(fn)),text));assert len(matches)==1,(fn,len(matches));m=matches[0];brace=m.end()-1;depth=0
 for token in re.finditer(r'"(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\'|/\*[\s\S]*?\*/|//[^\n]*|[{}]',text[brace:]):
  if token.group()=='{':depth+=1
  elif token.group()=='}':
   depth-=1
   if depth==0:return m.start(),brace+token.end(),text[m.start():brace+token.end()]
 raise AssertionError(fn)
identity={};pp_original={};objects={};global_audit={}
from source_guard import checked_tokens
original_run=a.original.resolve()
old_stages=json.loads((original_run/'stages.json').read_text());assert len(old_stages)==34 and all(x['name'].startswith('original-') for x in old_stages)
assert json.loads((original_run.parent/'native1-full/freeze.json').read_text())['unchanged']
assert json.loads((original_run.parent/'native1-full/status.json').read_text())['exit']==1
old_log=(original_run.parent/'native1-full/command.log').read_text();assert 'assert verify.tokens(path.read_text())==verify.tokens(original.read_text())' in old_log and old_log.rstrip().endswith('AssertionError')
for artifact in original_run.iterdir():
 if artifact.name.startswith('original-'):(out/artifact.name).symlink_to(artifact,target_is_directory=artifact.is_dir())
for source,functions in selection.items():
 stem=source.replace('/','_');pp=(original_run/('original-pp-'+stem)/'stdout.log').read_text();pp_original[source]=pp
 first=re.search(r'(?m)^[A-Za-z_][A-Za-z_0-9 *]*\b([A-Za-z_][A-Za-z_0-9]*)\s*\([^;{}]*\)\s*\{',(root.parent/source).read_text());assert first
 prefix_end=region(pp,first.group(1))[0];pieces=[]
 whole=json.loads((original_run/('original-whole-strict-'+stem)/'status.json').read_text())['exit']
 for fn in functions:
  start,stop,body=region(pp,fn);pieces.append((start,body));identity['original/'+fn]={'source':source,'full_preprocessing_sha256':h(pp.encode()),'definition_sha256':h(body.encode()),'definition_tokens_sha256':h(json.dumps(verify.tokens(body)).encode()),'prefix_sha256':h(pp[:prefix_end].encode()),'whole_TU_strict_exit':whole}
 assert (original_run/('original-'+stem+'.i')).read_text()==pp[:prefix_end]+'\n'+'\n'.join(x[1] for x in sorted(pieces))+'\n'
for label,tree in [('candidate',a.prepared.resolve()/'project')]:
 objects[label]=[]
 for source,functions in selection.items():
  original=root.parent/source;path=tree/source;guard=checked_tokens(original.read_text(),path.read_text(),source,verify.tokens);(out/(source.replace('/','_')+'-source-guard.json')).write_text(json.dumps(guard,indent=2)+'\n')
  # Candidate include roots precede original roots, while baseline configuration
  # and system/library include paths remain the exact captured recipe.
  cmd=native[:1]+['-I'+str(tree/'CycloneTCP'),'-I'+str(tree/'Common')]+native[1:]
  stem=source.replace('/','_');name=label+'-pp-'+stem;assert run(name,cmd+['-E','-P',str(path)])==0;pp=(out/name/'stdout.log').read_text()
  assert run(label+'-deps-'+stem,cmd+['-M','-MT','proof_inputs',str(path)])==0
  whole=run(label+'-whole-strict-'+stem,cmd+['-Wall','-Wextra','-Werror','-Wno-unused-parameter','-fsyntax-only',str(path)])
  first=re.search(r'(?m)^[A-Za-z_][A-Za-z_0-9 *]*\b([A-Za-z_][A-Za-z_0-9]*)\s*\([^;{}]*\)\s*\{',path.read_text());assert first
  prefix_end=region(pp,first.group(1))[0];pieces=[]
  for fn in functions:
   start,stop,body=region(pp,fn);assert start>=prefix_end;pieces.append((start,body))
   row={'source':source,'full_preprocessing_sha256':h(pp.encode()),'definition_sha256':h(body.encode()),'definition_tokens_sha256':h(json.dumps(verify.tokens(body)).encode()),'prefix_sha256':h(pp[:prefix_end].encode()),'whole_TU_strict_exit':whole}
   identity[label+'/'+fn]=row
   if label=='candidate':assert row['definition_tokens_sha256']==identity['original/'+fn]['definition_tokens_sha256']
  if label=='original':pp_original[source]=pp
  else:
   assert verify.tokens(pp_original[source])==verify.tokens(pp)
   (out/(stem+'-preprocessing.diff')).write_text(''.join(difflib.unified_diff(pp_original[source].splitlines(True),pp.splitlines(True),fromfile='original',tofile='candidate')))
  unit=out/(label+'-'+stem+'.i');unit.write_text(pp[:prefix_end]+'\n'+'\n'.join(x[1] for x in sorted(pieces))+'\n');obj=unit.with_suffix('.o')
  strict=run(label+'-selected-strict-'+stem,cmd+['-Wall','-Wextra','-Werror','-Wno-unused-parameter','-fsyntax-only',str(unit)])
  warning=[]
  if source=='CycloneTCP/core/net.c' and strict!=0:
   diagnostic=(out/(label+'-selected-strict-'+stem)/'stderr.log').read_text();assert 'netDefaultContext' in diagnostic and 'unused-variable' in diagnostic;warning=['-Wno-unused-variable']
   assert run(label+'-selected-qualified-'+stem,cmd+['-Wall','-Wextra','-Werror','-Wno-unused-parameter']+warning+['-fsyntax-only',str(unit)])==0
  else:assert strict==0
  compiled=run(label+'-compile-'+stem,cmd+['-Wall','-Wextra','-Werror','-Wno-unused-parameter']+warning+['-c',str(unit),'-o',str(obj)])
  if compiled!=0:
   diagnostic=(out/(label+'-compile-'+stem)/'stderr.log').read_text()
   assert source=='CycloneTCP/core/net.c' and warning==[] and 'netDefaultContext' in diagnostic and 'unused-variable' in diagnostic
   warning=['-Wno-unused-variable']
   assert run(label+'-compile-qualified-'+stem,cmd+['-Wall','-Wextra','-Werror','-Wno-unused-parameter']+warning+['-c',str(unit),'-o',str(obj)])==0
  objects[label].append(str(obj))
 fixturecmd=native[:1]+['-I'+str(tree/'CycloneTCP'),'-I'+str(tree/'Common')]+native[1:]
 assert run(label+'-fixture-deps',fixturecmd+['-M','-MT','proof_inputs',str(here/'native.c')])==0
 binary=out/(label+'-native');assert run(label+'-build',fixturecmd+['-Wall','-Wextra','-Werror','-Wno-unused-parameter']+objects[label]+[str(here/'native.c'),'-Wl,--gc-sections','-o',str(binary)])==0
 assert run(label+'-binary-ldd',['ldd',str(binary)])==0
 dependencies=[]
 captured=json.loads((a.capture/'inputs-before.json').read_text())
 raw_ldd=(out/(label+'-binary-ldd')/'stdout.log').read_text();assert 'not found' not in raw_ldd
 for name in re.findall(r'(?:=>[ \t]+|^[ \t]*)(/[^ \t\n]+)',raw_ldd,re.M):
  dependency=pathlib.Path(name).resolve();assert str(dependency) in captured,dependency
  assert h(dependency.read_bytes())==captured[str(dependency)],dependency
  dependencies.append({'path':str(dependency),'sha256':captured[str(dependency)]})
 (out/(label+'-native-runtime.json')).write_text(json.dumps({'binary_sha256':h(binary.read_bytes()),'dependencies':dependencies,'all_runtime_dependencies_in_before_capture':True},indent=2)+'\n')
 profile=json.loads(a.profile.read_text());sizes=profile['measured_sizes']
 def addr(seed):
  words=[0 if seed==0 else (0 if j%3==1 else (seed*257+j*33)&65535) for j in range(8)]
  return str(ipaddress.IPv6Address(b''.join(w.to_bytes(2,'big') for w in words)))
 def expected(seed):
  lines=['','SLAAC configuration:','  Link-local Address = '+addr(seed)]
  lines += ['  Global Address %u = %s'%(i,addr(seed+i)) for i in range(1,sizes['IPV6_ADDR_LIST_SIZE'])]
  lines += ['  Prefix %u = %s/%u'%(i+1,addr(seed+i+3),(seed+i)&255) for i in range(sizes['IPV6_PREFIX_LIST_SIZE'])]
  lines += ['  Default Router %u = %s'%(i+1,addr(seed+i+6)) for i in range(sizes['IPV6_ROUTER_LIST_SIZE'])]
  lines += ['  DNS Server %u = %s'%(i+1,addr(seed+i+9)) for i in range(sizes['IPV6_DNS_SERVER_LIST_SIZE'])]
  lines += ['  MTU = %u'%(1280+seed),'']
  return ('\r\n'.join(lines)+'\r\n').replace('\r\n','\r\n').encode()
 for seed in [0,1,7,127,255]:
  name=label+'-dump-'+str(seed);assert run(name,[str(binary),'dump',str(seed)])==0
  assert (out/name/'stdout.log').read_bytes()==b'DUMP primary=1\n'
  assert (out/name/'stderr.log').read_bytes()==expected(seed),(name,(out/name/'stderr.log').read_bytes(),expected(seed))
 name=label+'-repeat';assert run(name,[str(binary),'repeat','9'])==0
 assert (out/name/'stdout.log').read_bytes()==b'REPEAT primary=2\n' and (out/name/'stderr.log').read_bytes()==expected(9)*2
 name=label+'-error';assert run(name,[str(binary),'error','9'])==0
 assert (out/name/'stdout.log').read_bytes()==b'ERROR primary=1 observed_stdio_error=1\n' and (out/name/'stderr.log').read_bytes()==b''
 formats=[[0]*8,list(range(1,9)),[0,0,1,2,3,4,5,6],[1,2,3,4,5,6,0,0],[1,0,0,2,0,0,3,4],[1,0,2,3,4,5,6,7],[0x1234,0xabcd,0,0,0,0xface,0x102,0x304],[0xffff]*8,[0,0,0,0,0,0xffff,0xc000,0x201],[0,1,0,2,0,3,0,4]]
 expected_format=''.join('FORMAT %u %s\n'%(i,ipaddress.IPv6Address(b''.join(w.to_bytes(2,'big') for w in words))) for i,words in enumerate(formats))+'FORMAT helpers=20\n'
 name=label+'-format';assert run(name,[str(binary),'format','0'])==0
 assert (out/name/'stdout.log').read_text()==expected_format and (out/name/'stderr.log').read_bytes()==b''
 lines=['','SLAAC configuration:','  Link-local Address = ::']
 lines += ['  Global Address %u = ::'%i for i in range(1,sizes['IPV6_ADDR_LIST_SIZE'])]
 lines += ['  Prefix %u = ::/0'%(i+1) for i in range(sizes['IPV6_PREFIX_LIST_SIZE'])]
 lines += ['  Default Router %u = ::'%(i+1) for i in range(sizes['IPV6_ROUTER_LIST_SIZE'])]
 lines += ['  DNS Server %u = ::'%(i+1) for i in range(sizes['IPV6_DNS_SERVER_LIST_SIZE'])]
 lines += ['  MTU = 1280','']
 name=label+'-readonly';assert run(name,[str(binary),'readonly','0'])==0
 assert (out/name/'stdout.log').read_bytes()==b'READONLY primary=1\n' and (out/name/'stderr.log').read_bytes()==('\r\n'.join(lines)+'\r\n').encode()
 name=label+'-format-false';assert run(name,[str(binary),'format-false','0'])==-6
 assert b'FALSE_FORMATTER' in (out/name/'stderr.log').read_bytes()
 name=label+'-false';assert run(name,[str(binary),'false','0'])==-6
 assert b'FALSE_DUMP' in (out/name/'stderr.log').read_bytes()
(out/'combined-stages.json').write_text(json.dumps([dict(x,origin='native1/original-reused') for x in old_stages]+[dict(x,origin='native3/candidate-executed') for x in stages],indent=2)+'\n')
(out/'recovery-lineage.json').write_text(json.dumps({'original_run':str(original_run),'original_stages_sha256':h((original_run/'stages.json').read_bytes()),'original_executions_reused':34,'candidate_executions_new':len(stages),'fixture_unchanged_sha256':h((here/'native.c').read_bytes()),'original_not_reexecuted':True,'links':{str(x):os.readlink(x) for x in out.iterdir() if x.is_symlink()},'source_guard':'Exact original annotation-bearing trace guard versus preserved empty guard; complete actual CPP tokens still compared'},indent=2)+'\n')
(out/'native-identity.json').write_text(json.dumps({'definitions':identity,'selection':selection,'selected_definition_count':5,'prefix_count':4,'full_preprocessing_tokens_equal':True,'native_primary_calls_per_view':9,'direct_formatter_calls_per_view':20,'abort_controls_per_view':2,'prefix_method':'Each original declaration/global prefix retained once in its own extracted source unit; formatter static40 buffer remains inside its actual definition. No mutable global duplication.','source_binding_audit':{'slaac_misc.c':'Original declarations; no mutable file-scope definitions used by dump','ipv6.c':'Original IPv6 constants retained; formatter has its own actual static buffer','os_port_none.c':'Original systemTicks and OS_TASK_DEFAULT_PARAMS retained once','cpu_endian.c':'Actual swapInt16 selected without replacement'},'instrumentation':'UBSan; no ASan or initialization theorem','qualified_scopes':['Finite Linux/GCC ABI; eight mutable primary calls initialize only reached fields, one readonly global call has full static initialization','Real fprintf/sprintf and noRTOS task suspend/resume bodies; no logger provider','Exact output and reached-field preservation observations do not prove universal logger/frame/alias semantics','No executed ordinary ParseRouterAdv caller; broader caller boundary retained','Selected definitions are linkage inventory, not universal execution coverage']},indent=2)+'\n');os.sync();print('Native observations complete')
