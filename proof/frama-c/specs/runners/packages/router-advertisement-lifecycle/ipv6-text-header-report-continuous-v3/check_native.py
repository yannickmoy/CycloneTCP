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
 n=e/'native1';identity=json.loads((n/'native-identity.json').read_text());assert len(identity['definitions'])==10 and len(identity['selection'])==3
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
 assert count==10
 observations=[]
 header_output=b'  Version = 6\r\n  Traffic Class = 171\r\n  Flow Label = 0xC1234\r\n  Payload Length = 258\r\n  Next Header = 17\r\n  Hop Limit = 64\r\n  Src Addr = 2001:db8::1\r\n  Dest Addr = ::1\r\n'

 capture=json.loads((e/'native1-full/inputs-before.json').read_text())
 for label in ['original','candidate']:
  for mode,stdout,stderr in [('matrix',b'MATRIX formatter=18\n',b''),('readonly',b'READONLY formatter=1\n',b''),('header',b'HEADER primary=1\n',header_output),('error',b'ERROR primary=1 observed_stdio_error=1\n',b'')]:
   d=n/(label+'-'+mode);assert json.loads((d/'status.json').read_text())=={'exit':0};assert (d/'stdout.log').read_bytes()==stdout and (d/'stderr.log').read_bytes()==stderr;observations.append({'name':d.name,'stdout':stdout.decode(),'stdout_sha256':sha(d/'stdout.log'),'stderr_sha256':sha(d/'stderr.log')})
  for mode,marker in [('false-text','FALSE_TEXT'),('false-header','FALSE_HEADER')]:
   d=n/(label+'-'+mode);assert json.loads((d/'status.json').read_text())=={'exit':-6};assert marker in (d/'stderr.log').read_text();observations.append({'name':d.name,'marker':marker,'stderr_sha256':sha(d/'stderr.log')})
  runtime=json.loads((n/(label+'-native-runtime.json')).read_text());assert sha(n/(label+'-native'))==runtime['binary_sha256']
  for item in runtime['dependencies']:assert capture[item['path']]==item['sha256']==sha(item['path'])
 stages=json.loads((n/'stages.json').read_text());expected_names={label+'-'+part+source.replace('/','_') for label in ['original','candidate'] for source in identity['selection'] for part in ['pp-','deps-','whole-strict-','selected-strict-','compile-']} | {label+'-'+part for label in ['original','candidate'] for part in ['fixture-deps','build','binary-ldd','matrix','readonly','header','error','false-text','false-header']}
 assert len(stages)==48 and {s['name'] for s in stages}==expected_names
 for stage in stages:
  expected_exit=-6 if stage['name'].endswith(('false-text','false-header')) else 0
  assert stage['exit']==expected_exit and json.loads((n/stage['name']/'status.json').read_text())=={'exit':expected_exit},stage
 result={'reviewed':False,'accepted':False,'certified':False,'reconstructed_definitions':count,'unique_selected_definitions':5,'source_prefixes':3,'original_candidate_full_PP_tokens_equal':True,'native_commands':len(stages),'primary_calls_per_view':21,'formatter_calls_per_view':19,'header_calls_per_view':2,'nested_formatter_source_calls_per_view':4,'nested_count_qualification':'Four is inferred from two positive header calls and source, not dynamic coverage instrumentation.','aborts_per_view':2,'observations':observations,'qualifications':['Native real sprintf/fprintf/stdio/noRTOS/endian16 bodies; no formatter/logger replacement. Endian32 is independent formal structural support only, not selected in native units.','Finite GCC/Linux/UBSan observations with initialized reached fields and readonly storage; no universal alias/padding/effective-type or physical I/O termination theorem.','Three extracted source prefixes and five selected bodies are linkage inventory, not universal execution coverage.','Six whole-TU strict and six selected-definition strict checks retain only unused-parameter warning exception.','Fresh source checker admits exact whole-source byte equality and retains candidate guard/directive/PP identity checks; no historical native result transfer.','Actual header calls formatter; no ordinary IPv6 processing caller executed. Explicit/static output and known-string observations are finite, not a universal exact formatting theorem.']}
 (a.out/'native.json').write_text(json.dumps(result,indent=2)+'\n');os.sync();print('Native audit passed')
if __name__=='__main__':main()
