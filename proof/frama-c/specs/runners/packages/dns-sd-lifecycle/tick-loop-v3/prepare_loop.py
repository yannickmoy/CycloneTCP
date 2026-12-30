"""One checked behavior-scoped loop proposal; fresh zero-goal readiness first."""
from pathlib import Path
import argparse,hashlib,importlib.util,json,os,re,subprocess,sys,difflib
ANNOTATION=r'''   /*@
      for empty, quiet: loop invariant tick_index_bound:
         0 <= i <= \at(context->numServices, Pre);
      for empty, quiet: loop invariant tick_count_preserved:
         context->numServices == \at(context->numServices, Pre);
      for empty, quiet: loop assigns i, service;
      loop variant \at(context->numServices, Pre) - i;
   */
'''
def h(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def save(p,x):
 with p.open('x') as f:json.dump(x,f,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
def main():
 p=argparse.ArgumentParser();p.add_argument('--consumption',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();assert not a.out.exists();a.out.mkdir(parents=True);c=json.loads(a.consumption.read_text());old=Path(c['view']);root=Path(c['root']);tools=root/'proof/frama-c/specs/tools';sys.path.insert(0,str(tools));import import_contracts as m
 for group,ds in c['dependencies'].items():
  for n,d in ds.items():assert h(n)==d,(group,n)
 diffs=[]
 for version in ['reference','candidate']:
  for p in (old/version).rglob('*'):
   if p.is_file():dst=a.out/version/p.relative_to(old/version);dst.parent.mkdir(parents=True,exist_ok=True);dst.symlink_to(p)
  path=a.out/version/'CycloneTCP/dns_sd/dns_sd_responder.c';before=path.read_text();start=re.search(r'^void dnsSdResponderTick\s*\([^;{}]*\)\s*\{',before,re.M).end()-1;depth=0
  for token in m.TOKENS.finditer(before,start):
   if token[0]=='{':depth+=1
   elif token[0]=='}':
    depth-=1
    if not depth:end=token.end();break
  needle='   for(i = 0; i < context->numServices; i++)';span=before[start:end];assert span.count(needle)==1;offset=start+span.index(needle);after=before[:offset]+ANNOTATION+before[offset:];assert m.c_tokens(before)==m.c_tokens(after)
  assert [(r['function'],r['body']) for r in m.extract(before)]==[(r['function'],r['body']) for r in m.extract(after)]
  path.unlink();path.write_text(after);diffs.append({'version':version,'before':str(old/version/'CycloneTCP/dns_sd/dns_sd_responder.c'),'before_sha256':hashlib.sha256(before.encode()).hexdigest(),'after':str(path),'after_sha256':h(path),'diff':''.join(difflib.unified_diff(before.splitlines(True),after.splitlines(True))),'function_clauses_unchanged':True,'executable_tokens_equal':True})
 save(a.out/'loop-delta.json',{'annotation':ANNOTATION,'diffs':diffs,'scope':'Only two checked behavior-scoped invariants/frame and one variant. No function/helper/input-domain changes. Unscoped variant is checked with -wp-variant-with-terminates against the existing conditional termination claim; no general active-path termination guarantee. No existing results transferred.'})
 (a.out/'contracts.acsl').write_bytes(Path(c['sidecar']).read_bytes());printed={};deps={}
 for label,version in [('reference','reference'),('imported','candidate')]:
  oldcmd=json.loads((old/(label+'-argv.json')).read_text());argv=[x.replace(str(old),str(a.out)) for x in oldcmd['argv']];cwd=Path(oldcmd['cwd'].replace(str(old),str(a.out)));save(a.out/(label+'-argv.json'),{'argv':argv,'cwd':str(cwd)})
  with (a.out/(label+'.log')).open('xb') as f:
   try:r=subprocess.run(argv,cwd=cwd,stdout=f,stderr=subprocess.STDOUT,timeout=90);status={'returncode':r.returncode,'timeout':False}
   except subprocess.TimeoutExpired:status={'returncode':None,'timeout':True}
  save(a.out/(label+'-status.json'),status);assert status=={'returncode':0,'timeout':False},label
  text=(a.out/(label+'.c')).read_text();printed[label]={r['function']:re.sub(r'\s+',' ',r['body']).strip() for r in m.extract(text)};assert len(printed[label])==c['all_effective_interfaces'];assert all(x in text for x in ['tick_index_bound','tick_count_preserved']);share=Path(json.loads((old/'share-path.json').read_text())['path']);paths=m.stable_dependencies(m.audit_sources(a.out/(label+'-audit.json'),cwd));paths=[share/str(x)[len('/FRAMAC_SHARE/'):]if str(x).startswith('/FRAMAC_SHARE/')else x for x in paths];deps[label]={str(x):h(x)for x in paths}
 assert printed['reference']==printed['imported']
 previous={r['function']:re.sub(r'\s+',' ',r['body']).strip() for r in m.extract((old/'imported.c').read_text())};assert previous==printed['imported']
 fresh=dict(c);fresh.update(frontend=[x.replace(str(old),str(a.out)) for x in c['frontend']],sources=[x.replace(str(old),str(a.out)) for x in c['sources']],cwd=c['cwd'].replace(str(old),str(a.out)),view=str(a.out),original=c['original'].replace(str(old),str(a.out)),sidecar=str(a.out/'contracts.acsl'),dependencies=deps,loop_revision=str(a.out/'loop-delta.json'),bare_reference=str(old/'bare.c'),bare_scope='Original bare parse predates new loop annotations; no post-loop bare parse claimed. Reference/imported effective function interfaces compared exactly.')
 fresh['prior_interface_changes']=c['changes']
 fresh['changes']=[{**entry,'reference_sha256':h(a.out/'reference'/entry['path']),'candidate_sha256':h(a.out/'candidate'/entry['path']),'scope':entry['scope']+' New loop block recorded separately in loop-delta.json; current view hashes replace prior view hashes.'} for entry in c['changes']]
 save(a.out/'consumption.json',fresh);save(a.out/'interface-identity.json',{'prior_consumption':str(a.consumption),'sha256':h(a.consumption),'all_interfaces_equal':len(previous),'sidecar_unchanged':h(a.out/'contracts.acsl')==c['sidecar_sha256'],'no_substantive_execution':True});print(json.dumps({'interfaces':len(previous),'zero_goal_parses':2}))
if __name__=='__main__':main()
