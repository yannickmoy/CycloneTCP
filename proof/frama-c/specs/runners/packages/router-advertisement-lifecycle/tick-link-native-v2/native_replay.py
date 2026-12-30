"""Finite UBSan observations of exact original/candidate definitions; no send provider."""
import argparse,pathlib,json,sys,subprocess,shlex,re,resource,hashlib,difflib,os
p=argparse.ArgumentParser();p.add_argument('--baseline',type=pathlib.Path,required=True);p.add_argument('--prepared',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);a=p.parse_args();root=pathlib.Path.cwd();here=pathlib.Path(__file__).resolve().parent;out=a.out.resolve();out.mkdir();sys.path.insert(0,str(root/'proof/frama-c'));import verify
h=lambda b:hashlib.sha256(b).hexdigest();raw=shlex.split((a.baseline/'ipv6__ndp_router_adv_misc.c/native-command.txt').read_text());native=[x for x in raw[:-1] if x!='-fsyntax-only']+['-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=undefined','-fno-sanitize-recover=all'];selection={'CycloneTCP/ipv6/ndp_router_adv_misc.c':['ndpRouterAdvTick','ndpRouterAdvLinkChangeEvent'],'CycloneTCP/ipv6/ipv6.c':['ipv6GetLinkLocalAddrState'],'Common/os_port_none.c':['osGetSystemTime']};stages=[]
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
for label,tree in [('original',root.parent),('candidate',a.prepared.resolve()/'project')]:
 objects[label]=[]
 for source,functions in selection.items():
  original=root.parent/source;path=tree/source;assert verify.tokens(path.read_text())==verify.tokens(original.read_text())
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
  assert run(label+'-selected-strict-'+stem,cmd+['-Wall','-Wextra','-Werror','-Wno-unused-parameter','-fsyntax-only',str(unit)])==0
  assert run(label+'-compile-'+stem,cmd+['-Wall','-Wextra','-Werror','-Wno-unused-parameter','-c',str(unit),'-o',str(obj)])==0;objects[label].append(str(obj))
 fixturecmd=native[:1]+['-I'+str(tree/'CycloneTCP'),'-I'+str(tree/'Common')]+native[1:]
 assert run(label+'-fixture-deps',fixturecmd+['-M','-MT','proof_inputs',str(here/'native.c')])==0
 binary=out/(label+'-native');assert run(label+'-build',fixturecmd+['-Wall','-Wextra','-Werror','-Wno-unused-parameter']+objects[label]+[str(here/'native.c'),'-Wl,--gc-sections','-o',str(binary)])==0
 positives={'tick':'TICK restricted=14\n','link':'LINK restricted=33\n','ordinary':'TICK outside_candidate_not_expired=1\n','helpers':'HELPERS getter=5 clock=4\n'}
 for mode,text in positives.items():
  name=label+'-'+mode;assert run(name,[str(binary),mode])==0;assert (out/name/'stdout.log').read_text()==text;assert (out/name/'stderr.log').read_bytes()==b''
 for mode,marker in {'direct-send':'EXCLUDED_SEND','direct-range':'EXCLUDED_RANGE','expired-send':'EXCLUDED_SEND','false-tick':'FALSE_TICK','false-link':'FALSE_LINK','false-getter':'FALSE_GETTER','false-clock':'FALSE_CLOCK'}.items():
  name=label+'-'+mode;assert run(name,[str(binary),mode])==-6;assert marker in (out/name/'stderr.log').read_text()
(out/'native-identity.json').write_text(json.dumps({'definitions':identity,'selection':selection,'selected_definition_count':4,'prefix_count':3,'prefix_method':'Each original declaration/global prefix retained once in its own extracted source unit; no body edit or per-function duplicated mutable static','source_binding_audit':{'ndp_router_adv_misc.c':'No file-scope static/global definition before first function','ipv6.c':'Six original constant IPv6 address objects retained once; getter references none','os_port_none.c':'Original volatile systemTicks and const OS_TASK_DEFAULT_PARAMS retained once; actual clock reads systemTicks'},'instrumentation':'UBSan; no ASan or memory initialization claim','full_preprocessing_tokens_equal':True,'native_restricted_primary_calls_per_view':47,'outside_candidate_not_expired_primary_calls_per_view':1,'direct_helper_calls_per_view':9,'abort_controls_per_view':7,'qualified_scopes':['Finite captured GCC/ABI only','Actual expired path reaches abort-only send exclusion, no successful send or range provider','Whole-TU strict results separate from selected-definition strict results','Clock sample equality native observation under no asynchronous writer, not a prestate formal clock guarantee']},indent=2)+'\n');os.sync();print('Native observations complete')
