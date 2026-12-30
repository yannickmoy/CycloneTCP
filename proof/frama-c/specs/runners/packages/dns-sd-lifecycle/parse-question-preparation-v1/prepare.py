"""Original-body ParseQuestion candidate import; preserve all helper interfaces."""
from pathlib import Path
import argparse,hashlib,importlib.util,json,os,re,shlex,subprocess,sys
HERE=Path(__file__).resolve().parent
TARGETS=['dnsSdResponderParseQuestion']
RETURNS={'dnsSdResponderParseQuestion':'error_t'}
UNITS=['dns_sd/dns_sd_responder_misc.c','dns_sd/dns_sd_responder.c','mdns/mdns_common.c','mdns/mdns_responder.c','mdns/mdns_responder_misc.c','core/net.c','core/net_misc.c','core/net_mem.c','core/ethernet.c','core/udp.c','core/ip.c','core/socket.c','core/socket_misc.c','ipv4/ipv4.c','ipv4/ipv4_misc.c','ipv4/ipv4_multicast.c','ipv6/ipv6.c','ipv6/ipv6_misc.c','ipv6/ipv6_multicast.c','dns/dns_common.c','dns/dns_debug.c','../Common/os_port_none.c','../Common/cpu_endian.c']
def h(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def save(p,x):
 p.parent.mkdir(parents=True,exist_ok=True)
 with p.open('x') as f:json.dump(x,f,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
def load(root):
 tools=root/'proof/frama-c/specs/tools';sys.path.insert(0,str(tools));spec=importlib.util.spec_from_file_location('checked_importer',tools/'import_contracts.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m

def check_bodies(body_tokens):
 assert body_tokens['reference']==body_tokens['bare']
 normalized=dict(body_tokens['imported']);rules=[];name='dnsSdResponderParseQuestion'
 if normalized[name]!=body_tokens['reference'][name]:
  # Importer wraps the statements of this declaration-free for-loop body.
  # Accept exactly one opening brace after the existing while, and its matched
  # closing brace immediately before the sole increment. No token is reordered.
  text=normalized[name];prefix='while(i<context->numServices){{service=context->services+i;'
  assert text.count(prefix)==1 and text.count('i++;')==1
  opening=text.index(prefix)+len('while(i<context->numServices){')
  depth=0;closing=None
  for index in range(opening,len(text)):
   if text[index]=='{':depth+=1
   elif text[index]=='}':
    depth-=1
    if depth==0:closing=index;break
  assert closing is not None and text[closing+1:].startswith('i++;}')
  normalized[name]=text[:opening]+text[opening+1:closing]+text[closing+1:]
  assert normalized[name]==body_tokens['reference'][name]
  rules.append({'function':name,'rule':'one importer-inserted compound around declaration-free original loop statements, excluding increment','open_token_offset':opening,'close_token_offset':closing,'reference_sha256':hashlib.sha256(body_tokens['reference'][name].encode()).hexdigest(),'imported_sha256':hashlib.sha256(text.encode()).hexdigest(),'remaining_tokens_exact':True})
 assert body_tokens['reference']==normalized,'Any other body difference is unsupported'
 return {'rules':rules},normalized

def main():
 p=argparse.ArgumentParser();p.add_argument('--root',type=Path,required=True);p.add_argument('--baseline',type=Path,required=True);p.add_argument('--contract',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();a.root=a.root.resolve();assert not a.out.exists() and 'specs' not in a.out.parts;a.out.mkdir(parents=True);m=load(a.root);share=Path(subprocess.check_output(['frama-c','-print-share-path'],text=True).strip());assert (share/'libc').is_dir();save(a.out/'share-path.json',{'argv':['frama-c','-print-share-path'],'path':str(share)})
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
 for rel,names in [('CycloneTCP/dns_sd/dns_sd_responder_misc.c',TARGETS),('CycloneTCP/dns_sd/dns_sd_responder_misc.h',TARGETS)]:
  old=(a.out/'reference'/rel).read_text();rows=m.extract(old);edits=[]
  for name in names:
   selected=[x for x in rows if x['function']==name]
   if name.startswith('dnsSd'):assert len(selected)==1
   else:
    assert not selected
    if rel.endswith('.h'):assert len(re.findall(r'^'+RETURNS[name]+' '+name+r'\s*\([^;{}]*\)\s*;',old,re.M))==1
   if selected:
    row=selected[0];edits.append((row['start'],row['end'],name,old[row['start']:row['end']]))
   elif rel.endswith('.c'):
    signatures=list(re.finditer(r'^'+RETURNS[name]+' '+name+r'\s*\([^;{}]*\)\s*\{',old,re.M));assert len(signatures)==1
    if name in ['osAcquireMutex','osReleaseMutex']:
     body=old[signatures[0].end():old.index('}',signatures[0].end())];assert not re.sub(r'/\*.*?\*/|//[^\n]*','',body,flags=re.S).strip(),'Expected actual empty no-RTOS mutex body'
    start=signatures[0].start();edits.append((start,start,name,''))
  for variant in ['reference','candidate']:
   new=old
   for start,end,name,original in sorted(edits,reverse=True):
    replacement=blocks[name]+'\n' if variant=='reference' and rel.endswith('.c') else '\n'*original.count('\n')
    new=new[:start]+replacement+new[end:]
   assert m.c_tokens(old)==m.c_tokens(new);dst=a.out/variant/rel;dst.unlink();dst.write_text(new)
  changes.append({'path':rel,'original_sha256':hashlib.sha256(old.encode()).hexdigest(),'edits':[{'start':x,'end':y,'function':n,'original_contract':o} for x,y,n,o in edits],'scope':'Only ParseQuestion C/H interfaces replaced in disposable views. Every other helper/interface/loop remains original.'})
 (a.out/'contracts.acsl').write_text(raw)
 old=shlex.split((a.baseline/'dns_sd__dns_sd_responder_misc.c/parse-command.txt').read_text());frontend=old[1:old.index('dns_sd/dns_sd_responder_misc.c')]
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
 native=shlex.split((a.baseline/'dns_sd__dns_sd_responder_misc.c/native-command.txt').read_text());native_flags=[]
 for flag in native[1:native.index('-fsyntax-only')]:
  if flag.startswith('-I'):
   path=Path(flag[2:]);path=path if path.is_absolute()else a.root/path;flag='-I'+str(path)
  native_flags.append(flag)
 for name,tail in [('profile-headers',['-M','-MT','profile']),('profile-strict',['-Wall','-Wextra','-Werror','-fsyntax-only'])]:
  argv=['gcc',*native_flags,*tail,str(HERE/'profile-check.c')];save(a.out/(name+'-argv.json'),{'argv':argv,'cwd':str(a.root)})
  with (a.out/(name+'.log')).open('xb')as stream:run=subprocess.run(argv,cwd=a.root,stdout=stream,stderr=subprocess.STDOUT,timeout=90)
  save(a.out/(name+'-status.json'),{'returncode':run.returncode});assert run.returncode==0,name
 effective={};deps={};body_tokens={}
 for label,variant,extra in [('reference','reference',[]),('bare','candidate',[]),('imported','candidate',['-acsl-import-keep-unused-symbols','-acsl-import',str(a.out/'contracts.acsl')])]:
  forest=a.out/variant;cwd=forest/'CycloneTCP';argv=['frama-c',*flags(forest),*extra,*[str((cwd/u).resolve()) if u.startswith('../') else str(cwd/u) for u in UNITS],'-then','-print','-no-unicode','-audit-prepare',str(a.out/(label+'-audit.json')),'-ocode',str(a.out/(label+'.c'))];save(a.out/(label+'-argv.json'),{'argv':argv,'cwd':str(cwd)})
  with (a.out/(label+'.log')).open('xb') as f:
   try:r=subprocess.run(argv,cwd=cwd,stdout=f,stderr=subprocess.STDOUT,timeout=90);status={'returncode':r.returncode,'timeout':False}
   except subprocess.TimeoutExpired:status={'returncode':None,'timeout':True}
  save(a.out/(label+'-status.json'),status);assert status=={'returncode':0,'timeout':False},label
  printed=(a.out/(label+'.c')).read_text();body_tokens[label]={}
  for name in TARGETS:
   ret='(?:error_t|int)';matches=list(re.finditer(r'^'+ret+r'\s+'+name+r'\s*\([^;{}]*\)\s*\{',printed,re.M));assert len(matches)==1,(label,name)
   start=matches[0].end()-1;depth=0;end=None
   for token in m.TOKENS.finditer(printed,start):
    if token[0]=='{':depth+=1
    elif token[0]=='}':
     depth-=1
     if depth==0:end=token.end();break
   assert end is not None;body_tokens[label][name]=m.c_tokens(printed[start:end])
  target=body_tokens[label][TARGETS[0]]
  for token in ['qclass=swapInt16(question->qclass);','qtype=swapInt16(question->qtype);','swapInt16((query->udpHeader)->srcPort)']:
   assert token in target,('Unmatched little-endian prefix',label,token)
  assert re.search(r'qclass=.*?~0x8000',target),('Missing actual QU mask',label)
  raw_body=printed[start:end]
  loop=re.search(r'while\s*\(i < context->numServices\)\s*\{',raw_body);assert loop
  assert raw_body.count('i ++;')==1
  segment=raw_body[loop.end():raw_body.rfind('i ++;')]
  declaration=re.search(r'(?:^|[;{}])\s*(?!goto\b|return\b|else\b)(?:[A-Za-z_]\w*\s+)+(?:\*+\s*)?[A-Za-z_]\w*\s*(?=[=;,\[])',segment)
  assert declaration is None,('Declaration in loop compound; unsupported normalization',label,declaration[0]if declaration else None)
  rows=m.extract(printed);sel=[x for x in rows if x['function'] in TARGETS];assert len({x['function'] for x in sel})==len(sel);effective[label]={x['function']:re.sub(r'\s+',' ',x['body']).strip() for x in sel}
  paths=m.stable_dependencies(m.audit_sources(a.out/(label+'-audit.json'),cwd));paths=[share/str(p)[len('/FRAMAC_SHARE/'):]  if str(p).startswith('/FRAMAC_SHARE/') else p for p in paths];deps[label]={str(p):h(p) for p in paths}
 rule,normalized=check_bodies(body_tokens)
 save(a.out/'profile-body-audit.json',{'direct_prefix_calls':['swapInt16'],'body_tokens':body_tokens['imported'],'normalization':rule,'normalized_body_tokens':normalized,'body_token_sha256':{k:hashlib.sha256(v.encode()).hexdigest() for k,v in body_tokens['imported'].items()},'scope':'Selected original bodies match after the precisely checked redundant loop compound normalization; all other tokens exact. Measured little-endian qclass/qtype/srcPort conversions checked in all three actual bodies; no helper/provider replacement.'})
 assert set(effective['reference'])==set(TARGETS)
 assert effective['reference']==effective['imported'] and not effective['bare']
 def norm(d,v):return sorted(str(Path(p)).replace(str(a.out/v),'PRIVATE') for p in d)
 assert norm(deps['reference'],'reference')==norm(deps['bare'],'candidate')==norm(deps['imported'],'candidate')
 # Check full helper effective contracts too; only the four selected candidate interfaces differ in the bare view.
 allrows={x:{r['function']:re.sub(r'\s+',' ',r['body']).strip() for r in m.extract((a.out/(x+'.c')).read_text())} for x in ['reference','bare','imported']}
 assert allrows['reference']==allrows['imported']
 assert {k:v for k,v in allrows['bare'].items() if k not in TARGETS}=={k:v for k,v in allrows['reference'].items() if k not in TARGETS}
 save(a.out/'consumption.json',{'source_inputs':files,'changes':changes,'matched_effective_contracts':effective['imported'],'all_effective_interfaces':len(allrows['imported']),'unchanged_interfaces_equal':True,'candidate_functions':TARGETS,'frontend':flags(a.out/'candidate'),'sources':[str(a.out/'candidate/CycloneTCP'/u) for u in UNITS],'cwd':str(a.out/'candidate/CycloneTCP'),'sidecar':str(a.out/'contracts.acsl'),'sidecar_sha256':h(a.out/'contracts.acsl'),'dependencies':deps,'root':str(a.root),'view':str(a.out),'original':str(a.out/'reference/CycloneTCP'),'reviewed':False,'accepted':False,'certified':False})
 print(json.dumps({'interfaces':len(allrows['imported']),'units':len(UNITS),'scope':'One ParseQuestion candidate;23 actual units with unchanged helper interfaces; ordinary caller/general formatting closure remains open; no certificate'}))
if __name__=='__main__':main()
