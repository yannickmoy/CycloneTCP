"""Actual RouterAdv lifecycle, multicast helpers, source selection and clock, real libc, explicitly abort-only excluded service boundaries."""
import argparse,pathlib,json,sys,os,subprocess,shlex,re,resource,hashlib,difflib
p=argparse.ArgumentParser();p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--candidate',type=pathlib.Path,required=True);a=p.parse_args();r=pathlib.Path.cwd();fixture_root=pathlib.Path(__file__).resolve().parent;w=a.candidate.resolve();base=a.run.resolve();out=a.out.resolve();out.mkdir();sys.path.insert(0,str(r/'proof/frama-c/codebase'));import verify_response_body as v
sys.path.insert(0,str(r/'proof/frama-c'));import verify
raw=shlex.split((base/'ipv6__ndp_router_adv.c/native-command.txt').read_text());native=[x for x in raw if x!='-fsyntax-only'][:-1]+['-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=undefined','-fno-sanitize-recover=all'];env=dict(os.environ);env['PATH']=str(r.parent/'.proof-tools/bin')+':/home/moy/.opam/default/bin:'+env['PATH'];h=lambda b:hashlib.sha256(b).hexdigest()
plan=json.loads((fixture_root/'native-plan.json').read_text());selection=plan['selection']

env['LC_ALL']='C'
def run(name,args):
 d=out/name;d.mkdir(parents=True);v.write_json(d/'argv.json',args)
 with (d/'stdout.log').open('w') as f, (d/'stderr.log').open('w') as e:
  try:rc=subprocess.run(args,cwd=r,env=env,stdout=f,stderr=e,timeout=100,preexec_fn=lambda:resource.setrlimit(resource.RLIMIT_CORE,(0,0))).returncode
  except subprocess.TimeoutExpired:rc='wall_timeout'
 (d/'command.log').write_text((d/'stdout.log').read_text()+(d/'stderr.log').read_text())
 v.write_json(d/'status.json',{'exit':rc});print(name,rc,flush=True);return rc
pattern=r'(?m)^[A-Za-z_][^\n;{}]*\bNAME\s*\([^;{}]*\)\s*\{'
def region(text,fn):
 ms=list(re.finditer(pattern.replace('NAME',re.escape(fn)),text));assert len(ms)==1,(fn,len(ms));m=ms[0];start=m.start();brace=m.end()-1;depth=0
 for t in re.finditer(r'"(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\'|/\*[\s\S]*?\*/|//[^\n]*|[{}]',text[brace:]):
  if t.group()=='{':depth+=1
  elif t.group()=='}':
   depth-=1
   if depth==0:return start,brace+t.end(),text[start:brace+t.end()]
 raise AssertionError(fn)
ident={};normalized={};candidate_hashes={};bodies={};prefixes={};tokens={};generated={};strict={};norm=lambda s:'\n'.join(line.lstrip() for line in s.splitlines())
for label,overlay in [('original',w/'original'),('candidate',w/'view')]:
 generated[label]=[]
 for source,fns in selection.items():
  actual=r.parent/source if source.startswith('Common/') else r/source
  path=overlay/source if (overlay/source).exists() else actual
  assert verify.tokens(path.read_text().replace('#include "predicates.acsl"\n',''))==verify.tokens(actual.read_text());cmd=list(native);cmd[1:1]=['-I'+str(overlay),'-I'+str(overlay/'Common'),'-I'+str(w)]
  name=label+'-pp-'+source.replace('/','_');assert run(name,cmd+['-E','-P',str(path)])==0;pp=(out/name/'stdout.log').read_text();assert run(label+'-deps-'+source.replace('/','_'),cmd+['-M','-MT','proof_inputs',str(path)])==0
  strict[label+'/'+source]=run(label+'-whole-tu-strict-'+source.replace('/','_'),cmd+['-Wall','-Wextra','-Werror','-Wno-unused-parameter','-fsyntax-only',str(path)])
  if label=='original':ident[source]=h(pp.encode());normalized[source]=h(norm(pp).encode())
  else:
   original_pp=(out/('original-pp-'+source.replace('/','_'))/'stdout.log').read_text();assert verify.tokens(original_pp)==verify.tokens(pp) and normalized[source]==h(norm(pp).encode());candidate_hashes[source]=h(pp.encode());tokens[source]={'count':len(verify.tokens(pp)),'sha256':h(json.dumps(verify.tokens(pp)).encode())};(out/(source.replace('/','_')+'-preprocessing.diff')).write_text(''.join(difflib.unified_diff(original_pp.splitlines(True),pp.splitlines(True),fromfile='original/'+source,tofile='candidate/'+source)))
  first=re.search(r'(?m)^[A-Za-z_][A-Za-z_0-9 *]*\b([A-Za-z_][A-Za-z_0-9]*)\s*\([^;{}]*\)\s*\{',path.read_text());assert first,source;end=region(pp,first.group(1))[0];prefixes[label+'/'+source]=h(pp[:end].encode());pieces=[]
  for fn in fns:
   start,stop,body=region(pp,fn);assert start>=end;pieces.append((start,body));digest=h(body.encode())
   if label=='original':bodies[fn]={'source':source,'preprocessed_definition_sha256':digest,'body_tokens':len(verify.tokens(body)),'normalized_definition_sha256':h(norm(body).encode())}
   else:assert bodies[fn]['normalized_definition_sha256']==h(norm(body).encode());bodies[fn]['candidate_preprocessed_definition_sha256']=digest
  # One extracted unit per original source preserves each exact prefix once.
  dst=out/(label+'-'+source.replace('/','_')+'.i');dst.write_text(pp[:end]+'\n'+'\n'.join(body for _,body in sorted(pieces))+'\n');generated[label].append(str(dst))
 cmd=list(native);cmd[1:1]=['-I'+str(overlay),'-I'+str(overlay/'Common'),'-I'+str(w)]
 for fixture in ['native.c','entry.c','negative.c']:
  assert run(label+'-deps-'+fixture,cmd+(['-DNEG_CASE=0'] if fixture=='negative.c' else [])+['-M','-MT','proof_inputs',str((fixture_root if fixture=='native.c' else w)/fixture)])==0
  assert run(label+'-syntax-'+fixture,cmd+['-Wall','-Wextra','-Werror','-Wno-unused-parameter','-Wno-unused-function','-Wno-unused-variable','-Wno-unused-but-set-variable','-DNEG_CASE=0','-fsyntax-only',str((fixture_root if fixture=='native.c' else w)/fixture)])==0
 objects=[]
 for unit in generated[label]:
  obj=out/(pathlib.Path(unit).stem+'.o');exceptions=['-Wno-unused-variable'] if 'core_net.c' in unit else [];strict_cmd=cmd+exceptions+['-Wall','-Wextra','-Werror','-Wno-unused-parameter','-fsyntax-only',unit]
  assert run(label+'-strict-'+pathlib.Path(unit).stem,strict_cmd)==0
  assert run(label+'-compile-'+pathlib.Path(unit).stem,cmd+exceptions+['-Wall','-Wextra','-Werror','-Wno-unused-parameter','-c',unit,'-o',str(obj)])==0;objects.append(str(obj))
 binary=out/(label+'-native');build=cmd+['-Wall','-Wextra','-Werror','-Wno-unused-parameter']+objects+[str(fixture_root/'native.c'),'-Wl,--gc-sections','-o',str(binary)];assert run(label+'-build',build)==0
 for mode,text in plan['positive_stdout'].items():
  assert run(label+'-'+mode,[str(binary),mode])==0
  assert (out/(label+'-'+mode)/'stdout.log').read_text()==text and (out/(label+'-'+mode)/'stderr.log').read_bytes()==b''
 for mode,marker in plan['abort_markers'].items():
  assert run(label+'-'+mode,[str(binary),mode])==-6 and marker in (out/(label+'-'+mode)/'stderr.log').read_text()

v.write_json(out/'native-identity.json',{'declaration_prefixes':prefixes,'tokens_identical':True,'full_preprocessing_tokens_identical':True,'preprocessing_tokens':tokens,'full_preprocessed_hashes':ident,'candidate_full_preprocessed_hashes':candidate_hashes,'full_preprocessing_byte_identical':ident==candidate_hashes,'normalization':'Leading line indentation only; token identity independently checked','extracted_definitions':bodies,'method':'Exact full-flag preprocessed selected definitions, one original declaration/global prefix per source; 3 prefixes and 7 definitions are linkage counts only. Actual Init/Deinit, default settings and noRTOS lock bodies with real libc/compiler memset. No successful provider or clock abstraction.','compiler_instrumentation':'UBSan only','strict_whole_TU_status':strict,'selected_warning_exceptions':['unused-parameter all units','unused-variable core/net.c selected unit retains original globals'],'definition_count_is_selection_not_execution':True,'native_fixture_qualification':plan['scope'],'native_scope':plan})
os.sync();print('Native exact definitions and controls complete')
