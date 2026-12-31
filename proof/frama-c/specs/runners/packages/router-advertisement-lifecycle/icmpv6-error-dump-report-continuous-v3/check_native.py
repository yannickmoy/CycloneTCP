"""Independently reconstruct selected definitions and verify finite native outputs."""
from pathlib import Path
import argparse,json,hashlib,sys,re,os
from raw_reader import sha
pattern=r'(?m)^[A-Za-z_][^\n;{}]*\bNAME\s*\([^;{}]*\)\s*\{'
def region(text,fn):
 matches=list(re.finditer(pattern.replace('NAME',re.escape(fn)),text));assert len(matches)==1,(fn,len(matches));m=matches[0];brace=m.end()-1;depth=0
 for token in re.finditer(r'"(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\'|/\*[\s\S]*?\*/|//[^\n]*|[{}]',text[brace:]):
  if token.group()=='{':depth+=1
  elif token.group()=='}':
   depth-=1
   if depth==0:return m.start(),brace+token.end(),text[m.start():brace+token.end()]
 raise AssertionError(fn)
def main():
 p=argparse.ArgumentParser();p.add_argument('--evidence',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();a.out.mkdir();e=a.evidence.resolve();root=Path.cwd();sys.path.insert(0,str(root/'proof/frama-c'));import verify
 n=e/'native1';identity=json.loads((n/'native-identity.json').read_text());assert len(identity['definitions'])==12 and len(identity['selection'])==3
 count=0
 for source,names in identity['selection'].items():
  texts={}
  for label in ['original','candidate']:
   pp=(n/(label+'-pp-'+source.replace('/','_'))/'stdout.log').read_text();texts[label]=pp;original=(root.parent/source).read_text();first=re.search(r'(?m)^[A-Za-z_][A-Za-z_0-9 *]*\b([A-Za-z_][A-Za-z_0-9]*)\s*\([^;{}]*\)\s*\{',original);assert first;prefix_end=region(pp,first.group(1))[0];pieces=[]
   for name in names:
    start,end,body=region(pp,name);row=identity['definitions'][label+'/'+name];assert row['source']==source and row['full_preprocessing_sha256']==hashlib.sha256(pp.encode()).hexdigest();assert row['definition_sha256']==hashlib.sha256(body.encode()).hexdigest();assert row['definition_tokens_sha256']==hashlib.sha256(json.dumps(verify.tokens(body)).encode()).hexdigest();assert row['prefix_sha256']==hashlib.sha256(pp[:prefix_end].encode()).hexdigest();pieces.append((start,body));count+=1
   unit=n/(label+'-'+source.replace('/','_')+'.i');assert unit.read_text()==pp[:prefix_end]+'\n'+'\n'.join(x[1] for x in sorted(pieces))+'\n'
   for suffix in ['whole-strict-','selected-strict-','compile-']:assert json.loads((n/(label+'-'+suffix+source.replace('/','_'))/'status.json').read_text())=={'exit':0}
  assert verify.tokens(texts['original'])==verify.tokens(texts['candidate'])
 assert count==12
 observations=[]
 def expected(k,echo):
  lines=['  Type = %u'%((2+k if echo else 1+k)&255),'  Code = %u'%((k if echo else 7+k)&255),'  Checksum = 0x%04X'%((0xABCD+k if echo else 0x1234+k)&65535)]
  if echo:lines+=['  MTU = %u'%((0x01020304+k)&0xffffffff)]
  return ('\r\n'.join(lines)+'\r\n').encode()
 capture=json.loads((e/'native1-full/inputs-before.json').read_text())
 for label in ['original','candidate']:
  for mode,stdout,stderr in [('matrix',b'MATRIX primary=14\n',b''.join(expected(k,False)+expected(k,True) for k in [0,1,7,127,255,256,65535])),('readonly',b'READONLY primary=2\n',expected(0,False)+expected(0,True)),('error',b'ERROR primary=2 observed_stdio_error=1\n',b'')]:
   d=n/(label+'-'+mode);assert json.loads((d/'status.json').read_text())=={'exit':0};assert (d/'stdout.log').read_bytes()==stdout and (d/'stderr.log').read_bytes()==stderr;observations.append({'name':d.name,'stdout':stdout.decode(),'stdout_sha256':sha(d/'stdout.log'),'stderr_sha256':sha(d/'stderr.log')})
  for mode,marker in [('false-dest','FALSE_DEST'),('false-big','FALSE_BIG')]:
   d=n/(label+'-'+mode);assert json.loads((d/'status.json').read_text())=={'exit':-6};assert marker in (d/'stderr.log').read_text();observations.append({'name':d.name,'marker':marker,'stderr_sha256':sha(d/'stderr.log')})
  runtime=json.loads((n/(label+'-native-runtime.json')).read_text());assert sha(n/(label+'-native'))==runtime['binary_sha256']
  for item in runtime['dependencies']:assert capture[item['path']]==item['sha256']==sha(item['path'])
 stages=json.loads((n/'stages.json').read_text());expected_names={label+'-'+part+source.replace('/','_') for label in ['original','candidate'] for source in identity['selection'] for part in ['pp-','deps-','whole-strict-','selected-strict-','compile-']} | {label+'-'+part for label in ['original','candidate'] for part in ['fixture-deps','build','binary-ldd','matrix','readonly','error','false-dest','false-big']}
 assert len(stages)==46 and {s['name'] for s in stages}==expected_names
 for stage in stages:
  expected_exit=-6 if stage['name'].endswith(('false-dest','false-big')) else 0
  assert stage['exit']==expected_exit and json.loads((n/stage['name']/'status.json').read_text())=={'exit':expected_exit},stage
 result={'reviewed':False,'accepted':False,'certified':False,'reconstructed_definitions':count,'unique_selected_definitions':6,'source_prefixes':3,'original_candidate_full_PP_tokens_equal':True,'native_commands':len(stages),'primary_calls_per_view':18,'aborts_per_view':2,'observations':observations,'qualifications':['Native real fprintf/stdio/noRTOS/endian bodies; no logger replacement.','Finite GCC/Linux/UBSan observations with initialized reached fields and readonly storage; no universal alias/padding/effective-type or physical I/O termination theorem.','Three extracted source prefixes and six selected bodies are linkage inventory, not universal execution coverage.','Six whole-TU strict and six selected-definition strict checks retain only unused-parameter warning exception.','Fresh source checker admits exact whole-source byte equality and retains candidate guard/directive/PP identity checks; no historical native result transfer.','No ordinary ICMPv6 processing caller executed.']}
 (a.out/'native.json').write_text(json.dumps(result,indent=2)+'\n');os.sync();print('Native audit passed')
if __name__=='__main__':main()
