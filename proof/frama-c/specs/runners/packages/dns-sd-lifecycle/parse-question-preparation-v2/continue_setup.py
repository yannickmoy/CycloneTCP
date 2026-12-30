"""Reuse successful original readiness; run only missing bare/imported parses."""
from pathlib import Path
import argparse,hashlib,importlib.util,json,os,re,subprocess,sys
from loop_scope import check
HERE=Path(__file__).resolve().parent
NAME='dnsSdResponderParseQuestion'
def h(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def save(p,x):
 with p.open('x')as f:json.dump(x,f,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
def load(p,name):
 spec=importlib.util.spec_from_file_location(name,p);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
def plans(old,out):
 ref=json.loads((old/'reference-argv.json').read_text());base=[x.replace(str(old/'reference'),str(old/'candidate'))for x in ref['argv']];first=base.index(str(old/'candidate/CycloneTCP/dns_sd/dns_sd_responder_misc.c'));rows=[]
 for label in ['bare','imported']:
  argv=base[:]
  for flag,value in [('-audit-prepare',out/(label+'-audit.json')),('-ocode',out/(label+'.c'))]:argv[argv.index(flag)+1]=str(value)
  if label=='imported':argv[first:first]=['-acsl-import-keep-unused-symbols','-acsl-import',str(old/'contracts.acsl')]
  rows.append({'label':label,'argv':argv,'cwd':str(old/'candidate/CycloneTCP'),'timeout':90})
 return rows,base[1:first],base[first:base.index('-then')]
def main():
 p=argparse.ArgumentParser();p.add_argument('--root',type=Path,required=True);p.add_argument('--prepared',type=Path,required=True);p.add_argument('--closed',type=Path,required=True);p.add_argument('--plan',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();assert not a.out.exists();old=a.prepared.resolve();root=a.root.resolve();rows,frontend,sources=plans(old,a.out);assert rows==json.loads(a.plan.read_text())and len(sources)==23
 before=json.loads((a.closed/'inputs-before.json').read_text());assert before==json.loads((a.closed/'inputs-after.json').read_text());assert json.loads((a.closed/'freeze.json').read_text())['unchanged'];assert json.loads((a.closed/'status.json').read_text())=={'exit':1}
 for n,v in before.items():assert h(n)==v,('Prior input changed',n)
 for label in ['profile-headers','profile-strict','reference']:
  status=json.loads((old/(label+'-status.json')).read_text());assert status['returncode']==0 and not status.get('timeout',False)
 assert not any((old/(label+'-status.json')).exists()for label in ['bare','imported'])
 a.out.mkdir(parents=True);save(a.out/'schedule.json',rows);m=load(root/'proof/frama-c/specs/tools/import_contracts.py','checked_importer');old_prepare=load(HERE.parent/'parse-question-preparation-v1/prepare.py','original_preparation')
 # Scope recognizer controls, including nested compiler temporaries and direct shadowing.
 controls=[]
 fixtures=[('nested','if (1) { int_t tmp; tmp=0; }',True),('nested_shadow','{ uint_t i; i=0; }',True),('goto','goto label; label: ;',True),('string','sink("{ int_t x; }");',True),('direct','int_t tmp;',False),('shadow','uint_t i;',False),('pointer','foo_t *p;',False),('vla','int x[n];',False),('typeof','typeof(x) y;',False),('unclosed','{ x=0;',False)]
 for name,fragment,valid in fixtures:
  raw='while (i < context->numServices) {\nservice=context->services+i;\n'+fragment+'\ni ++;\n}'
  try:check(raw,m.TOKENS);accepted=True
  except AssertionError:accepted=False
  assert accepted is valid,(name,accepted);controls.append({'name':name,'body':raw,'accepted':accepted,'expected':valid})
 save(a.out/'scope-check-controls.json',controls)
 reused={}
 for label in ['reference']:
  for tail in ['.c','.log','-argv.json','-status.json','-audit.json']:
   src=old/(label+tail);dst=a.out/(label+tail);dst.write_bytes(src.read_bytes());assert h(dst)==h(src);reused[str(src)]={'copy':str(dst),'sha256':h(src),'executed_in_this_phase':False}
 for label in ['reference','candidate']:(a.out/label).symlink_to(old/label,target_is_directory=True)
 (a.out/'contracts.acsl').write_bytes((old/'contracts.acsl').read_bytes());(a.out/'share-path.json').write_bytes((old/'share-path.json').read_bytes())
 save(a.out/'reused-successes.json',{'copies':reused,'original_capture':str(a.closed),'before_sha256':h(a.closed/'inputs-before.json'),'after_sha256':h(a.closed/'inputs-after.json'),'native_profile_checks':[{'label':x,'status_sha256':h(old/(x+'-status.json')),'argv_sha256':h(old/(x+'-argv.json')),'log_sha256':h(old/(x+'.log'))}for x in ['profile-headers','profile-strict']],'scope':'Historical successful commands reused on exact unchanged source/interface/profile inputs; not new executions. Original checker failure remains preserved.'})
 for row in rows:
  label=row['label'];save(a.out/(label+'-argv.json'),{'argv':row['argv'],'cwd':row['cwd']})
  with (a.out/(label+'.log')).open('xb')as f:
   try:r=subprocess.run(row['argv'],cwd=row['cwd'],stdout=f,stderr=subprocess.STDOUT,timeout=row['timeout']);status={'returncode':r.returncode,'timeout':False}
   except subprocess.TimeoutExpired:status={'returncode':None,'timeout':True}
  save(a.out/(label+'-status.json'),status);assert status=={'returncode':0,'timeout':False},label
 allrows={};bodies={};deps={};scope={};share=Path(json.loads((old/'share-path.json').read_text())['path'])
 for label in ['reference','bare','imported']:
  printed=(a.out/(label+'.c')).read_text();matches=list(re.finditer(r'^(?:error_t|int)\s+'+NAME+r'\s*\([^;{}]*\)\s*\{',printed,re.M));assert len(matches)==1;start=matches[0].end()-1;depth=0;end=None
  for token in m.TOKENS.finditer(printed,start):
   if token[0]=='{':depth+=1
   elif token[0]=='}':
    depth-=1
    if depth==0:end=token.end();break
  assert end is not None;raw_body=printed[start:end];body=m.c_tokens(raw_body);bodies[label]={NAME:body};scope[label]=check(raw_body,m.TOKENS)
  for text in ['qclass=swapInt16(question->qclass);','qtype=swapInt16(question->qtype);','swapInt16((query->udpHeader)->srcPort)']:assert text in body,(label,text)
  assert re.search(r'qclass=.*?~0x8000',body)
  allrows[label]={x['function']:re.sub(r'\s+',' ',x['body']).strip()for x in m.extract(printed)}
  cwd=Path(json.loads((a.out/(label+'-argv.json')).read_text())['cwd']);paths=m.stable_dependencies(m.audit_sources(a.out/(label+'-audit.json'),cwd));paths=[share/str(x)[len('/FRAMAC_SHARE/'):]if str(x).startswith('/FRAMAC_SHARE/')else x for x in paths];deps[label]={str(x):h(x)for x in paths}
 rule,normalized=old_prepare.check_bodies(bodies);assert allrows['reference']==allrows['imported'];assert NAME in allrows['reference']and NAME not in allrows['bare'];assert {k:v for k,v in allrows['reference'].items()if k!=NAME}==allrows['bare']
 def norm(group,variant):return sorted(str(Path(x)).replace(str(old/variant),'PRIVATE')for x in deps[group])
 assert norm('reference','reference')==norm('bare','candidate')==norm('imported','candidate')
 raw=(old/'contracts.acsl').read_text();match=re.fullmatch(r'function '+NAME+r':\n  contract:\n(.*)',raw,re.S);assert match;block='/*@\n'+match[1].rstrip()+'\n*/';changes=[]
 for rel in ['CycloneTCP/dns_sd/dns_sd_responder_misc.c','CycloneTCP/dns_sd/dns_sd_responder_misc.h']:
  original=(root.parent/rel).read_text();selected=[x for x in m.extract(original)if x['function']==NAME];assert len(selected)==1;site=selected[0];prior=original[site['start']:site['end']]
  for variant in ['reference','candidate']:
   replacement=block+'\n'if variant=='reference'and rel.endswith('.c')else'\n'*prior.count('\n');expected=original[:site['start']]+replacement+original[site['end']:];actual=(old/variant/rel).read_text();assert actual==expected and m.c_tokens(actual)==m.c_tokens(original),(variant,rel)
  changes.append({'path':rel,'original_sha256':h(root.parent/rel),'reference_sha256':h(old/'reference'/rel),'candidate_sha256':h(old/'candidate'/rel),'edits':[{'start':site['start'],'end':site['end'],'function':NAME,'original_contract':prior}],'scope':'Only target interface replaced/stripped; unchanged C tokens and all other helper/body annotation bytes.'})
 files={}
 for repo in ['CycloneTCP','Common','CycloneCRYPTO','CycloneSSL']:
  origin=root.parent/repo
  for directory,ds,names in os.walk(origin):
   ds[:]=[x for x in ds if not x.startswith('out-')and x not in('.git','.frama-c','__pycache__','fixes','specs')]
   for name in names:
    src=Path(directory)/name
    if src.suffix in('.c','.h'):files[str(Path(repo)/src.relative_to(origin))]=h(src)
 save(a.out/'profile-body-audit.json',{'body_tokens':bodies['imported'],'normalization':rule,'normalized_body_tokens':normalized,'scope_checks':scope,'scope':'Same C tokens and measured endian prefix; only an exact added loop compound accepted. Existing nested compiler temporary scopes unchanged. No general C/parser equivalence claim.'})
 save(a.out/'consumption.json',{'source_inputs':files,'changes':changes,'matched_effective_contracts':{NAME:allrows['imported'][NAME]},'all_effective_interfaces':len(allrows['imported']),'unchanged_interfaces_equal':True,'candidate_functions':[NAME],'frontend':frontend,'sources':sources,'cwd':str(old/'candidate/CycloneTCP'),'sidecar':str(old/'contracts.acsl'),'sidecar_sha256':h(old/'contracts.acsl'),'dependencies':deps,'root':str(root),'view':str(a.out),'original':str(old/'reference/CycloneTCP'),'reused_reference':str(a.out/'reused-successes.json'),'reviewed':False,'accepted':False,'certified':False})
 print(json.dumps({'new_zero_goal_parses':2,'reused_native_commands':2,'reused_reference_parse':1,'effective_interfaces':len(allrows['imported']),'scope_controls':len(controls)}))
if __name__=='__main__':main()
