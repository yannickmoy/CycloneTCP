"""Read-only completion of original-body consumption with explicit logical source/path audit."""
from pathlib import Path
import argparse,hashlib,importlib.util,json,sys,re,difflib,os
PRIMARY=['icmpDumpEchoMessage','icmpDumpErrorMessage'];HELPERS=['osSuspendAllTasks','osResumeAllTasks'];CANDIDATES=PRIMARY+HELPERS
p=argparse.ArgumentParser();p.add_argument('--root',type=Path,required=True);p.add_argument('--view',type=Path,required=True);p.add_argument('--candidate',type=Path,required=True);p.add_argument('--out',type=Path,required=True);p.add_argument('--runtime-before',type=Path,required=True);a=p.parse_args();assert not a.out.exists();a.out.mkdir();root=a.root.resolve();view=a.view.resolve();h=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
def save(p,x):
 with p.open('x')as f:json.dump(x,f,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
def load(p):return json.loads(Path(p).read_text())
assert load(view.parent/'preparation-full01/freeze.json')['unchanged']and load(view.parent/'preparation-full01/status.json')['exit']==1
assert load(view/'generated-freeze.json')['unchanged']and load(view/'generated-inputs-before.json')==load(view/'generated-inputs-after.json')
for label in ['reference','bare','imported']:assert load(view/(label+'-status.json'))=={'returncode':0,'timeout':False}
for label in ['profile-headers','profile-strict']:assert load(view/(label+'-status.json'))['returncode']==0
sys.path.insert(0,str(root/'proof/frama-c/specs/tools'));spec=importlib.util.spec_from_file_location('checked_importer',root/'proof/frama-c/specs/tools/import_contracts.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);spec=importlib.util.spec_from_file_location('inventory',root/'proof/frama-c/codebase/inventory.py');inv=importlib.util.module_from_spec(spec);spec.loader.exec_module(inv)
generated=load(view/'generated-inputs-before.json');captured=load(a.runtime_before);resolved={str(Path(p).resolve()):d for p,d in captured.items()};source_inputs={};changes=[]
for path,binding in generated.items():
 assert h(path)==binding['sha256']and str(Path(path).resolve())==binding['resolved']
 try:rel=Path(path).relative_to(view/'candidate')
 except ValueError:continue
 assert h(root.parent/rel)==binding['sha256'];source_inputs[str(rel)]=binding['sha256'];ref=view/'reference'/rel
 if h(ref)!=binding['sha256']:
  assert str(rel)in ['CycloneTCP/ipv4/icmp.c','Common/os_port_none.c'];assert m.c_tokens(ref.read_text())==m.c_tokens(Path(path).read_text());changes.append({'path':str(rel),'original_sha256':binding['sha256'],'reference_sha256':h(ref),'candidate_sha256':h(path),'diff':''.join(difflib.unified_diff(Path(path).read_text().splitlines(True),ref.read_text().splitlines(True))),'scope':'Reference-only candidate comments; actual original/candidate C/H executable tokens identical.'})
assert {x['path']for x in changes}=={'CycloneTCP/ipv4/icmp.c','Common/os_port_none.c'}
assert h(view/'contracts.acsl')==h(a.candidate)
share=Path(load(view/'share-path.json')['path']);deps={};logical={};bodies={};allrows={};texts={}
def logical_path(path):
 for forest in [view/'reference',view/'candidate',root.parent]:
  try:return 'PROJECT/'+str(path.relative_to(forest))
  except ValueError:pass
 if path.is_relative_to(view/'profile'):return 'PROFILE/'+str(path.relative_to(view/'profile'))
 return 'EXTERNAL/'+str(path)
for label,variant in [('reference','reference'),('bare','candidate'),('imported','candidate')]:
 text=(view/(label+'.c')).read_text();texts[label]=text;defs=inv.definitions(text);assert len(defs)==len({x['name']for x in defs});bodies[label]={x['name']:m.c_tokens(text[x['body_start']:x['end']])for x in defs};allrows[label]={x['function']:re.sub(r'\s+',' ',x['body']).strip()for x in m.extract(text)}
 ps=m.stable_dependencies(m.audit_sources(view/(label+'-audit.json'),view/variant/'CycloneTCP'));ps=[share/str(p)[len('/FRAMAC_SHARE/'):]if str(p).startswith('/FRAMAC_SHARE/')else p for p in ps];deps[label]={str(p):h(p)for p in ps};logical[label]={}
 for path,digest in deps[label].items():
  p=Path(path);assert captured.get(path)==digest or resolved.get(str(p.resolve()))==digest,('Dependency outside prospective capture',label,path)
  logical[label].setdefault(logical_path(p),[]).append({'path':path,'resolved':str(p.resolve()),'sha256':digest})
assert set(logical['reference'])==set(logical['bare'])==set(logical['imported'])
for name in logical['reference']:
 digests={x['sha256']for group in logical.values()for x in group[name]}
 if len(digests)>1:assert name in ['PROJECT/CycloneTCP/ipv4/icmp.c','PROJECT/Common/os_port_none.c'],(name,digests)
assert allrows['reference']==allrows['imported'];assert {k:v for k,v in allrows['reference'].items()if k not in CANDIDATES}==allrows['bare'];assert set(CANDIDATES)<=set(allrows['reference'])
assert bodies['reference']==bodies['bare'];assert set(bodies['reference'])==set(bodies['imported']);different=[name for name in bodies['reference']if bodies['reference'][name]!=bodies['imported'][name]];assert different==['icmpProcessMessage']
# A source-bound unselected outer caller pretty-print difference: an added block
# contains exactly three existing logging calls, no declarations/labels/control jumps.
ordinary='icmpProcessMessage';original_body=bodies['reference'][ordinary];imported_body=bodies['imported'][ordinary]
plain=m.c_tokens('default: osSuspendAllTasks(); fprintf(__fc_stderr,"Unknown ICMP message type!\\r\\n"); osResumeAllTasks(); break;')
scoped=m.c_tokens('default: { osSuspendAllTasks(); fprintf(__fc_stderr,"Unknown ICMP message type!\\r\\n"); osResumeAllTasks(); } break;')
assert original_body.count(plain)==1 and imported_body.count(scoped)==1
assert imported_body.replace(scoped,plain)==original_body
selected=PRIMARY+HELPERS+['swapInt16','icmpProcessEchoRequest','icmpSendErrorMessage']
assert all(bodies['reference'][x]==bodies['imported'][x]for x in selected)
body_audit={'definitions':len(bodies['reference']),'exact_definitions':len(bodies['reference'])-1,'selected_exact':selected,'unselected_difference':ordinary,'reference_tokens':original_body,'imported_tokens':imported_body,'exact_allowed_print_fragments':{'plain':plain,'scoped':scoped},'scope':'Actual source C/H stays original and40normalized bodies including every selected primary/direct-caller/helper match exactly. Only unselected outer icmpProcessMessage printed default-case logging gains a declaration-free block. Retained as scoped formatting difference, no whole-unit blanket identity or ordinary outer-caller proof.'};save(a.out/'body-audit.json',body_audit)
cmd=load(view/'imported-argv.json');argv=cmd['argv'];frontend=argv[1:argv.index('-acsl-import-keep-unused-symbols')];sources=argv[argv.index('-acsl-import')+2:argv.index('-then')];assert len(sources)==3
result={'source_inputs':source_inputs,'changes':changes,'matched_effective_contracts':{k:allrows['imported'][k]for k in CANDIDATES},'comparison_effective_contracts':allrows['reference'],'all_effective_interfaces':len(allrows['imported']),'unchanged_interfaces_equal':True,'candidate_functions':CANDIDATES,'primary_functions':PRIMARY,'helper_candidate_functions':HELPERS,'frontend':frontend,'sources':sources,'cwd':cmd['cwd'],'sidecar':str(view/'contracts.acsl'),'sidecar_sha256':h(view/'contracts.acsl'),'dependencies':deps,'root':str(root),'view':str(view),'original':str(view/'reference/CycloneTCP'),'logical_dependency_groups':logical,'normalization_scope':'Logical project identities compared with every actual lexical/resolved path retained; multiple debug.h aliases must have identical bytes. Reference-only two C annotations account for only allowed source digest differences.','body_audit':{'path':str(a.out/'body-audit.json'),'sha256':h(a.out/'body-audit.json')},'reviewed':False,'accepted':False,'certified':False};save(a.out/'consumption.json',result)
save(a.out/'result.json',{'interfaces':len(allrows['imported']),'source_inputs':len(source_inputs),'actual_dependency_sets':{k:len(v)for k,v in deps.items()},'logical_identities':len(logical['reference']),'exact_body_count':len(bodies['reference'])-1,'helper_candidates':HELPERS,'commands_rerun':0,'consumption_sha256':h(a.out/'consumption.json'),'scope':'Read-only completion after preserved post-parse path comparison failure; no parse/compiler/proof rerun, no modified generated inputs. All prior exact statuses/paths retained.'});print(json.dumps(load(a.out/'result.json')))
