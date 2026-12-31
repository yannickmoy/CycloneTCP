"""Finite extension parsing observations with actual At/GetLength/endian bodies; ICMP excluded by abort-only boundary."""
import argparse,pathlib,json,sys,subprocess,shlex,re,resource,hashlib,difflib,os,ipaddress
p=argparse.ArgumentParser();p.add_argument('--baseline',type=pathlib.Path,required=True);p.add_argument('--prepared',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--capture',type=pathlib.Path,required=True);p.add_argument('--profile',type=pathlib.Path,required=True);a=p.parse_args();root=pathlib.Path.cwd();here=pathlib.Path(__file__).resolve().parent;out=a.out.resolve();out.mkdir();sys.path.insert(0,str(root/'proof/frama-c'));import verify
h=lambda b:hashlib.sha256(b).hexdigest();raw=shlex.split((a.baseline/'ipv6__ipv6.c/native-command.txt').read_text());native=[x for x in raw[:-1] if x!='-fsyntax-only']+['-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=undefined','-fno-sanitize-recover=all'];selection={'CycloneTCP/ipv6/ipv6.c':['ipv6SkipExtensionHeaders','ipv6ParseOptions'],'CycloneTCP/core/net_mem.c':['netBufferAt','netBufferGetLength'],'Common/cpu_endian.c':['swapInt16']};stages=[]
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
def checked_tokens(original,candidate,source,tokens):
 assert tokens(original)==tokens(candidate),source
 return {'source':source,'original_sha256':h(original.encode()),'candidate_sha256':h(candidate.encode()),'executable_tokens_equal':True,'qualification':'Comments/ACSL differ; executable source tokens exactly equal, no literal/path/guard normalization'}
identity={};pp_original={};objects={};global_audit={}
for label,tree in [('original',root.parent),('candidate',a.prepared.resolve()/'project')]:
 objects[label]=[]
 for source,functions in selection.items():
  original=root.parent/source;path=tree/source;guard=checked_tokens(original.read_text(),path.read_text(),source,verify.tokens);(out/(label+'-'+source.replace('/','_')+'-source-guard.json')).write_text(json.dumps(guard,indent=2)+'\n')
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
 profile=json.loads(a.profile.read_text());assert profile['IPV6_TRACE_LEVEL']==5 and profile['IPV6_SUPPORT']==1
 assert profile['hop_header']+profile['router_alert']+profile['option']==8 and profile['fragment_header']==8 and profile['little_endian'] and not profile['cpu_big_endian_macro']
 for mode,text in [('early',b'EARLY target=16\n'),('skip',b'SKIP target=66\n'),('options',b'OPTIONS target=48\n'),('partial',b'PARTIAL outside_primary=4 initialized_reached_only=2 first_descriptor_early_break=2\n'),('broader',b'BROADER target=4 outside=3 admitted_descriptor_alias=1\n'),('helpers',b'HELPERS direct=23\n')]:
  name=label+'-'+mode;assert run(name,[str(binary),mode])==0
  assert (out/name/'stdout.log').read_bytes()==text,(name,'stdout')
  assert (out/name/'stderr.log').read_bytes()==b'',(name,'stderr')
 for mode,marker in [('false-skip',b'FALSE_SKIP'),('false-options',b'FALSE_OPTIONS'),('false-at',b'FALSE_AT'),('false-length',b'FALSE_LENGTH'),('direct-backend',b'EXCLUDED_ICMP_BACKEND'),('reached-all',b'EXCLUDED_ICMP_BACKEND'),('reached-unicast',b'EXCLUDED_ICMP_BACKEND')]:
  name=label+'-'+mode;assert run(name,[str(binary),mode])==-6
  assert marker in (out/name/'stderr.log').read_bytes()
(out/'native-identity.json').write_text(json.dumps({'definitions':identity,'selection':selection,'selected_definition_count':5,'prefix_count':3,'full_preprocessing_tokens_equal':True,'native_primary_calls_per_view':138,'restricted_primary_calls_per_view':131,'outside_primary_calls_per_view':7,'direct_helper_calls_per_view':23,'abort_controls_per_view':7,'prefix_method':'Each actual declaration/global prefix retained once in own extracted source unit; no body edits.','source_binding_audit':{'ipv6.c':'Original IPv6 file-scope constants/bindings retained once; actual two parsing bodies','net_mem.c':'Actual netBufferAt and netBufferGetLength original prefix','cpu_endian.c':'Actual swapInt16 selected'},'instrumentation':'UBSan only, no initialization/provenance theorem','qualified_scopes':['Finite captured GCC/Linux/little-endian ABI; no universal pointer provenance/effective-type theorem','Restricted130 empty/skip/options plus1 admitted descriptor-alias observation; packet metadata and output write ordering checked','Outside-primary7: initialized-reached-only2, UINT_MAX count early-break2, segmented2, output-overlap1. No protocol-valid/public-caller claim','23 direct helper observations include guarded unused fields and first-chunk errors; no general helper closure','Five selected definitions are linkage inventory, not universal execution coverage; nested calls not dynamically counted','One direct and two reached ICMP backend aborts. No successful backend replacement. Four separate false-post aborts','Whole-TU strict exit statuses retained individually; selected-definition strict builds required']},indent=2)+'\n');os.sync();print('Native observations complete')
