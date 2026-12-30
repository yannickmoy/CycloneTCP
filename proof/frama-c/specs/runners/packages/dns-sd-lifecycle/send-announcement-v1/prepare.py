"""Selective original-body target interface import; preserve every helper interface."""
from pathlib import Path
import argparse,hashlib,importlib.util,json,os,re,shlex,subprocess,sys
HERE=Path(__file__).resolve().parent
TARGET='dnsSdResponderSendAnnouncement'
UNITS=['dns_sd/dns_sd_responder_misc.c','dns_sd/dns_sd_responder.c','mdns/mdns_common.c','core/net.c','core/net_misc.c','core/net_mem.c','core/ethernet.c','core/udp.c','core/ip.c','core/socket.c','core/socket_misc.c','ipv4/ipv4.c','ipv4/ipv4_misc.c','ipv4/ipv4_multicast.c','ipv6/ipv6.c','ipv6/ipv6_misc.c','ipv6/ipv6_multicast.c','dns/dns_common.c','dns/dns_debug.c','../Common/os_port_none.c','../Common/cpu_endian.c']
def h(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def save(p,x):
 p.parent.mkdir(parents=True,exist_ok=True)
 with p.open('x') as f:json.dump(x,f,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
def load(root):
 tools=root/'proof/frama-c/specs/tools';sys.path.insert(0,str(tools));spec=importlib.util.spec_from_file_location('checked_importer',tools/'import_contracts.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m

def main():
 p=argparse.ArgumentParser();p.add_argument('--root',type=Path,required=True);p.add_argument('--baseline',type=Path,required=True);p.add_argument('--contract',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();a.root=a.root.resolve();assert not a.out.exists() and 'specs' not in a.out.parts;a.out.mkdir(parents=True);m=load(a.root);share=Path(subprocess.check_output(['frama-c','-print-share-path'],text=True).strip());assert (share/'libc').is_dir();save(a.out/'share-path.json',{'argv':['frama-c','-print-share-path'],'path':str(share)})
 prefix='function '+TARGET+':\n  contract:\n';raw=a.contract.read_text();assert raw.startswith(prefix) and not re.search(r'^\s*#',raw,re.M);annotation='/*@\n'+raw[len(prefix):].rstrip()+'\n*/';files={};changes=[]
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
 for rel in ['CycloneTCP/dns_sd/dns_sd_responder_misc.c','CycloneTCP/dns_sd/dns_sd_responder_misc.h']:
  old=(a.out/'reference'/rel).read_text();rows=[x for x in m.extract(old) if x['function']==TARGET];assert len(rows)==1;row=rows[0];changes.append({'path':rel,'original_sha256':hashlib.sha256(old.encode()).hexdigest(),'original_contract':old[row['start']:row['end']]})
  for variant in ['reference','candidate']:
   replacement=annotation if variant=='reference' and rel.endswith('.c') else '\n'*old[row['start']:row['end']].count('\n');new=old[:row['start']]+replacement+old[row['end']:];assert m.c_tokens(old)==m.c_tokens(new);dst=a.out/variant/rel;dst.unlink();dst.write_text(new)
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
 effective={};deps={}
 for label,variant,extra in [('reference','reference',[]),('bare','candidate',[]),('imported','candidate',['-acsl-import-keep-unused-symbols','-acsl-import',str(a.out/'contracts.acsl')])]:
  forest=a.out/variant;cwd=forest/'CycloneTCP';argv=['frama-c',*flags(forest),*extra,*[str((cwd/u).resolve()) if u.startswith('../') else str(cwd/u) for u in UNITS],'-then','-print','-no-unicode','-audit-prepare',str(a.out/(label+'-audit.json')),'-ocode',str(a.out/(label+'.c'))];save(a.out/(label+'-argv.json'),{'argv':argv,'cwd':str(cwd)})
  with (a.out/(label+'.log')).open('xb') as f:
   try:r=subprocess.run(argv,cwd=cwd,stdout=f,stderr=subprocess.STDOUT,timeout=90);status={'returncode':r.returncode,'timeout':False}
   except subprocess.TimeoutExpired:status={'returncode':None,'timeout':True}
  save(a.out/(label+'-status.json'),status);assert status=={'returncode':0,'timeout':False},label
  rows=m.extract((a.out/(label+'.c')).read_text());sel=[x for x in rows if x['function']==TARGET];assert len(sel)<2;effective[label]={x['function']:re.sub(r'\s+',' ',x['body']).strip() for x in sel}
  paths=m.stable_dependencies(m.audit_sources(a.out/(label+'-audit.json'),cwd));paths=[share/str(p)[len('/FRAMAC_SHARE/'):]  if str(p).startswith('/FRAMAC_SHARE/') else p for p in paths];deps[label]={str(p):h(p) for p in paths}
 assert effective['reference']==effective['imported'] and not effective['bare']
 def norm(d,v):return sorted(str(Path(p)).replace(str(a.out/v),'PRIVATE') for p in d)
 assert norm(deps['reference'],'reference')==norm(deps['bare'],'candidate')==norm(deps['imported'],'candidate')
 # Check full helper effective contracts too; only the selected target differs in the bare view.
 allrows={x:{r['function']:re.sub(r'\s+',' ',r['body']).strip() for r in m.extract((a.out/(x+'.c')).read_text())} for x in ['reference','bare','imported']}
 assert allrows['reference']==allrows['imported']
 assert {k:v for k,v in allrows['bare'].items() if k!=TARGET}=={k:v for k,v in allrows['reference'].items() if k!=TARGET}
 save(a.out/'consumption.json',{'source_inputs':files,'changes':changes,'matched_effective_contracts':effective['imported'],'all_effective_interfaces':len(allrows['imported']),'helper_interfaces_equal':True,'frontend':flags(a.out/'candidate'),'sources':[str(a.out/'candidate/CycloneTCP'/u) for u in UNITS],'cwd':str(a.out/'candidate/CycloneTCP'),'sidecar':str(a.out/'contracts.acsl'),'sidecar_sha256':h(a.out/'contracts.acsl'),'dependencies':deps,'root':str(a.root),'original':str(a.out/'reference/CycloneTCP'),'reviewed':False,'accepted':False,'certified':False})
 print(json.dumps({'interfaces':len(allrows['imported']),'units':len(UNITS),'scope':'target candidate only; helpers unchanged; no certificate'}))
if __name__=='__main__':main()
