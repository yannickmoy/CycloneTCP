"""Direct consumer census in the actual normalized unit set; no proof inference."""
from pathlib import Path
import argparse,hashlib,json,re,sys
NAMES=['dnsSdResponderParseQuestion','swapInt16','swapInt32','mdnsCompareName','mdnsEncodeName','dnsEncodeName','mdnsCompareRecord','mdnsCheckDuplicateRecord','dnsSdResponderFormatServiceEnumPtrRecord','dnsSdResponderFormatPtrRecord','dnsSdResponderFormatSrvRecord','dnsSdResponderFormatTxtRecord','dnsSdResponderFormatNsecRecord']
def h(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
p=argparse.ArgumentParser();p.add_argument('--consumption',type=Path,required=True);p.add_argument('--printed',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();assert not a.out.exists();c=json.loads(a.consumption.read_text());root=Path(c['root']);sys.path.insert(0,str(root/'proof/frama-c/specs/tools'));import import_contracts as m
s=a.printed.read_text();masked=''.join((''.join('\n'if x=='\n'else' 'for x in t[0]))if t[0].startswith(('/*','//','"',"'"))else t[0]for t in m.TOKENS.finditer(s));assert len(masked)==len(s)
bodies=[];depth=0;last=0;start=None;name=None
for i,ch in enumerate(masked):
 if ch=='{':
  if depth==0:
   prefix=masked[last:i];match=re.search(r'\b(\w+)\s*\([^;{}]*\)\s*$',prefix)
   if match and not re.search(r'\btypedef\b|=',prefix):name=match[1];start=i
   else:name=None;start=None
  depth+=1
 elif ch=='}':
  depth-=1;assert depth>=0
  if depth==0:
   if start is not None:bodies.append((name,start,i+1))
   last=i+1
 elif ch==';'and depth==0:last=i+1
assert depth==0
calls=[];declarations=[]
for callee in NAMES:
 for match in re.finditer(r'\b'+callee+r'\s*\(',masked):
  containers=[(n,b,e)for n,b,e in bodies if b<match.start()<e]
  if containers:
   assert len(containers)==1;caller,b,e=containers[0];calls.append({'caller':caller,'callee':callee,'normalized_line':s[:match.start()].count('\n')+1,'normalized_offset':match.start()})
  else:
   pos=match.end()-1;level=0
   for end in range(pos,len(masked)):
    if masked[end]=='(':level+=1
    elif masked[end]==')':
     level-=1
     if level==0:break
   tail=masked[end+1:].lstrip();assert tail.startswith((';','{')),(callee,tail[:80]);declarations.append({'function':callee,'kind':'definition'if tail.startswith('{')else'declaration','normalized_line':s[:match.start()].count('\n')+1})
assert any(r['caller']=='mdnsResponderProcessQuery'and r['callee']=='dnsSdResponderParseQuestion'for r in calls)
actual_sources=set();unit_projection=[]
for n in c['sources']:
 source=Path(n)
 try:original=root.parent/source.relative_to(Path(c['cwd']).parent)
 except ValueError:original=source.resolve()
 assert original.is_file()and m.c_tokens(source.read_text())==m.c_tokens(original.read_text())
 actual_sources.add(original.resolve());unit_projection.append({'view':str(source),'view_sha256':h(source),'original':str(original),'original_sha256':h(original),'executable_tokens_equal':True})
catalog=json.loads((root/'proof/frama-c/specs/contracts/catalog.json').read_text());bindings={}
for caller in sorted({r['caller']for r in calls}):
 matches=[]
 for entry in catalog['entries']:
  source=root.parent/entry['repository']/entry['source']
  if source.suffix=='.c'and source.resolve()in actual_sources:
   for site in entry['contracts']:
    if site['function']==caller:
     assert h(source)==entry['source_sha256'];matches.append({'source':str(source),'source_sha256':h(source),'contract_site':site['id']if'id'in site else site['start']})
 bindings[caller]={'source_candidates':matches,'binding':'unique selected source contract site'if len(matches)==1 else'not uniquely bound; normalized identity only, no guessed original identity'}
result={'printed':str(a.printed),'printed_sha256':h(a.printed),'consumption':str(a.consumption),'consumption_sha256':h(a.consumption),'functions':NAMES,'unit_projection':unit_projection,'direct_calls':calls,'declarations':declarations,'caller_source_binding':bindings,'scope':'Census is restricted to actual printed unit closure. No all-profile/all-repository completeness or indirect-callback call graph claim. Only the primary contract is changed; unchanged helper consumers are an audit census, not newly accepted contracts. Primary affected-consumer metadata is supplemented here, not rewritten. Dead/unreachable rows do not prove these callers. Central publication/invalidation remains coordinator-owned.','reviewed':False,'accepted':False,'certified':False};a.out.parent.mkdir(parents=True,exist_ok=True);a.out.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps({'calls':len(calls),'callers':len(bindings),'unresolved_bindings':sum(len(x['source_candidates'])!=1 for x in bindings.values())}))
