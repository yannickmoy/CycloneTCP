"""Original-body lifecycle/mutex candidate import; preserve other helper interfaces."""
from pathlib import Path
import argparse,hashlib,importlib.util,json,os,re,shlex,subprocess,sys
HERE=Path(__file__).resolve().parent
TARGETS=['dnsSdResponderInit','dnsSdResponderDeinit','osAcquireMutex','osReleaseMutex']
UNITS=['dns_sd/dns_sd_responder.c','core/net.c','../Common/os_port_none.c','core/socket.c']
def h(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def save(p,x):
 p.parent.mkdir(parents=True,exist_ok=True)
 with p.open('x') as f:json.dump(x,f,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
def load(root):
 tools=root/'proof/frama-c/specs/tools';sys.path.insert(0,str(tools));spec=importlib.util.spec_from_file_location('checked_importer',tools/'import_contracts.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m

def check_bodies(body_tokens):
 assert body_tokens['reference']==body_tokens['bare']
 normalized=dict(body_tokens['imported']);rule={'applied':False}
 name='dnsSdResponderInit'
 if normalized[name]!=body_tokens['reference'][name]:
  statements='service=context->services+i;memset((void*)service,0,sizeof(struct_DnsSdResponderService));service->context=context;service->state=MDNS_STATE_INIT;'
  wrapped='while(i<context->numServices){{'+statements+'}i++;}'
  plain='while(i<context->numServices){'+statements+'i++;}'
  assert normalized[name].count(wrapped)==1
  assert body_tokens['reference'][name].count(plain)==1
  normalized[name]=normalized[name].replace(wrapped,plain,1)
  rule={'applied':True,'function':name,'wrapped':wrapped,'plain':plain,'scope':'One extra importer compound around four unchanged assignment/call statements. No declaration, VLA, label, jump or new lifetime; order, guard, increment, calls and all other body tokens unchanged. Original C/H executable token identity remains a separate mandatory check.'}
 assert normalized==body_tokens['reference']
 return rule,normalized

def main():
 p=argparse.ArgumentParser();p.add_argument('--root',type=Path,required=True);p.add_argument('--baseline',type=Path,required=True);p.add_argument('--contract',type=Path,required=True);p.add_argument('--out',type=Path,required=True);p.add_argument('--loop',type=Path,required=True);a=p.parse_args();a.root=a.root.resolve();assert not a.out.exists() and 'specs' not in a.out.parts;a.out.mkdir(parents=True);m=load(a.root);share=Path(subprocess.check_output(['frama-c','-print-share-path'],text=True).strip());assert (share/'libc').is_dir();save(a.out/'share-path.json',{'argv':['frama-c','-print-share-path'],'path':str(share)})
 loop=a.loop.read_text();assert loop.startswith('/*@') and loop.rstrip().endswith('*/') and 'loop variant' in loop
 raw=a.contract.read_text();assert not re.search(r'^\s*#',raw,re.M);blocks={}
 for match in re.finditer(r'^function (\w+):\n  contract:\n(.*?)(?=^function |\Z)',raw,re.M|re.S):blocks[match[1]]='/*@\n'+match[2].rstrip()+'\n*/'
 assert set(blocks)==set(TARGETS);files={};changes=[]
 for repo in ['CycloneTCP','Common','CycloneCRYPTO','CycloneSSL']:
  origin=a.root.parent/repo
  for directory,dirs,names in os.walk(origin):
   dirs[:]=[x for x in dirs if not x.startswith('out-') and x not in ('.git','.frama-c','__pycache__','fixes','specs')]
   for name in names:
    src=Path(directory)/name
    if src.suffix not in ('.c','.h'):continue
    rel=Path(repo)/src.relative_to(origin);files[str(rel)]=h(src)
    for variant in ['reference','candidate']:
     dst=a.out/variant/rel;dst.parent.mkdir(parents=True,exist_ok=True);dst.symlink_to(src)
 for rel,names in [('CycloneTCP/dns_sd/dns_sd_responder.c',TARGETS[:2]),('CycloneTCP/dns_sd/dns_sd_responder.h',TARGETS[:2]),('Common/os_port_none.c',TARGETS[2:]),('Common/os_port_none.h',TARGETS[2:])]:
  old=(a.out/'reference'/rel).read_text();rows=m.extract(old);edits=[]
  for name in names:
   selected=[x for x in rows if x['function']==name]
   if name.startswith('dnsSd'):assert len(selected)==1
   else:
    assert not selected
    if rel.endswith('.h'):assert len(re.findall(r'^void '+name+r'\s*\(OsMutex \*mutex\)\s*;',old,re.M))==1
   if selected:
    row=selected[0];edits.append((row['start'],row['end'],name,old[row['start']:row['end']]))
   elif rel.endswith('.c'):
    signatures=list(re.finditer(r'^void '+name+r'\s*\(OsMutex \*mutex\)\s*\{',old,re.M));assert len(signatures)==1
    body=old[signatures[0].end():old.index('}',signatures[0].end())];assert not re.sub(r'/\*.*?\*/|//[^\n]*','',body,flags=re.S).strip(),'Expected actual empty no-RTOS body'
    start=signatures[0].start();edits.append((start,start,name,''))
  for variant in ['reference','candidate']:
   new=old
   for start,end,name,original in sorted(edits,reverse=True):
    replacement=blocks[name]+'\n' if variant=='reference' and rel.endswith('.c') else '\n'*original.count('\n')
    new=new[:start]+replacement+new[end:]
   if rel=='CycloneTCP/dns_sd/dns_sd_responder.c':
    start=new.index('error_t dnsSdResponderInit(');end=new.index('error_t dnsSdResponderStart(',start);part=new[start:end];needle='   for(i = 0; i < context->numServices; i++)';assert part.count(needle)==1;part=part.replace(needle,'   '+loop+needle,1);new=new[:start]+part+new[end:]
   assert m.c_tokens(old)==m.c_tokens(new);dst=a.out/variant/rel;dst.unlink();dst.write_text(new)
  changes.append({'path':rel,'original_sha256':hashlib.sha256(old.encode()).hexdigest(),'edits':[{'start':x,'end':y,'function':n,'original_contract':o} for x,y,n,o in edits],'scope':'Target C/H interfaces replaced; two actual no-RTOS helpers receive exact canonical clauses. Checked Init loop annotation added in both reference/candidate C views. No executable or helper-interface change.','loop_annotation_sha256':h(a.loop) if rel=='CycloneTCP/dns_sd/dns_sd_responder.c' else None})
 (a.out/'contracts.acsl').write_text(raw)
 old=shlex.split((a.baseline/'dns_sd__dns_sd_responder.c/parse-command.txt').read_text());frontend=old[1:old.index('dns_sd/dns_sd_responder.c')]
 def flags(forest):
  output=[]
  for flag in frontend:
   if not flag.startswith('-cpp-extra-args='):output.append(flag);continue
   words=shlex.split(flag.split('=',1)[1]);new=[];following=False
   def map_path(value):
    p=Path(value) if Path(value).is_absolute() else a.root/value
    if not p.exists():return value
    if '/proof/frama-c/models/' in str(p):return str(p)
    try:return str(forest/p.relative_to(a.root.parent))
    except ValueError:return str(p)
   for word in words:
    if following:new.append(map_path(word));following=False
    elif word in ('-include','-imacros','-I','-iquote','-isystem','-idirafter'):new.append(word);following=True
    elif word.startswith('-I'):new.append('-I'+map_path(word[2:]))
    else:new.append(word)
   assert not following;output.append('-cpp-extra-args='+shlex.join(new))
  return output
 effective={};deps={};body_tokens={}
 for label,variant,extra in [('reference','reference',[]),('bare','candidate',[]),('imported','candidate',['-acsl-import-keep-unused-symbols','-acsl-import',str(a.out/'contracts.acsl')])]:
  forest=a.out/variant;cwd=forest/'CycloneTCP';argv=['frama-c',*flags(forest),*extra,*[str((cwd/u).resolve()) if u.startswith('../') else str(cwd/u) for u in UNITS],'-then','-print','-no-unicode','-audit-prepare',str(a.out/(label+'-audit.json')),'-ocode',str(a.out/(label+'.c'))];save(a.out/(label+'-argv.json'),{'argv':argv,'cwd':str(cwd)})
  with (a.out/(label+'.log')).open('xb') as f:
   try:r=subprocess.run(argv,cwd=cwd,stdout=f,stderr=subprocess.STDOUT,timeout=90);status={'returncode':r.returncode,'timeout':False}
   except subprocess.TimeoutExpired:status={'returncode':None,'timeout':True}
  save(a.out/(label+'-status.json'),status);assert status=={'returncode':0,'timeout':False},label
  printed=(a.out/(label+'.c')).read_text();body_tokens[label]={}
  for name in TARGETS:
   ret='error_t' if name=='dnsSdResponderInit' else 'void';matches=list(re.finditer(r'^'+ret+r'\s+'+name+r'\s*\([^;{}]*\)\s*\{',printed,re.M));assert len(matches)==1,(label,name)
   start=matches[0].end()-1;depth=0;end=None
   for token in m.TOKENS.finditer(printed,start):
    if token[0]=='{':depth+=1
    elif token[0]=='}':
     depth-=1
     if depth==0:end=token.end();break
   assert end is not None;body_tokens[label][name]=m.c_tokens(printed[start:end])
  assert all(x+'(' not in body_tokens[label]['dnsSdResponderInit'] for x in ('printf','osSuspendAllTasks','osResumeAllTasks')),'Trace-active profile not covered by frame candidate'
  rows=m.extract(printed);sel=[x for x in rows if x['function'] in TARGETS];assert len({x['function'] for x in sel})==len(sel);effective[label]={x['function']:re.sub(r'\s+',' ',x['body']).strip() for x in sel}
  paths=m.stable_dependencies(m.audit_sources(a.out/(label+'-audit.json'),cwd));paths=[share/str(p)[len('/FRAMAC_SHARE/'):]  if str(p).startswith('/FRAMAC_SHARE/') else p for p in paths];deps[label]={str(p):h(p) for p in paths}
 rule,normalized=check_bodies(body_tokens)
 save(a.out/'profile-body-audit.json',{'trace_active':False,'body_tokens':body_tokens['imported'],'normalization':rule,'normalized_body_tokens':normalized,'body_token_sha256':{k:hashlib.sha256(v.encode()).hexdigest() for k,v in body_tokens['imported'].items()},'scope':'Selected original bodies match after the documented single redundant compound normalization when needed. Original no-RTOS mutex definitions separately checked empty; no callback or logging provider.'})
 assert set(effective['reference'])==set(TARGETS)
 assert effective['reference']==effective['imported'] and not effective['bare']
 def norm(d,v):return sorted(str(Path(p)).replace(str(a.out/v),'PRIVATE') for p in d)
 assert norm(deps['reference'],'reference')==norm(deps['bare'],'candidate')==norm(deps['imported'],'candidate')
 # Check full helper effective contracts too; only the four selected candidate interfaces differ in the bare view.
 allrows={x:{r['function']:re.sub(r'\s+',' ',r['body']).strip() for r in m.extract((a.out/(x+'.c')).read_text())} for x in ['reference','bare','imported']}
 assert allrows['reference']==allrows['imported']
 assert {k:v for k,v in allrows['bare'].items() if k not in TARGETS}=={k:v for k,v in allrows['reference'].items() if k not in TARGETS}
 save(a.out/'consumption.json',{'source_inputs':files,'changes':changes,'matched_effective_contracts':effective['imported'],'all_effective_interfaces':len(allrows['imported']),'unchanged_interfaces_equal':True,'candidate_functions':TARGETS,'frontend':flags(a.out/'candidate'),'sources':[str(a.out/'candidate/CycloneTCP'/u) for u in UNITS],'cwd':str(a.out/'candidate/CycloneTCP'),'sidecar':str(a.out/'contracts.acsl'),'sidecar_sha256':h(a.out/'contracts.acsl'),'dependencies':deps,'root':str(a.root),'view':str(a.out),'body_annotations':{'path':str(a.loop),'sha256':h(a.loop)},'original':str(a.out/'reference/CycloneTCP'),'reviewed':False,'accepted':False,'certified':False})
 print(json.dumps({'interfaces':len(allrows['imported']),'units':len(UNITS),'scope':'two target and two actual no-RTOS helper candidates; all other interfaces unchanged; no certificate'}))
if __name__=='__main__':main()
