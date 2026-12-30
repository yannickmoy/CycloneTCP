import pathlib,json,hashlib,argparse,re,sys
sys.dont_write_bytecode=True
from source_span import function_span
p=argparse.ArgumentParser();p.add_argument('--assets',required=True,type=pathlib.Path);p.add_argument('--phase',required=True,type=pathlib.Path);p.add_argument('--sdk',required=True,type=pathlib.Path);p.add_argument('--runtime',required=True,type=pathlib.Path);p.add_argument('--out',required=True,type=pathlib.Path);z=p.parse_args();A=z.assets.resolve();P=z.phase.resolve();S=z.sdk.resolve();O=z.out.resolve();O.mkdir();J=lambda p:json.loads(p.read_text());H=lambda p:hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest();T=z.runtime.resolve();assert J(T/'freeze.json')['unchanged'] and J(T/'status.json')['exit']==0;assert J(T/'inputs-before.json')==J(T/'inputs-after.json');runtime_inputs=J(T/'inputs-before.json');assert all(any(k.endswith('/'+plugin+'/core/'+name+'.cmxs') for k in runtime_inputs) for plugin,name in [('frama-c-wp','wp'),('frama-c-eva','eva'),('frama-c-from','from')]);cs=J(P/'commands.json');assert J(P/'status.json')['inputs_unchanged']and J(S/'status.json')['inputs_unchanged'];fail=[c for c in cs if c['exit']!=0 or c['timeout']];(O/'failures.json').write_text(json.dumps(fail,indent=2)+'\n');assert not fail,[(c['name'],c['exit'])for c in fail]
sys.path.insert(0,str(pathlib.Path.cwd()/'proof/frama-c/specs/tools'));import import_contracts as ic
M=J(A/'source-lineage.json');tok=ic.c_tokens;identities=[]
def body(s,f):
 l,h=function_span(s,f);return ''.join(s.splitlines(keepends=True)[l-1:h])
for rel,functions in M['selected'].items():
 tag=rel.replace('/','_')
 for view in ['original','candidate']:
  whole=P/(view+'-'+tag+'-whole-pp')/'command.log';unit=P/(view+'-'+tag+'-unit-pp')/'command.log'
  for f in functions:
   x=body(whole.read_text(),f);y=body(unit.read_text(),f);assert tok(x)==tok(y),(view,f);identities.append({'view':view,'function':f,'whole':str(whole),'unit':str(unit),'whole_sha256':H(whole),'unit_sha256':H(unit),'body_tokens_sha256':hashlib.sha256(json.dumps(tok(x)).encode()).hexdigest(),'tokens_equal':True,'raw_equal':x==y})
  if view=='candidate':
   orig=P/('original-'+tag+'-whole-pp')/'command.log'
   for f in functions:assert tok(body(orig.read_text(),f))==tok(body(whole.read_text(),f)),f
# Preserve native dependency paths and require every consumed file was captured.
import shlex
covered=set(J(S/'inputs-before.json'))|set(runtime_inputs)
deps={}
for view in ['original','candidate']:
 text=(P/(view+'-dependencies')/'command.log').read_text().replace('\\\n',' ')
 words=shlex.split(text);paths=sorted({str(pathlib.Path(x).resolve()) for x in words if not x.endswith(':') and pathlib.Path(x).is_file()})
 assert paths and all(x in covered for x in paths),[x for x in paths if x not in covered]
 deps[view]={x:H(x) for x in paths}
contracts={}
for f,c in M['contracts'].items():
 sites=[]
 for path in (A/'candidate').rglob('*'):
  if path.suffix not in ['.c','.h'] or '-unit'in path.name:continue
  s=path.read_text();m=re.search(r'(?m)^\w[^\n]*\b'+f+r'\s*\(',s)
  if not m:continue
  start=s.rfind('/*@',0,m.start());end=s.find('*/',start)+2;assert s[start:end]==c and not s[end:m.start()].strip();sites.append(str(path))
 assert len(sites)==2,(f,sites);parsed=(P/'candidate-parsed.c').read_text();lo,hi=function_span(parsed,f);pos=sum(map(len,parsed.splitlines(keepends=True)[:lo-1]));start=parsed.rfind('/*@',0,pos);text=parsed[start:pos];assert text.strip().endswith('*/'),f;contracts[f]={'source_sites':sites,'effective_contract':text,'parsed_sha256':H(P/'candidate-parsed.c')}
global_identity=[]
for view in ['original','candidate']:
 whole=(P/(view+'-core_ip.c-whole-pp')/'command.log').read_text();unit=(P/(view+'-core_ip.c-unit-pp')/'command.log').read_text()
 for name in ['IP_ADDR_ANY','IP_ADDR_UNSPECIFIED']:
  pattern=r'const IpAddr '+name+r'\s*=\s*\{0\};';x=re.findall(pattern,whole);y=re.findall(pattern,unit);assert len(x)==len(y)==1 and tok(x[0])==tok(y[0]);global_identity.append({'view':view,'name':name,'whole_literal':x[0],'unit_literal':y[0],'tokens_equal':True})
(O/'summary.json').write_text(json.dumps({'global_identities':global_identity,'body_identities':identities,'contracts':contracts,'dependencies':deps,'runtime_capture':str(T),'runtime_input_count':len(runtime_inputs),'commands':len(cs),'profile_sha256':H(P/'profile/command.log'),'reviewed':False,'accepted':False,'certified':False},indent=2)+'\n');print(len(identities),len(contracts))
