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
  for mode,stdout in [('early',b'EARLY target=16\n'),('skip',b'SKIP target=66\n'),('options',b'OPTIONS target=48\n'),('partial',b'PARTIAL outside_primary=4 initialized_reached_only=2 first_descriptor_early_break=2\n'),('broader',b'BROADER target=4 outside=3 admitted_descriptor_alias=1\n'),('helpers',b'HELPERS direct=23\n')]:
   d=n/(label+'-'+mode);assert json.loads((d/'status.json').read_text())=={'exit':0};assert (d/'stdout.log').read_bytes()==stdout and (d/'stderr.log').read_bytes()==b'';observations.append({'name':d.name,'stdout':stdout.decode(),'stdout_sha256':sha(d/'stdout.log'),'stderr_sha256':sha(d/'stderr.log')})
  for mode,marker in [('false-skip','FALSE_SKIP'),('false-options','FALSE_OPTIONS'),('false-at','FALSE_AT'),('false-length','FALSE_LENGTH'),('direct-backend','EXCLUDED_ICMP_BACKEND'),('reached-all','EXCLUDED_ICMP_BACKEND'),('reached-unicast','EXCLUDED_ICMP_BACKEND')]:
   d=n/(label+'-'+mode);assert json.loads((d/'status.json').read_text())=={'exit':-6};assert marker in (d/'stderr.log').read_text();observations.append({'name':d.name,'marker':marker,'stderr_sha256':sha(d/'stderr.log')})
  runtime=json.loads((n/(label+'-native-runtime.json')).read_text());assert sha(n/(label+'-native'))==runtime['binary_sha256']
  for item in runtime['dependencies']:assert capture[item['path']]==item['sha256']==sha(item['path'])
 stages=json.loads((n/'stages.json').read_text());expected_names={label+'-'+part+source.replace('/','_') for label in ['original','candidate'] for source in identity['selection'] for part in ['pp-','deps-','whole-strict-','selected-strict-','compile-']} | {label+'-'+part for label in ['original','candidate'] for part in ['fixture-deps','build','binary-ldd','early','skip','options','partial','broader','helpers','false-skip','false-options','false-at','false-length','direct-backend','reached-all','reached-unicast']}
 assert len(stages)==62 and {s['name'] for s in stages}==expected_names
 whole=[]
 for stage in stages:
  status=json.loads((n/stage['name']/'status.json').read_text());assert status=={'exit':stage['exit']}
  if '-whole-strict-' in stage['name']:
   assert isinstance(stage['exit'],int);whole.append(stage|{'stderr_sha256':sha(n/stage['name']/'stderr.log')});continue
  expected_exit=-6 if stage['name'].endswith(('false-skip','false-options','false-at','false-length','direct-backend','reached-all','reached-unicast')) else 0
  assert stage['exit']==expected_exit,stage
 result={'reviewed':False,'accepted':False,'certified':False,'reconstructed_definitions':count,'unique_selected_definitions':5,'source_prefixes':3,'original_candidate_full_PP_tokens_equal':True,'native_commands':len(stages),'primary_calls_per_view':138,'restricted_primary_calls_per_view':131,'outside_candidate_primary_calls_per_view':7,'helper_calls_per_view':23,'aborts_per_view':7,'whole_TU_strict':whole,'observations':observations,'qualifications':['Actual Skip/Options, At/GetLength and endian16 bodies; real ICMP service excluded by direct/reached abort-only boundary.','Finite GCC/Linux/little-endian UBSan observations, no universal effective-type/provenance or whole API proof.','Restricted130 empty/skip/options plus1 admitted descriptor-alias call, separate from7 outside-primary calls: reached-only initialization2, UINT_MAX first-error2, segmented2, output-overlap1.','23 direct helpers are finite cases, not general helper closure. Four false-post aborts and three ICMP backend aborts stay separate from formal control efficacy.','Five selected definitions/three prefixes are linkage inventory, not universal execution coverage; nested calls not dynamically counted.','Whole-TU strict statuses independent; selected definitions require strict compilation.']}
 (a.out/'native.json').write_text(json.dumps(result,indent=2)+'\n');os.sync();print('Native audit passed')
if __name__=='__main__':main()
