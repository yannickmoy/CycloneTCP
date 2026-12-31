"""Finite header-formatting observations with actual At and endian bodies; no buffer provider."""
import argparse,pathlib,json,sys,subprocess,shlex,re,resource,hashlib,difflib,os,ipaddress
p=argparse.ArgumentParser();p.add_argument('--baseline',type=pathlib.Path,required=True);p.add_argument('--prepared',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--capture',type=pathlib.Path,required=True);p.add_argument('--profile',type=pathlib.Path,required=True);a=p.parse_args();root=pathlib.Path.cwd();here=pathlib.Path(__file__).resolve().parent;out=a.out.resolve();out.mkdir();sys.path.insert(0,str(root/'proof/frama-c'));import verify
h=lambda b:hashlib.sha256(b).hexdigest();raw=shlex.split((a.baseline/'ipv6__ipv6.c/native-command.txt').read_text());native=[x for x in raw[:-1] if x!='-fsyntax-only']+['-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=undefined','-fno-sanitize-recover=all'];selection={'CycloneTCP/ipv6/ipv6.c':['ipv6FormatHopByHopOptHeader','ipv6FormatFragmentHeader'],'CycloneTCP/core/net_mem.c':['netBufferAt'],'Common/cpu_endian.c':['swapInt16','swapInt32']};stages=[]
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
 for mode,text in [('early',b'EARLY target=16\n'),('matrix',b'MATRIX target=150\n'),('partial',b'PARTIAL target=2 first_only_count=UINT_MAX unwritten_payload=1\n'),('broader',b'BROADER target=12 later_chunk=6 alias_offset=2 alias_payload=2 logical_short=2\n'),('helpers',b'HELPERS direct=69\n')]:
  name=label+'-'+mode;assert run(name,[str(binary),mode])==0
  assert (out/name/'stdout.log').read_bytes()==text,(name,'stdout')
  assert (out/name/'stderr.log').read_bytes()==b'',(name,'stderr')
 for mode,marker in [('false-hop',b'FALSE_HOP'),('false-fragment',b'FALSE_FRAGMENT'),('false-at',b'FALSE_AT')]:
  name=label+'-'+mode;assert run(name,[str(binary),mode])==-6
  assert marker in (out/name/'stderr.log').read_bytes()
(out/'native-identity.json').write_text(json.dumps({'definitions':identity,'selection':selection,'selected_definition_count':5,'prefix_count':3,'full_preprocessing_tokens_equal':True,'native_primary_calls_per_view':180,'restricted_primary_calls_per_view':168,'broader_primary_calls_per_view':12,'direct_helper_calls_per_view':69,'abort_controls_per_view':3,'prefix_method':'Each original declaration/global prefix retained once in its own extracted source unit; no body edits.','source_binding_audit':{'ipv6.c':'Original IPv6 file-scope constants/bindings retained once; actual two formatting bodies','net_mem.c':'Actual netBufferAt and original prefix; malloc is only fixture construction, not a replaced provider','cpu_endian.c':'Actual swapInt16 and swapInt32 selected'},'instrumentation':'UBSan; no ASan or initialization theorem','qualified_scopes':['Finite captured GCC/Linux/little-endian ABI; no universal pointer provenance/effective-type theorem','Restricted early16/first-chunk150/partial2 target observations per view; declared first-only UINT_MAX count and unwritten payload preserve actual reached reads','Broader12 target observations outside candidate: six later-chunk, four defined aliases, two logical-short/physical-ample cases; not ordinary public/network coverage','69 direct helper observations include legitimate cases outside the restricted first-chunk helper domain','Five selected definitions are linkage inventory, not universal execution coverage; nested At/endian execution counts are not measured','Whole-TU strict exit statuses retained individually; selected-definition strict builds must pass without fabricated library behavior']},indent=2)+'\n');os.sync();print('Native observations complete')
