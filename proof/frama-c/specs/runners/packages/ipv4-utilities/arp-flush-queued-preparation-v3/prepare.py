"""Original-body additive candidate, preserving every original helper and loop clause."""
from pathlib import Path
import argparse,difflib,hashlib,importlib.util,json,os,re,shlex,subprocess,sys
HERE=Path(__file__).resolve().parent
TARGET='arpFlushQueuedPackets'
UNITS=['ipv4/arp_cache.c','core/net_mem.c','../Common/os_port_none.c']
SELECTED=[TARGET,'netBufferFree','netBufferSetLength','memPoolFree','osFreeMem','memPoolAlloc','osAllocMem','netBufferAlloc','arpFlushCache','arpCreateEntry','arpChangeState','osGetSystemTime']
def h(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def save(p,x):
 p.parent.mkdir(parents=True,exist_ok=True)
 with p.open('x')as f:json.dump(x,f,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
def load(p):return json.loads(Path(p).read_text())
def run(out,name,argv,cwd):
 save(out/(name+'-argv.json'),{'argv':argv,'cwd':str(cwd)})
 with (out/(name+'.log')).open('xb')as f:
  try:r=subprocess.run(argv,cwd=cwd,stdout=f,stderr=subprocess.STDOUT,timeout=90);s={'returncode':r.returncode,'timeout':False}
  except subprocess.TimeoutExpired:s={'returncode':None,'timeout':True}
 save(out/(name+'-status.json'),s);assert s=={'returncode':0,'timeout':False},name

def main():
 p=argparse.ArgumentParser()
 for n in ['root','baseline','template','runtime_before','prior','out']:p.add_argument('--'+n.replace('_','-'),type=Path,required=True)
 a=p.parse_args();root=a.root.resolve();out=a.out.resolve();assert not out.exists()and'specs'not in out.parts;out.mkdir(parents=True)
 tools=root/'proof/frama-c/specs/tools';sys.path.insert(0,str(tools));spec=importlib.util.spec_from_file_location('checked_importer',tools/'import_contracts.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);spec=importlib.util.spec_from_file_location('inventory',root/'proof/frama-c/codebase/inventory.py');inv=importlib.util.module_from_spec(spec);spec.loader.exec_module(inv)
 old=a.baseline/'ipv4__arp_cache.c';native=shlex.split((old/'native-command.txt').read_text());nativeflags=native[1:native.index('-fsyntax-only')];captured=load(a.runtime_before);resolved={str(Path(p).resolve()):d for p,d in captured.items()};native_deps={}
 try:
  # Reuse the three successful original profile checks; do not execute them again.
  prior=a.prior.resolve(); prior_capture=prior.parent/'preparation-full01'
  assert load(prior_capture/'freeze.json')['unchanged'] and load(prior_capture/'status.json')['exit']==1
  assert load(prior/'generated-freeze.json')['unchanged']
  for name in ['profile-headers','profile-macros','profile-strict']:
   assert load(prior/(name+'-status.json'))=={'returncode':0,'timeout':False}
   for suffix in ['-argv.json','-status.json','.log']:
    src=prior/(name+suffix); (out/(name+suffix)).write_bytes(src.read_bytes())
  native_deps=load(prior/'native-profile-headers-before.json')
  assert native_deps==load(prior/'native-profile-headers-after.json')
  for q,d in native_deps.items():assert h(q)==d and resolved.get(q)==d
  save(out/'native-profile-headers-before.json',native_deps)
  save(out/'reused-profile-checks.json',{'prior':str(prior),'three_commands_reexecuted':False,'original_status':load(prior_capture/'status.json'),'original_reference_failure':h(prior/'reference.log'),'profile_fixture_unchanged':h(HERE/'profile-check.c')==h(HERE.parent/'arp-flush-queued-preparation-v1/profile-check.c'),'scope':'Reuse completed nativeM/macros/strict checks with current dependency hashes. The reference parse failed before scheduling goals; new parse changes only ACSL clause order.'})
  macros=dict(re.findall(r'^#define ([A-Za-z_]\w*) ([^\n]+)$',(out/'profile-macros.log').read_text(),re.M));bound=macros['ARP_MAX_PENDING_PACKETS'];assert re.fullmatch(r'[1-9][0-9]*',bound)
  concrete=a.template.read_text().replace('@MAX_PENDING@',bound);assert '@MAX_PENDING@'not in concrete and not re.search(r'^\s*#',concrete,re.M);(out/'contracts.acsl').write_text(concrete)
  body=re.search(r'^function '+TARGET+r':\n  contract:\n(.*)\Z',concrete,re.S|re.M)[1];global_part,behaviors=body.split('    behavior quiet_state:',1); requirements,post=global_part.split('    ensures ',1); post='    ensures '+post;behaviors='    behavior quiet_state:'+behaviors
  profile=out/'profile';(profile/'config').mkdir(parents=True);(profile/'config/net_config.h').write_bytes((old/'config/net_config.h').read_bytes())
  for name in ['parse-command.txt','native-command.txt']:(profile/name).write_text((old/name).read_text().replace(str(old),str(profile)))
  save(profile/'measurement.json',{'bound':int(bound),'macro_log_sha256':h(out/'profile-macros.log'),'spellings':{k:macros.get(k)for k in ['ARP_MAX_PENDING_PACKETS','ARP_CACHE_SIZE','NET_MEM_POOL_SUPPORT','NET_RTOS_SUPPORT','IPV4_SUPPORT','IPV6_SUPPORT','ETH_SUPPORT','MEM_TRACE_LEVEL','ARP_TRACE_LEVEL']},'configuration_bytes_unchanged':h(profile/'config/net_config.h')==h(old/'config/net_config.h'),'scope':'No disabled branch or altered configuration; native static assertions bind actual enabled ARP/noRTOS/heap/no-hook profile.'})
  files={}
  for repo in ['CycloneTCP','Common','CycloneCRYPTO','CycloneSSL']:
   for directory,dirs,names in os.walk(root.parent/repo):
    dirs[:]=[d for d in dirs if not d.startswith('out-')and d not in ['.git','.frama-c','__pycache__','fixes','specs']]
    for name in names:
     src=Path(directory)/name
     if src.suffix not in ['.c','.h']:continue
     rel=Path(repo)/src.relative_to(root.parent/repo);files[str(rel)]=h(src)
     for variant in ['reference','candidate']:
      q=out/variant/rel;q.parent.mkdir(parents=True,exist_ok=True);q.symlink_to(src)
  source=root/'ipv4/arp_cache.c';text=source.read_text();entries=[x for x in m.extract(text)if x['function']==TARGET and x['definition']];assert len(entries)==1;site=entries[0];original=site['raw'];replacement=original[:3]+'\n'+requirements+original[3:-2]+'\n'+post+behaviors+original[-2:];reference=text[:site['start']]+replacement+text[site['end']:];assert m.c_tokens(reference)==m.c_tokens(text);q=out/'reference/CycloneTCP/ipv4/arp_cache.c';q.unlink();q.write_text(reference)
  save(out/'reference-addition.json',{'source':str(source),'source_sha256':h(source),'original_site':site,'reference_sha256':h(q),'exact_diff':''.join(difflib.unified_diff(text.splitlines(True),reference.splitlines(True))),'template':str(a.template),'template_sha256':h(a.template),'concrete_sha256':h(out/'contracts.acsl'),'scope':'Only additive clauses inside the exact existing C block. All old C/H clauses, controls, helper interfaces and loop annotations preserved; imported candidate C/H are byte-identical originals.'})
  oldcmd=shlex.split((profile/'parse-command.txt').read_text());frontend=oldcmd[1:oldcmd.index('ipv4/arp_cache.c')]
  def flags(forest):
   result=[]
   for flag in frontend:
    if not flag.startswith('-cpp-extra-args='):result.append(flag);continue
    words=shlex.split(flag.split('=',1)[1]);new=[];following=False
    def mp(s):
     q=Path(s);q=q if q.is_absolute()else root/q
     if not q.exists():return s
     if '/proof/frama-c/models/'in str(q):return str(q)
     try:return str(forest/q.relative_to(root.parent))
     except ValueError:return str(q)
    for word in words:
     if following:new.append(mp(word));following=False
     elif word in ['-include','-imacros','-I','-iquote','-isystem','-idirafter']:new.append(word);following=True
     elif word.startswith('-I'):new.append('-I'+mp(word[2:]))
     else:new.append(word)
    assert not following;result.append('-cpp-extra-args='+shlex.join(new))
   return result
  def generated():
   paths=[out/'contracts.acsl',a.template]+[q for v in ['reference','candidate']for q in(out/v).rglob('*')if q.is_file()and q.suffix in ['.c','.h']]+[q for q in profile.rglob('*')if q.is_file()]
   return{str(q):{'resolved':str(q.resolve()),'sha256':h(q)}for q in sorted(paths)}
  before=generated();save(out/'generated-inputs-before.json',before)
  try:
   allrows={};bodies={};deps={};share=Path(subprocess.check_output(['frama-c','-print-share-path'],text=True).strip());save(out/'share-path.json',{'path':str(share),'argv':['frama-c','-print-share-path']})
   for label,variant,extra in [('reference','reference',[]),('bare','candidate',[]),('imported','candidate',['-acsl-import-keep-unused-symbols','-acsl-import',str(out/'contracts.acsl')])]:
    forest=out/variant;cwd=forest/'CycloneTCP';sources=[str((cwd/u).resolve())if u.startswith('../')else str(cwd/u)for u in UNITS];argv=['frama-c',*flags(forest),*extra,*sources,'-then','-print','-no-unicode','-audit-prepare',str(out/(label+'-audit.json')),'-ocode',str(out/(label+'.c'))];run(out,label,argv,cwd)
    printed=(out/(label+'.c')).read_text();rows=m.extract(printed);assert len(rows)==len({r['function']for r in rows}),('Duplicate effective names',label);allrows[label]={r['function']:re.sub(r'\s+',' ',r['body']).strip()for r in rows};definitions=inv.definitions(printed);assert len(definitions)==len({f['name']for f in definitions});bodies[label]={f['name']:m.c_tokens(printed[f['body_start']:f['end']])for f in definitions}
    paths=m.stable_dependencies(m.audit_sources(out/(label+'-audit.json'),cwd));paths=[share/str(q)[len('/FRAMAC_SHARE/'):]if str(q).startswith('/FRAMAC_SHARE/')else q for q in paths];deps[label]={str(q):h(q)for q in paths}
   assert allrows['reference']==allrows['imported'];assert {k:v for k,v in allrows['bare'].items()if k!=TARGET}=={k:v for k,v in allrows['imported'].items()if k!=TARGET};assert allrows['bare'][TARGET]!=allrows['imported'][TARGET]
   assert bodies['reference']==bodies['bare'] and set(bodies['reference'])==set(bodies['imported']);assert set(SELECTED)<=set(bodies['imported']);assert all(h(out/'candidate'/p)==d for p,d in files.items())
   save(out/'parsed-comparison.json',{'effective_interfaces':len(allrows['imported']),'original_target':allrows['bare'][TARGET],'candidate_target':allrows['imported'][TARGET],'all_other_interfaces_equal':True,'normalized_body_count':len(bodies['imported']),'normalized_body_differences':[name for name in bodies['reference']if bodies['reference'][name]!=bodies['imported'][name]],'selected_bodies':{n:bodies['imported'][n]for n in SELECTED},'source_inputs':files,'dependencies':deps,'frontend':flags(out/'candidate'),'sources':[str((out/'candidate/CycloneTCP'/u).resolve())if u.startswith('../')else str(out/'candidate/CycloneTCP'/u)for u in UNITS],'cwd':str(out/'candidate/CycloneTCP'),'sidecar':str(out/'contracts.acsl'),'sidecar_sha256':h(out/'contracts.acsl'),'all_effective_contracts':allrows['imported'],'root':str(root),'view':str(out),'scope':'Zero-goal intended additive merge/body comparison only; dependency closure, exact eleven known printer block differences and original catalog/consumer audit remain separate before substantive runs.'})
   print(json.dumps({'effective_interfaces':len(allrows['imported']),'bodies':len(bodies['imported']),'selected':SELECTED,'source_inputs':len(files),'commands':3,'reused_native_commands':3,'substantive':False}))
  finally:
   after=generated();save(out/'generated-inputs-after.json',after);save(out/'generated-freeze.json',{'unchanged':before==after,'count':len(before)});assert before==after
 finally:
  if native_deps:
   after={p:h(p)for p in native_deps};save(out/'native-profile-headers-after.json',after);assert native_deps==after
if __name__=='__main__':main()
