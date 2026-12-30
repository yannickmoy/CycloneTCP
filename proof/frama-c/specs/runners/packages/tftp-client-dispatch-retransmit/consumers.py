"""Read-only lexical consumer superset with exact target definition bindings."""
from pathlib import Path
import re,json,hashlib,argparse,sys
p=argparse.ArgumentParser();p.add_argument('--tools',type=Path,required=True);p.add_argument('--contracts',type=Path,required=True);p.add_argument('--out',type=Path,required=True);z=p.parse_args();R=Path.cwd();O=z.out.resolve();O.mkdir();H=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();names=sorted(p.name.removesuffix('.acsl.in')for p in z.contracts.glob('*.acsl.in'));calls={n:[]for n in names};sources={}
mask=lambda s:re.sub(r'/\*[\s\S]*?\*/|//[^\n]*|"(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\'',lambda m:''.join('\n'if c=='\n'else' 'for c in m[0]),s)
for path in sorted(R.rglob('*.c')):
 rel=path.relative_to(R)
 if rel.parts[0]in ['proof','fixes','.git']or any(p.startswith('out-')for p in rel.parts):continue
 text=path.read_bytes().decode('latin-1');m=mask(text)
 if not any(re.search(r'\b'+n+r'\s*\(',m)for n in names):continue
 sources[str(path)]=H(path)
 for n in names:
  for hit in re.finditer(r'\b'+n+r'\s*\(',m):
   line=m.count('\n',0,hit.start())+1;calls[n].append({'path':str(path),'sha256':H(path),'line':line,'literal':text.split('\n')[line-1],'classification':'Lexical reference including own definition and inactive branches; not resolved semantic caller proof.'})
sys.path.insert(0,str(z.tools.resolve()));from source_span import function_span
bound={}
for target,rel in [('tftpClientProcessPacket','tftp/tftp_client_misc.c'),('tftpClientRetransmitPacket','tftp/tftp_client_misc.c')]:
 source=R/rel;text=source.read_text();span=function_span(text,target);defs=[x for x in calls[target]if x['path']==str(source)and span[0]<=x['line']<=span[1]];assert len(defs)==1
 others=[x for x in calls[target]if x not in defs];bound[target]={'definition':defs[0],'span':span,'ordinary_internal_references':others,'qualification':'Lexical production references, not proof closure or dynamic call coverage.'}
result={'names':names,'references':calls,'source_hashes':sources,'exact_target_bindings':bound,'templates':{p.name:{'sha256':H(p),'path':str(p.resolve()),'status':'candidate','reviewed':False,'accepted':False,'certified':False}for p in sorted(z.contracts.glob('*.acsl.in'))},'gap':'Lane-local publication is not shared canonical integration. Root owns version publication and profile-specific reverse-dependency invalidation. All source references retained as lexical superset; helper closure not inherited.','reviewed':False,'accepted':False,'certified':False};(O/'consumers.json').write_text(json.dumps(result,indent=2)+'\n');print({n:len(v)for n,v in calls.items()})
