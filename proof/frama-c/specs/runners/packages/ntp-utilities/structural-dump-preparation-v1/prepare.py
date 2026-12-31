"""Original-body structural NTP logger candidate import; preserve all helper interfaces."""
from pathlib import Path
import argparse,hashlib,importlib.util,json,os,re,shlex,subprocess,sys
HERE=Path(__file__).resolve().parent
TARGETS=['ntpDumpNtsAeadExtension']
RETURNS={name:'void' for name in TARGETS}
UNITS=['ntp/ntp_debug.c', '../Common/os_port_none.c', '../Common/cpu_endian.c', '../Common/debug.c']
def h(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def save(p,x):
 p.parent.mkdir(parents=True,exist_ok=True)
 with p.open('x') as f:json.dump(x,f,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
def load(root):
 tools=root/'proof/frama-c/specs/tools';sys.path.insert(0,str(tools));spec=importlib.util.spec_from_file_location('checked_importer',tools/'import_contracts.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m

def check_bodies(body_tokens):
 assert body_tokens['reference']==body_tokens['bare']
 assert body_tokens['reference']==body_tokens['imported'],'Unsupported normalized body change: preserve diagnostics before any scoped correction'
 return {'rules':[]},body_tokens['imported']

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
 for rel,names in [('CycloneTCP/ntp/ntp_debug.c',TARGETS),('CycloneTCP/ntp/ntp_debug.h',TARGETS)]:
  old=(a.out/'reference'/rel).read_text();rows=m.extract(old);edits=[]
  for name in names:
   selected=[x for x in rows if x['function']==name]
   if name in TARGETS:assert len(selected)==1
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
  changes.append({'path':rel,'original_sha256':hashlib.sha256(old.encode()).hexdigest(),'edits':[{'start':x,'end':y,'function':n,'original_contract':o} for x,y,n,o in edits],'scope':'Only the structural logger C/H interface replaced in disposable views. Every other helper/interface/loop remains original.'})
 (a.out/'contracts.acsl').write_text(raw)
 def generated_inputs():
  paths=[a.out/'contracts.acsl',a.contract]
  paths += [x for variant in ['reference','candidate'] for x in (a.out/variant).rglob('*') if x.is_file() and x.suffix in ('.c','.h')]
  paths += [x for x in a.baseline.rglob('*.h') if x.is_file()]
  return {str(x):{'resolved':str(x.resolve()),'sha256':h(x)} for x in sorted(set(paths))}
 generated_before=generated_inputs();save(a.out/'generated-inputs-before.json',generated_before)
 try:
  old=shlex.split((a.baseline/'ntp__ntp_debug.c/parse-command.txt').read_text());frontend=old[1:old.index('ntp/ntp_debug.c')]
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
  native=shlex.split((a.baseline/'ntp__ntp_debug.c/native-command.txt').read_text());native_flags=[]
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
   forest=a.out/variant;cwd=forest/'CycloneTCP';argv=['frama-c',*flags(forest),*extra,*[str((cwd/u).resolve()) if u.startswith('../') else str(cwd/u) for u in UNITS],'-then','-print','-print-libc','-no-unicode','-audit-prepare',str(a.out/(label+'-audit.json')),'-ocode',str(a.out/(label+'.c'))];save(a.out/(label+'-argv.json'),{'argv':argv,'cwd':str(cwd)})
   with (a.out/(label+'.log')).open('xb') as f:
    try:r=subprocess.run(argv,cwd=cwd,stdout=f,stderr=subprocess.STDOUT,timeout=90);status={'returncode':r.returncode,'timeout':False}
    except subprocess.TimeoutExpired:status={'returncode':None,'timeout':True}
   save(a.out/(label+'-status.json'),status);assert status=={'returncode':0,'timeout':False},label
   printed=(a.out/(label+'.c')).read_text();body_tokens[label]={}
   for name in TARGETS:
    ret='void';matches=list(re.finditer(r'^'+ret+r'\s+'+name+r'\s*\([^;{}]*\)\s*\{',printed,re.M));assert len(matches)==1,(label,name)
    start=matches[0].end()-1;depth=0;end=None
    for token in m.TOKENS.finditer(printed,start):
     if token[0]=='{':depth+=1
     elif token[0]=='}':
      depth-=1
      if depth==0:end=token.end();break
    assert end is not None;body_tokens[label][name]=m.c_tokens(printed[start:end])
   rows=m.extract(printed);sel=[x for x in rows if x['function'] in TARGETS];assert len({x['function'] for x in sel})==len(sel);effective[label]={x['function']:re.sub(r'\s+',' ',x['body']).strip() for x in sel}
   paths=m.stable_dependencies(m.audit_sources(a.out/(label+'-audit.json'),cwd));paths=[share/str(p)[len('/FRAMAC_SHARE/'):]  if str(p).startswith('/FRAMAC_SHARE/') else p for p in paths];deps[label]={str(p):h(p) for p in paths}
  rule,normalized=check_bodies(body_tokens)
  save(a.out/'profile-body-audit.json',{'direct_prefix_calls':[],'body_tokens':body_tokens['imported'],'normalization':rule,'normalized_body_tokens':normalized,'body_token_sha256':{k:hashlib.sha256(v.encode()).hexdigest() for k,v in body_tokens['imported'].items()},'scope':'All selected normalized body tokens must match exactly. Original repaired guards and trace layout separately checked; no helper/provider replacement.'})
  assert set(effective['reference'])==set(TARGETS)
  assert effective['reference']==effective['imported'] and not effective['bare']
  def norm(d,v):return sorted(str(Path(p)).replace(str(a.out/v),'PRIVATE') for p in d)
  assert norm(deps['reference'],'reference')==norm(deps['bare'],'candidate')==norm(deps['imported'],'candidate')
  # Check full helper effective contracts too; only the selected candidate interface differ in the bare view.
  allrows={x:{r['function']:re.sub(r'\s+',' ',r['body']).strip() for r in m.extract((a.out/(x+'.c')).read_text())} for x in ['reference','bare','imported']}
  assert allrows['reference']==allrows['imported']
  assert {k:v for k,v in allrows['bare'].items() if k not in TARGETS}=={k:v for k,v in allrows['reference'].items() if k not in TARGETS}
  save(a.out/'consumption.json',{'source_inputs':files,'changes':changes,'matched_effective_contracts':effective['imported'],'comparison_effective_contracts':allrows['reference'],'all_effective_interfaces':len(allrows['imported']),'unchanged_interfaces_equal':True,'candidate_functions':TARGETS,'frontend':flags(a.out/'candidate'),'sources':[str(a.out/'candidate/CycloneTCP'/u) for u in UNITS],'cwd':str(a.out/'candidate/CycloneTCP'),'sidecar':str(a.out/'contracts.acsl'),'sidecar_sha256':h(a.out/'contracts.acsl'),'dependencies':deps,'root':str(a.root),'view':str(a.out),'original':str(a.out/'reference/CycloneTCP'),'reviewed':False,'accepted':False,'certified':False})
  print(json.dumps({'interfaces':len(allrows['imported']),'units':len(UNITS),'scope':'Structural logger candidate;4 actual units; ordinary Extension/Extensions/Packet caller bodies remain actual. Logging/packed/helper closure remains open; no cryptographic operation or claim.'}))
 finally:
  generated_after=generated_inputs();save(a.out/'generated-inputs-after.json',generated_after)
  save(a.out/'generated-freeze.json',{'unchanged':generated_before==generated_after,'count':len(generated_before),'scope':'Actual lexical generated C/H view paths, their resolved contents, sidecar and baseline-generated header inputs enumerated before any compiler/Frama command and after setup. Outer capture separately covers original project, task sources, runtime/models and baseline profile.'})
  assert generated_before==generated_after,'Generated setup inputs changed; preserve diagnostics'

if __name__=='__main__':main()
