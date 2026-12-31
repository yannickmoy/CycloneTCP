"""Original-body additive candidate, preserving every original helper and loop clause."""
from pathlib import Path
import argparse,difflib,hashlib,importlib.util,json,os,re,shlex,subprocess,sys
HERE=Path(__file__).resolve().parent
TARGET='arpCreateEntry'
CANDIDATES=[TARGET,'arpChangeState','arpFlushQueuedPackets','osGetSystemTime','osAcquireMutex','osReleaseMutex']
UNITS=['ipv4/arp_cache.c','core/net_mem.c','../Common/os_port_none.c','ipv4/arp.c','core/net.c']
SELECTED=[TARGET,'arpEnable','arpChangeState','netLock','netUnlock','osAcquireMutex','osReleaseMutex','osGetSystemTime','arpFlushQueuedPackets','netBufferFree','netBufferSetLength','memPoolFree','osFreeMem','memPoolAlloc','osAllocMem','netBufferAlloc','arpFlushCache','arpCreateEntry']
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
 for n in ['root','baseline','template','runtime_before','out']:p.add_argument('--'+n.replace('_','-'),type=Path,required=True)
 a=p.parse_args();root=a.root.resolve();out=a.out.resolve();assert not out.exists()and'specs'not in out.parts;out.mkdir(parents=True)
 tools=root/'proof/frama-c/specs/tools';sys.path.insert(0,str(tools));spec=importlib.util.spec_from_file_location('checked_importer',tools/'import_contracts.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);spec=importlib.util.spec_from_file_location('inventory',root/'proof/frama-c/codebase/inventory.py');inv=importlib.util.module_from_spec(spec);spec.loader.exec_module(inv)
 old=a.baseline/'ipv4__arp_cache.c';native=shlex.split((old/'native-command.txt').read_text());nativeflags=native[1:native.index('-fsyntax-only')];captured=load(a.runtime_before);resolved={str(Path(p).resolve()):d for p,d in captured.items()};native_deps={}
 try:
  for name,extra in [('profile-headers',['-M','-MT','profile']),('profile-macros',['-E','-dM']),('profile-strict',['-Wall','-Wextra','-Werror','-fsyntax-only'])]:
   run(out,name,['gcc',*nativeflags,*extra,str(HERE/'profile-check.c')],root)
   if name=='profile-headers':
    paths=shlex.split((out/(name+'.log')).read_text().replace('\\\n',' ').split(':',1)[1])
    for value in paths:
     q=Path(value);q=(q if q.is_absolute()else root/q).resolve();assert resolved.get(str(q))==h(q),('Uncaptured native dependency',q);native_deps[str(q)]=h(q)
    save(out/'native-profile-headers-before.json',native_deps)
  macros=dict(re.findall(r'^#define ([A-Za-z_]\w*) ([^\n]+)$',(out/'profile-macros.log').read_text(),re.M));bound=macros['ARP_MAX_PENDING_PACKETS'];assert re.fullmatch(r'[1-9][0-9]*',bound)
  # Resolve the already published clock interface instead of inventing a provider.
  catalog_path=root/'proof/frama-c/specs/contracts/catalog.json';catalog=load(catalog_path)
  entries=[e for e in catalog['entries']if e['repository']=='CycloneTCP'and e['source']=='proof/frama-c/models/snmp_boot_clock.h'];assert len(entries)==1;entry=entries[0]
  header=root/entry['source'];canonical_template=catalog_path.parent/entry['template'];assert h(header)==entry['source_sha256']and h(canonical_template)==entry['template_sha256']
  sites=[x for x in entry['contracts']if x['function']=='osGetSystemTime'];assert len(sites)==1;site=sites[0];clock_raw=header.read_text()[site['start']:site['end']];assert hashlib.sha256(clock_raw.encode()).hexdigest()==site['raw_sha256']
  names=set(re.findall(r'^#define (\w+)(?:\s|$)',(out/'profile-macros.log').read_text(),re.M));assert 'USE_NO_RTOS'in names and not names&{'__linux__','__FreeBSD__','_WIN32','ARP_CHANGE_STATE_HOOK'}
  conversion=re.findall(r'^#define OS_SYSTICKS_TO_MS\((\w+)\) (.+)$',(out/'profile-macros.log').read_text(),re.M);assert len(conversion)==1 and re.sub(r'\s+','',conversion[0][1])=='('+conversion[0][0]+')',conversion
  clock_body=clock_raw[3:-2];clock_sidecar='function osGetSystemTime:\n  contract:\n'+clock_body+'\n'
  mutex_entries=[e for e in catalog['entries']if e['repository']=='CycloneTCP'and e['source']=='proof/frama-c/models/common_helpers.h'];assert len(mutex_entries)==1;me=mutex_entries[0];mh=root/me['source'];mt=catalog_path.parent/me['template'];assert h(mh)==me['source_sha256']and h(mt)==me['template_sha256']
  mutex_sites=[s for s in me['contracts']if s['function']in ['osAcquireMutex','osReleaseMutex']];assert len(mutex_sites)==2;mutex_contracts={};mutex_items=[]
  for ms in mutex_sites:
   raw=mh.read_text()[ms['start']:ms['end']];assert hashlib.sha256(raw.encode()).hexdigest()==ms['raw_sha256'];mutex_contracts[ms['function']]=raw;mutex_items.append({'site':ms,'raw_contract':raw})
  mutex_sidecar='\n'.join('function '+name+':\n  contract:\n'+raw[3:-2]+'\n'for name,raw in mutex_contracts.items())
  save(out/'mutex-resolution.json',{'catalog':str(catalog_path),'catalog_sha256':h(catalog_path),'source':str(mh),'source_sha256':h(mh),'canonical_template':str(mt),'canonical_template_sha256':h(mt),'contracts':mutex_items,'guard_USE_NO_RTOS':True,'scope':'Only existing exact canonical clauses imported against actual selected empty noRTOS bodies; no proof-header inclusion, RTOS override theorem, changed requirement or inherited proof. Independently checked leaf/consumer obligations remain necessary.'})
  template=a.template.read_text();cache_size=macros['ARP_CACHE_SIZE'];assert re.fullmatch(r'[1-9][0-9]*',cache_size)
  helper_templates={n:(a.template.parent/n).read_text()for n in ['state-helper.acsl.in','queue-helper.acsl.in']}
  dependency=load(a.template.parent/'dependencies.json')
  family=a.template.parent.parent.resolve();resolved_predecessors={}
  for key,item in dependency['predecessors'].items():
   rel=Path(item['package_relative']);assert not rel.is_absolute() and '..' not in rel.parts;path=(family/rel).resolve();assert path.is_relative_to(family) and h(path)==item['sha256'];assert resolved.get(str(path))==item['sha256'],('Uncaptured predecessor',path);resolved_predecessors[key]={'path':str(path),'sha256':h(path)}
  for key,name in [('state','state-helper.acsl.in'),('queue','queue-helper.acsl.in')]:assert helper_templates[name]==Path(resolved_predecessors[key]['path']).read_text()
  dependency={**dependency,'resolved_predecessors':resolved_predecessors}
  concrete=template
  substitutions={'@CACHE_SIZE@':cache_size,'@MAX_PENDING@':bound,'@STATE_CONTRACT@':helper_templates['state-helper.acsl.in'],'@QUEUE_CONTRACT@':helper_templates['queue-helper.acsl.in'],'@CANONICAL_CLOCK@':clock_sidecar,'@CANONICAL_MUTEX@':mutex_sidecar}
  for key in ['@STATE_CONTRACT@','@QUEUE_CONTRACT@','@CANONICAL_CLOCK@','@CANONICAL_MUTEX@','@CACHE_SIZE@','@MAX_PENDING@']:concrete=concrete.replace(key,substitutions[key])
  assert '@'not in concrete and not re.search(r'^\s*#',concrete,re.M);(out/'contracts.acsl').write_text(concrete)
  blocks={name:body for name,body in re.findall(r'^function (\w+):\n  contract:\n(.*?)(?=^function |\Z)',concrete,re.M|re.S)}
  assert set(blocks)==set(CANDIDATES)
  # Remove only full-line template comments from injected contract text.
  blocks={n:'\n'.join(line for line in body.splitlines()if not line.strip().startswith('//'))+'\n'for n,body in blocks.items()}
  save(out/'clock-resolution.json',{'catalog':str(catalog_path),'catalog_sha256':h(catalog_path),'source':str(header),'source_sha256':h(header),'canonical_template':str(canonical_template),'canonical_template_sha256':h(canonical_template),'site':site,'raw_contract':clock_raw,'native_macro_guard_satisfied':True,'identity_macro':conversion[0],'scope':'Exact existing canonical declaration clauses resolved under measured source guard; header/common_helpers are not included as providers. Actual noRTOS clock body is selected and must be proved separately. No prior proof transfer.'})
  profile=out/'profile';(profile/'config').mkdir(parents=True);(profile/'config/net_config.h').write_bytes((old/'config/net_config.h').read_bytes())
  for name in ['parse-command.txt','native-command.txt']:(profile/name).write_text((old/name).read_text().replace(str(old),str(profile)))
  save(profile/'measurement.json',{'bound':int(bound),'cache_size':int(cache_size),'macro_log_sha256':h(out/'profile-macros.log'),'spellings':{k:macros.get(k)for k in ['ARP_MAX_PENDING_PACKETS','ARP_CACHE_SIZE','NET_MEM_POOL_SUPPORT','NET_RTOS_SUPPORT','IPV4_SUPPORT','IPV6_SUPPORT','ETH_SUPPORT','MEM_TRACE_LEVEL','ARP_TRACE_LEVEL']},'configuration_bytes_unchanged':h(profile/'config/net_config.h')==h(old/'config/net_config.h'),'scope':'No disabled branch or altered configuration; native static assertions bind actual enabled ARP/noRTOS/heap/no-hook profile.'})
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
  primary_source=root/'ipv4/arp_cache.c';primary_text=primary_source.read_text();primary_sites=[x for x in m.extract(primary_text)if x['function']==TARGET and x['definition']];assert len(primary_sites)==1;primary_site=primary_sites[0];primary_raw=primary_site['raw'];primary_terms,primary_posts=blocks[TARGET].split('    ensures ',1);primary_posts='    ensures '+primary_posts;primary_replacement=primary_raw[:3]+'\n'+primary_terms+primary_raw[3:-2]+'\n'+primary_posts+primary_raw[-2:];primary_reference=primary_text[:primary_site['start']]+primary_replacement+primary_text[primary_site['end']:]
  assert m.c_tokens(primary_reference)==m.c_tokens(primary_text);pq=out/'reference/CycloneTCP/ipv4/arp_cache.c'
  source=root/'ipv4/arp_cache.c';text=source.read_text();sites=[];replacements=[(primary_site['start'],primary_site['end'],primary_replacement)]
  for name in ['arpChangeState','arpFlushQueuedPackets']:
   entries=[x for x in m.extract(text)if x['function']==name and x['definition']];assert len(entries)==1;site=entries[0];sites.append(site);original=site['raw'];body=blocks[name]
   if name=='arpChangeState':
    terms,post=body.split('    ensures ',1);post='    ensures '+post;anchor='   requires \\separated(entry, &systemTicks);\n';assert original.count(anchor)==1;replacement=original.replace(anchor,anchor+terms,1)
   else:
    terms,post=body.split('    ensures ',1);post='    ensures '+post;assert original.startswith('/*@');replacement=original[:3]+'\n'+terms+original[3:]
   replacement=replacement[:-2]+'\n'+post+replacement[-2:];replacements.append((site['start'],site['end'],replacement))
  reference=text
  for start,end,replacement in sorted(replacements,reverse=True):reference=reference[:start]+replacement+reference[end:]
  assert m.c_tokens(reference)==m.c_tokens(text);q=out/'reference/CycloneTCP/ipv4/arp_cache.c';q.unlink();q.write_text(reference)
  clock_source=root.parent/'Common/os_port_none.c';ct=clock_source.read_text();os_contracts={'osGetSystemTime':clock_raw,**mutex_contracts};assert not[x for x in m.extract(ct)if x['function']in os_contracts];defs=inv.definitions(ct);insertions=[]
  for name,raw in os_contracts.items():
   definitions=[f for f in defs if f['name']==name];assert len(definitions)==1;insertions.append((definitions[0]['start'],raw+'\n'))
  cref=ct
  for start,raw in sorted(insertions,reverse=True):cref=cref[:start]+raw+cref[start:]
  assert m.c_tokens(cref)==m.c_tokens(ct);cq=out/'reference/Common/os_port_none.c';cq.unlink();cq.write_text(cref)
  save(out/'reference-addition.json',{'primary_source':str(primary_source),'primary_source_sha256':h(primary_source),'primary_original_site':primary_site,'primary_only_reference_text_sha256':hashlib.sha256(primary_reference.encode()).hexdigest(),'primary_only_reference_is_diagnostic_text_not_analyzed':True,'combined_reference_sha256':h(pq),'primary_exact_diff':''.join(difflib.unified_diff(primary_text.splitlines(True),primary_reference.splitlines(True))),'source':str(source),'source_sha256':h(source),'original_sites':sites,'helper_resolution':dependency,'reference_sha256':h(q),'exact_diff':''.join(difflib.unified_diff(text.splitlines(True),reference.splitlines(True))),'clock_source':str(clock_source),'clock_source_sha256':h(clock_source),'clock_reference_sha256':h(cq),'canonical_os_functions':list(os_contracts),'mutex_resolution_sha256':h(out/'mutex-resolution.json'),'clock_exact_diff':''.join(difflib.unified_diff(ct.splitlines(True),cref.splitlines(True))),'template':str(a.template),'template_sha256':h(a.template),'concrete_sha256':h(out/'contracts.acsl'),'scope':'Guarded reached-state candidate domain and normal-return slot/state postconditions with unchanged inherited state/queue candidates plus exact existing canonical clock and two mutex contracts at their actual definitions. Original C/H/loop clauses and executable tokens preserved; target adds explicit readability/reached-state requirements and first-slot writability, with remaining general helper requirements open. Candidate original C/H is byte-identical; no proof-header providers.'})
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
   paths=[out/'contracts.acsl',*a.template.parent.glob('*')]+[q for v in ['reference','candidate']for q in(out/v).rglob('*')if q.is_file()and q.suffix in ['.c','.h']]+[q for q in profile.rglob('*')if q.is_file()]
   return{str(q):{'resolved':str(q.resolve()),'sha256':h(q)}for q in sorted(paths)}
  before=generated();save(out/'generated-inputs-before.json',before)
  try:
   allrows={};bodies={};deps={};share=Path(subprocess.check_output(['frama-c','-print-share-path'],text=True).strip());save(out/'share-path.json',{'path':str(share),'argv':['frama-c','-print-share-path']})
   for label,variant,extra in [('reference','reference',[]),('bare','candidate',[]),('imported','candidate',['-acsl-import-keep-unused-symbols','-acsl-import',str(out/'contracts.acsl')])]:
    forest=out/variant;cwd=forest/'CycloneTCP';sources=[str((cwd/u).resolve())if u.startswith('../')else str(cwd/u)for u in UNITS];argv=['frama-c',*flags(forest),*extra,*sources,'-then','-print','-no-unicode','-audit-prepare',str(out/(label+'-audit.json')),'-ocode',str(out/(label+'.c'))];run(out,label,argv,cwd)
    printed=(out/(label+'.c')).read_text();rows=m.extract(printed);assert len(rows)==len({r['function']for r in rows}),('Duplicate effective names',label);allrows[label]={r['function']:re.sub(r'\s+',' ',r['body']).strip()for r in rows};definitions=inv.definitions(printed);assert len(definitions)==len({f['name']for f in definitions});bodies[label]={f['name']:m.c_tokens(printed[f['body_start']:f['end']])for f in definitions}
    paths=m.stable_dependencies(m.audit_sources(out/(label+'-audit.json'),cwd));paths=[share/str(q)[len('/FRAMAC_SHARE/'):]if str(q).startswith('/FRAMAC_SHARE/')else q for q in paths];deps[label]={str(q):h(q)for q in paths}
   assert allrows['reference']==allrows['imported'];assert {k:v for k,v in allrows['bare'].items()if k not in CANDIDATES}=={k:v for k,v in allrows['imported'].items()if k not in CANDIDATES};assert allrows['bare'][TARGET]!=allrows['imported'][TARGET] and 'osGetSystemTime'not in allrows['bare'] and 'osGetSystemTime'in allrows['imported']
   assert bodies['reference']==bodies['bare'] and set(bodies['reference'])==set(bodies['imported']);assert set(SELECTED)<=set(bodies['imported']);assert all(h(out/'candidate'/p)==d for p,d in files.items())
   save(out/'parsed-comparison.json',{'effective_interfaces':len(allrows['imported']),'original_target':allrows['bare'][TARGET],'candidate_target':allrows['imported'][TARGET],'original_helper_contracts':{n:allrows['bare'].get(n)for n in CANDIDATES},'candidate_helper_contracts':{n:allrows['imported'][n]for n in CANDIDATES},'clock_contract':allrows['imported']['osGetSystemTime'],'candidate_functions':CANDIDATES,'all_other_interfaces_equal':True,'normalized_body_count':len(bodies['imported']),'normalized_body_differences':[name for name in bodies['reference']if bodies['reference'][name]!=bodies['imported'][name]],'selected_bodies':{n:bodies['imported'][n]for n in SELECTED},'source_inputs':files,'dependencies':deps,'frontend':flags(out/'candidate'),'sources':[str((out/'candidate/CycloneTCP'/u).resolve())if u.startswith('../')else str(out/'candidate/CycloneTCP'/u)for u in UNITS],'cwd':str(out/'candidate/CycloneTCP'),'sidecar':str(out/'contracts.acsl'),'sidecar_sha256':h(out/'contracts.acsl'),'all_effective_contracts':allrows['imported'],'root':str(root),'view':str(out),'scope':'Zero-goal intended Create target/canonical-clock/mutex merge comparison only; dependency closure, exact printer differences, canonical profile and affected consumers remain separate before substantive runs.'})
   print(json.dumps({'effective_interfaces':len(allrows['imported']),'bodies':len(bodies['imported']),'selected':SELECTED,'source_inputs':len(files),'commands':6,'reused_native_commands':0,'substantive':False}))
  finally:
   after=generated();save(out/'generated-inputs-after.json',after);save(out/'generated-freeze.json',{'unchanged':before==after,'count':len(before)});assert before==after
 finally:
  if native_deps:
   after={p:h(p)for p in native_deps};save(out/'native-profile-headers-after.json',after);assert native_deps==after
if __name__=='__main__':main()
