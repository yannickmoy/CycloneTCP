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
   for suffix in ['selected-strict-','compile-']:assert json.loads((n/(label+'-'+suffix+source.replace('/','_'))/'status.json').read_text())=={'exit':0}
  assert verify.tokens(texts['original'])==verify.tokens(texts['candidate'])
 assert count==10
 observations=[]
 capture=json.loads((e/'native1-full/inputs-before.json').read_text())
 for label in ['original','candidate']:
  for mode,stdout in [('early',b'EARLY target=16\n'),('matrix',b'MATRIX target=150\n'),('partial',b'PARTIAL target=2 first_only_count=UINT_MAX unwritten_payload=1\n'),('broader',b'BROADER target=12 later_chunk=6 alias_offset=2 alias_payload=2 logical_short=2\n'),('helpers',b'HELPERS direct=69\n')]:
   d=n/(label+'-'+mode);assert json.loads((d/'status.json').read_text())=={'exit':0};assert (d/'stdout.log').read_bytes()==stdout and (d/'stderr.log').read_bytes()==b'';observations.append({'name':d.name,'stdout':stdout.decode(),'stdout_sha256':sha(d/'stdout.log'),'stderr_sha256':sha(d/'stderr.log')})
  for mode,marker in [('false-hop','FALSE_HOP'),('false-fragment','FALSE_FRAGMENT'),('false-at','FALSE_AT')]:
   d=n/(label+'-'+mode);assert json.loads((d/'status.json').read_text())=={'exit':-6};assert marker in (d/'stderr.log').read_text();observations.append({'name':d.name,'marker':marker,'stderr_sha256':sha(d/'stderr.log')})
  runtime=json.loads((n/(label+'-native-runtime.json')).read_text());assert sha(n/(label+'-native'))==runtime['binary_sha256']
  for item in runtime['dependencies']:assert capture[item['path']]==item['sha256']==sha(item['path'])
 stages=json.loads((n/'stages.json').read_text());expected_names={label+'-'+part+source.replace('/','_') for label in ['original','candidate'] for source in identity['selection'] for part in ['pp-','deps-','whole-strict-','selected-strict-','compile-']} | {label+'-'+part for label in ['original','candidate'] for part in ['fixture-deps','build','binary-ldd','early','matrix','partial','broader','helpers','false-hop','false-fragment','false-at']}
 assert len(stages)==52 and {s['name'] for s in stages}==expected_names
 whole=[]
 for stage in stages:
  status=json.loads((n/stage['name']/'status.json').read_text());assert status=={'exit':stage['exit']}
  if '-whole-strict-' in stage['name']:
   assert isinstance(stage['exit'],int);whole.append(stage|{'stderr_sha256':sha(n/stage['name']/'stderr.log')});continue
  expected_exit=-6 if stage['name'].endswith(('false-hop','false-fragment','false-at')) else 0
  assert stage['exit']==expected_exit,stage
 result={'reviewed':False,'accepted':False,'certified':False,'reconstructed_definitions':count,'unique_selected_definitions':5,'source_prefixes':3,'original_candidate_full_PP_tokens_equal':True,'native_commands':len(stages),'primary_calls_per_view':180,'restricted_primary_calls_per_view':168,'outside_candidate_primary_calls_per_view':12,'helper_calls_per_view':69,'aborts_per_view':3,'whole_TU_strict':whole,'observations':observations,'qualifications':['Actual two formatter, At and endian16/32 definitions; no successful buffer provider or initialization bridge.','Native finite GCC/Linux/little-endian UBSan observations, not universal effective-type/provenance or whole API proof.','Restricted early16, first-chunk150 and partial2 cases per view remain separate from twelve broader target and69 direct helper observations.','Broader twelve: later-chunk6, offset/payload aliases4, logical-short physical-ample2. No ordinary public/network caller execution; logical-short is not claimed to satisfy production logical-offset invariants.','Five selected definitions/three original prefixes are linkage inventory, not universal execution coverage; nested calls not dynamically counted.','Whole-TU strict statuses are recorded independently; selected definitions must pass strict compilation with only unused-parameter warning exception.']}
 (a.out/'native.json').write_text(json.dumps(result,indent=2)+'\n');os.sync();print('Native audit passed')
if __name__=='__main__':main()
