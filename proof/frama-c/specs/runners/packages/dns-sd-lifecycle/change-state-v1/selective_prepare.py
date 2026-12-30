#!/usr/bin/env python3
"""Import only four explicit, nonconditional interfaces into checked original bodies.

Other project/library contracts and every body annotation remain untouched.
This deliberately avoids the unsupported all-catalog spelling conversion.
"""
from pathlib import Path
import argparse,hashlib,importlib.util,json,os,re,shlex,subprocess,sys
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE/'upstream'))
import import_contracts as m

def h(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def save(p,x):
 with p.open('x') as f:json.dump(x,f,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
def command(argv,out,cwd):
 save(out.with_suffix('.argv.json'),{'argv':argv,'cwd':str(cwd)})
 with out.open('xb') as f:
  try:r=subprocess.run(argv,stdout=f,stderr=subprocess.STDOUT,cwd=cwd,timeout=90);status={'returncode':r.returncode,'timeout':False}
  except subprocess.TimeoutExpired:status={'returncode':None,'timeout':True}
 save(out.with_suffix('.status.json'),status)
 if status!={'returncode':0,'timeout':False}:raise ValueError('Parse diagnostic failed: '+str(out))
def main():
 p=argparse.ArgumentParser();p.add_argument('--prepared',type=Path,required=True);p.add_argument('--interfaces',type=Path,required=True);p.add_argument('--map',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();assert not a.out.exists() and 'specs' not in a.out.parts;a.out.mkdir(parents=True)
 info=json.loads((a.prepared/'preparation.json').read_text());root=Path(info['project_root']);view=a.out/'source-view';view.mkdir();files={}
 for src in sorted((a.prepared/'project').rglob('*')):
  if src.is_file():
   rel=src.relative_to(a.prepared/'project');dst=view/rel;dst.parent.mkdir(parents=True,exist_ok=True);dst.symlink_to(src.resolve());files[str(rel)]=h(src)
 interfaces=json.loads(a.interfaces.read_text())['interfaces'];names={x['function'] for x in interfaces};assert len(names)==len(interfaces)==4
 concrete=[];changes=[]
 for row in interfaces:
  raw=(a.interfaces.parent/row['template']).read_text();prefix='function '+row['function']+':\n  contract:\n';assert raw.startswith(prefix) and raw.count('function ')==1 and not re.search(r'^\s*#',raw,re.M)
  concrete.append(raw)
  for rel,action in row['sites'].items():
   path=view/rel;before=path.read_text();found=[x for x in m.extract(before) if x['function']==row['function']];assert len(found)==(1 if action=='replace' else 0),(rel,row['function'])
   if found:
    x=found[0];expected='/*@\n'+raw[len(prefix):].rstrip()+'\n*/';assert before[x['start']:x['end']]==expected
    after=before[:x['start']]+'\n'*before[x['start']:x['end']].count('\n')+before[x['end']:];assert m.c_tokens(before)==m.c_tokens(after)
    path.unlink();path.write_text(after);changes.append({'path':rel,'function':row['function'],'before_sha256':hashlib.sha256(before.encode()).hexdigest(),'after_sha256':h(path)})
 (a.out/'contracts.acsl').write_text('\n'.join(concrete));plan=json.loads(a.map.read_text());old=plan['argv'];base=Path(old[old.index('--baseline-root')+1]);frontend=[x.split('=',1)[1] for x in old if x.startswith('--frontend-arg=') and x!='--frontend-arg=-no-variadic-translation']
 def map_path(value,forest):
  path=Path(value) if Path(value).is_absolute() else base/value
  if not Path(value).is_absolute() and not path.exists():return value
  if '/proof/frama-c/models/' in str(path):return str(path)
  try:return str(forest/path.relative_to(base.parent))
  except ValueError:return value
 def flags(forest):
  output=[]
  for flag in frontend:
   if not flag.startswith('-cpp-extra-args='):output.append(flag);continue
   words=shlex.split(flag.split('=',1)[1]);new=[];following=False
   for word in words:
    if following:new.append(map_path(word,forest));following=False
    elif word in ('-include','-imacros','-I','-iquote','-isystem','-idirafter'):new.append(word);following=True
    elif word.startswith('-I'):new.append('-I'+map_path(word[2:],forest))
    else:new.append(word)
   assert not following;output.append('-cpp-extra-args='+shlex.join(new))
  return output
 units=['CycloneTCP/dns_sd/dns_sd_responder_misc.c','CycloneTCP/core/net.c','Common/os_port_none.c'];source0=[str(a.prepared/'project'/x) for x in units];source1=[str(view/x) for x in units]
 for label,forest,sources,extra in [('reference',a.prepared/'project',source0,[]),('bare',view,source1,[]),('imported',view,source1,['-acsl-import-keep-unused-symbols','-acsl-import',str(a.out/'contracts.acsl')])]:
  argv=['frama-c',*flags(forest),*extra,*sources,'-then','-print','-no-unicode','-audit-prepare',str(a.out/(label+'-audit.json')),'-ocode',str(a.out/(label+'.c'))]
  command(argv,a.out/(label+'.log'),forest/'CycloneTCP')
 def selected(label):
  rows=[r for r in m.extract((a.out/(label+'.c')).read_text()) if r['function'] in names];assert len({r['function'] for r in rows})==len(rows)
  return {r['function']:re.sub(r'\s+',' ',r['body']).strip() for r in rows}
 reference=selected('reference');bare=selected('bare');actual=selected('imported');assert set(reference)==names;assert not bare;assert actual==reference,{'reference':reference,'actual':actual}
 # Source closure is compared after rebasing only this run's private forest.
 def deps(label,forest):
  paths=m.stable_dependencies(m.audit_sources(a.out/(label+'-audit.json'),forest/'CycloneTCP'));out=[]
  for path in paths:
   try:out.append('PRIVATE/'+str(path.relative_to(forest)))
   except ValueError:out.append(str(path))
  return sorted(out)
 assert deps('reference',a.prepared/'project')==deps('bare',view)==deps('imported',view)
 assert files=={str(p.relative_to(a.prepared/'project')):h(p) for p in (a.prepared/'project').rglob('*') if p.is_file()}
 save(a.out/'consumption.json',{'imported_functions':sorted(names),'matched_effective_contracts':actual,'changes':changes,'source_inputs':files,'other_interfaces':'unchanged; no all-catalog stripping/import','body_mode':'original C; original libc/model paths; default variadic translation retained','frontend':flags(view),'sources':source1,'cwd':str(view/'CycloneTCP'),'sidecar':str(a.out/'contracts.acsl'),'sidecar_sha256':h(a.out/'contracts.acsl'),'dependency_paths':deps('imported',view),'reviewed':False,'accepted':False,'certified':False})
 print(json.dumps({'interfaces':len(names),'sources':len(files),'consumption':'passed'}))
if __name__=='__main__':main()
