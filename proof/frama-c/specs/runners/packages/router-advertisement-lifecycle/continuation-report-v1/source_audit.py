"""Read-only final source, effective contracts, native extraction and freeze audit."""
import pathlib,json,re,hashlib,sys,os,argparse
R=pathlib.Path.cwd();W=R.parent/'tmp/repaired-ndp-router-adv-init';A=W/'candidate1';J=lambda p:json.loads(pathlib.Path(p).read_text());H=lambda p:hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest();hb=lambda b:hashlib.sha256(b).hexdigest();sys.path.insert(0,str(R/'proof/frama-c'));import verify
p=argparse.ArgumentParser();p.add_argument('--task',type=pathlib.Path,required=True);p.add_argument('--prefix',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);a=p.parse_args();W=a.task.resolve();A=W/'candidate1';P=a.prefix.resolve();O=a.out.resolve();O.mkdir()
def region(text,fn):
 ms=list(re.finditer(r'(?m)^[A-Za-z_][^\n;{}]*\b'+re.escape(fn)+r'\s*\([^;{}]*\)\s*\{',text));assert len(ms)==1,(fn,len(ms));m=ms[0];b=m.end()-1;depth=0
 for t in re.finditer(r'"(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\'|/\*[\s\S]*?\*/|//[^\n]*|[{}]',text[b:]):
  if t.group()=='{':depth+=1
  elif t.group()=='}':
   depth-=1
   if depth==0:return m.start(),b+t.end(),text[m.start():b+t.end()]
 raise AssertionError(fn)
files=J(A/'files.json');source={}
for f in files:
 original=A/'original'/f;candidate=A/'view'/f;actual=(R.parent if f.startswith('Common/') else R)/f;assert H(original)==H(actual);assert verify.tokens(original.read_text())==verify.tokens(candidate.read_text().replace('#include "predicates.acsl"\n',''));source[f]={'original':H(original),'candidate':H(candidate),'tokens_equal':True}
def span(t,fn):
 ms=list(re.finditer(r'(?m)^[A-Za-z_][A-Za-z_0-9 \t*]*\b'+re.escape(fn)+r'\s*\([^;{}]*\)\s*[;{]',t));assert len(ms)==1,(fn,len(ms));m=ms[0];head=t[:m.start()].rstrip()
 if head.endswith('#endif'):head=head[:-6].rstrip()
 if head.endswith('*/'):
  i=head.rfind('/*')
  if head[i:].startswith('/*@'):return i,len(head),head[i:]
 return m.start(),m.start(),None

# Reconstruct every annotation edit from captured original bytes, including all loops and false views.
contracts=J(A/'contracts.json');stems=J(A/'stems.json');loops=J(A/'loops.json');old=J(A/'original-contracts.json');late=[n for n in contracts if n not in ['osAcquireMutex','osReleaseMutex','netLock','netUnlock']]
for file in files:
 text=(A/'original'/file).read_text()
 for fn,c in contracts.items():
  if file in [stems[fn]+'.c',stems[fn]+'.h']:
   i,j,oc=span(text,fn);assert oc==old[fn+pathlib.Path(file).suffix]
   replacement=c if file.endswith('.c') or fn not in late else '/* Matched private contract materialized after complete types. */'
   text=text[:i]+replacement+('' if oc else '\n')+text[j:]
 for fn,row in loops.items():
  if file==stems[fn]+'.c':
   x,y,b=region(text,fn);assert b.count(row['old'])==row.get('occurrences',1);text=text[:x]+b.replace(row['old'],row['new'])+text[y:]
 if file in ['ipv6/ndp_router_adv.c']:text=text.replace('#include "debug.h"','#include "debug.h"\n#include "predicates.acsl"',1)
 assert text==(A/'view'/file).read_text(),file
for fn,c in contracts.items():
 false=(c[:c.index(' behavior ')]+ ' ensures false_control: \\false;\n'+c[c.index(' behavior '):] if ' behavior ' in c else c.replace('*/',' ensures false_control: \\false;\n*/'))
 original=(A/'view'/(stems[fn]+'.c')).read_text();i,j,attached=span(original,fn);assert attached==c
 assert (A/('false-'+fn+'.c')).read_text()==original[:i]+false+original[j:]
 provider=(A/'provider.c').read_text()
 if fn in late:
  i,j,attached=span(provider,fn);assert attached==c;provider=provider[:i]+false+provider[j:]
 assert (A/('false-'+fn+'-provider.c')).read_text()==provider

ct=J(A/'contracts.json');pub=J(A/'publication-manifest.json');cons=J(W/'effective-consumption.json')
for fn,c in ct.items():
 assert hb(c.encode())==pub['contracts'][fn]['revision']==cons['actual_specs'][fn]['canonical_revision'];assert span((A/'view'/(J(A/'stems.json')[fn]+'.c')).read_text(),fn)[2]==c
 if fn in ['osAcquireMutex','osReleaseMutex','netLock','netUnlock']:assert span((A/'view'/(stems[fn]+'.h')).read_text(),fn)[2]==c
 else:assert (A/'provider.c').read_text().count(c)==1
 assert 'false_control' not in cons['actual_specs'][fn]['effective_spec'];spec=cons['actual_specs'][fn]
 assert spec['effective_spec']==spec['modular_declaration']
# All consumed baseline generated headers and native SDK/share files present before every substantive phase.
freezes={}
for phase in ['baseline1','baseline2','setup1','consumption1','assess1','controls1','final1','native1','tests1','reader1']:
 cap=pathlib.Path(str(P)+'-'+phase+'-full');before=J(cap/'inputs-before.json');assert before==J(cap/'inputs-after.json') and J(cap/'freeze.json')['unchanged'];assert all(H(f)==h for f,h in before.items());scope=J(cap/'capture-scope.json');assert scope['all_share_files'] and scope['native_system_headers_all_files'];shares=[f for f in before if any(f.startswith(x+'/') for x in scope['share_roots'])];assert len(shares)==751
 if phase not in ['baseline1','baseline2']:assert str(pathlib.Path(str(P)+'-baseline2/run/ipv6__ndp_router_adv.c/config/net_config.h')) in before
 freezes[phase]={'count':len(before),'sha256':H(cap/'inputs-before.json'),'status':J(cap/'status.json'),'all751shares':True,'native_roots':scope['native_system_header_roots']}
for phase in ['assess1','controls1','final1']:
 manifest=J(pathlib.Path(str(P)+'-'+phase+'/consumption-manifest.json'))
 assert all(H(f)==h for f,h in manifest['resolution_evidence'].items())
 expected_ct=J(A/'contracts.json');assert manifest['revisions']=={n:hb(c.encode()) for n,c in expected_ct.items()}
# Reconstruct selected native units from full-build-flags preprocessing, retaining actual global prefix once.
N=W/'native1';nr=pathlib.Path(str(P)+'-native1');plan=J(N/'native-plan.json');ident=J(nr/'native-identity.json');native={}
for variant in ['original','candidate']:
 overlay=W/'candidate1'/('original' if variant=='original' else 'view')
 for f,fns in plan['selection'].items():
  actual=(R.parent if f.startswith('Common/') else R)/f;path=overlay/f if (overlay/f).exists() else actual;pp=(nr/(variant+'-pp-'+f.replace('/','_'))/'stdout.log').read_text();first=re.search(r'(?m)^[A-Za-z_][A-Za-z_0-9 *]*\b([A-Za-z_][A-Za-z_0-9]*)\s*\([^;{}]*\)\s*\{',path.read_text());assert first;end=region(pp,first.group(1))[0];pieces=[]
  for fn in fns:
   start,stop,body=region(pp,fn);assert start>=end;pieces.append((start,body));key='preprocessed_definition_sha256' if variant=='original' else 'candidate_preprocessed_definition_sha256';assert hb(body.encode())==ident['extracted_definitions'][fn][key]
  expected=pp[:end]+'\n'+'\n'.join(body for _,body in sorted(pieces))+'\n';generated=nr/(variant+'-'+f.replace('/','_')+'.i');assert generated.read_text()==expected;assert ident['declaration_prefixes'][variant+'/'+f]==hb(pp[:end].encode());native[variant+'/'+f]={'full_pp':hb(pp.encode()),'prefix':hb(pp[:end].encode()),'extracted':H(generated),'functions':fns}
# All attempted commands exact resource limits; no implicit inline helper assumptions.
for phase in ['assess1','controls1','final1']:
 for command in pathlib.Path(str(P)+'-'+phase).glob('*/argv.json'):
  argv=J(command)
  if '-wp' in argv:
   assert argv[argv.index('-wp-par')+1]=='1' and argv[argv.index('-wp-timeout')+1]=='1' and argv[argv.index('-wp-model')+1]=='Typed';assert '-inline-calls' not in argv
  if '-eva' in argv:assert '-eva-use-spec' not in argv
prior=W.parent/'repaired-ndp-router-adv/completion-manifest2.json';pr=J(prior);assert all(H(f)==h for f,h in pr['files'].items())
# Exact direct consumers in the loaded effective AST; not a whole-project reverse graph.
parsed=pathlib.Path(str(P)+'-setup1/parse-positive/parsed.c');pt=parsed.read_text();edges=[];callers=set()
for m in re.finditer(r'(?m)^[A-Za-z_][A-Za-z_0-9 *]*\b([A-Za-z_][A-Za-z_0-9]*)\s*\([^;{}]*\)\s*\{',pt):
 caller=m.group(1)
 if caller in callers:continue
 callers.add(caller);start,end,body=region(pt,caller);tokens=verify.tokens(body[body.index('{'):])
 for callee in ct:
  count=sum(tokens[i]==callee and tokens[i+1]=='(' for i in range(len(tokens)-1))
  if count:edges.append({'caller':caller,'callee':callee,'direct_call_sites':count,'consumed_revision':hb(ct[callee].encode()),'caller_effective_definition_sha256':hb(body.encode()),'AST_sha256':H(parsed),'revalidation_status':'Only separately recorded actual stages checked; root decides canonical invalidation'})
consumer_resolution={'edges':edges,'loaded_definition_count':len(callers),'scope':'Actual enabled parsed loaded-TU direct calls only; indirect/unloaded/global caller closure unresolved','broader_lexical_candidates':J(A/'consumer-impact.json'),'central_reverse_invalidation_pending':True}
# Preserved baseline metadata rejection, no semantic retry or historical byte reconstruction.
assert (W/'target-overrides.json').read_text()=='{}\n' and (W/'baseline2-assets/target-overrides.json').read_text()=='[]\n'
assert 'Target overrides must be a list' in pathlib.Path(str(P)+'-baseline1/run.log').read_text()
assert all(H(W/n)==H(W/'baseline2-assets'/n) for n in ['baseline.py','verify_enabled.py','selection.json'])
body=region((A/'view/ipv6/ndp_router_adv.c').read_text(),'ndpRouterAdvDeinit')[2]
for label in ['cleared_bytes','cleared_context']:assert label in body
report={'parsed_direct_consumers':consumer_resolution,'source':source,'contract_count':len(ct),'effective_consumption_sha256':H(W/'effective-consumption.json'),'native_extraction':native,'freezes':freezes,'prior_seal':H(prior),'prior_files':pr['count'],'central_publication':'pending root integration; local adapter only','preparation_history':['baseline1 rejected empty override object before analysis; baseline2 fresh identical driver with empty list; both retained','inherited schedule model-boundary prose corrected by separate schedule-qualification.json without editing the original manifest'],'substantive_refinements':0,'profile_source':'Original automatic enabled RouterAdv profile; noRTOS, NDP trace0; no feature override','native_current_view':'candidate1','no_source_model_repair':True,'original_deinit_assertions_retained':True}
(O/'audit.json').write_text(json.dumps(report,indent=2)+'\n');os.sync();print('AUDIT_OK',len(source),len(native),len(freezes))
