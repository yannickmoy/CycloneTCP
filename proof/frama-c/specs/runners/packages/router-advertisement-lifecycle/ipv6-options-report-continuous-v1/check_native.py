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
 n=e/'native1';identity=json.loads((n/'native-identity.json').read_text());assert len(identity['definitions'])==14 and len(identity['selection'])==4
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
 assert count==14
 observations=[]
 capture=json.loads((e/'native1-full/inputs-before.json').read_text())
 for label in ['original','candidate']:
  traces=b'  Hop-by-Hop Options header\r\n  Destination Options header\r\n'
  for mode,stdout in [('early',b'EARLY target=26\n'),('capacity',b'CAPACITY target=72 initialized_hdrExtLen_only=72\n'),('active',traces*8+b'ACTIVE outside_candidate=16\n'),('aliases',traces+b'ALIASES outside_candidate=2 shared_output_pointer=2\n'),('helpers',b'HELPERS direct=18\n')]:
   d=n/(label+'-'+mode);assert json.loads((d/'status.json').read_text())=={'exit':0};assert (d/'stdout.log').read_bytes()==stdout and (d/'stderr.log').read_bytes()==b'';observations.append({'name':d.name,'stdout':stdout.decode(),'stdout_sha256':sha(d/'stdout.log'),'stderr_sha256':sha(d/'stderr.log')})
  for mode,marker in [('false-hop','FALSE_HEADER_RETURN'),('false-dest','FALSE_HEADER_RETURN'),('false-at','FALSE_AT_RETURN'),('direct-backend','EXCLUDED_ICMP_BACKEND'),('wrong-position','EXCLUDED_ICMP_BACKEND'),('option-action','EXCLUDED_ICMP_BACKEND')]:
   d=n/(label+'-'+mode);assert json.loads((d/'status.json').read_text())=={'exit':-6};assert marker in (d/'stderr.log').read_text();observations.append({'name':d.name,'marker':marker,'stderr_sha256':sha(d/'stderr.log')})
  runtime=json.loads((n/(label+'-native-runtime.json')).read_text());assert sha(n/(label+'-native'))==runtime['binary_sha256']
  for item in runtime['dependencies']:assert capture[item['path']]==item['sha256']==sha(item['path'])
 stages=json.loads((n/'stages.json').read_text());expected_names={label+'-'+part+source.replace('/','_') for label in ['original','candidate'] for source in identity['selection'] for part in ['pp-','deps-','whole-strict-','selected-strict-','compile-']} | {label+'-'+part for label in ['original','candidate'] for part in ['fixture-deps','build','binary-ldd','early','capacity','active','aliases','helpers','false-hop','false-dest','false-at','direct-backend','wrong-position','option-action']}
 assert len(stages)==68 and {s['name'] for s in stages}==expected_names
 whole=[]
 for stage in stages:
  status=json.loads((n/stage['name']/'status.json').read_text());assert status=={'exit':stage['exit']}
  if '-whole-strict-' in stage['name']:
   assert isinstance(stage['exit'],int);whole.append(stage|{'stderr_sha256':sha(n/stage['name']/'stderr.log')});continue
  expected_exit=-6 if stage['name'].endswith(('false-hop','false-dest','false-at','direct-backend','wrong-position','option-action')) else 0
  assert stage['exit']==expected_exit,stage
 raw_binding=json.loads((n/'production-frontend-binding.json').read_text());snapshot=json.loads((root.parent/'SOURCE_SNAPSHOT.json').read_text());raw_root=Path(snapshot['raw_snapshot']).parent
 for source,row in raw_binding.items():
  assert source in identity['selection'] and sha(raw_root/source)==row['raw_sha256'] and sha(root.parent/source)==row['frontend_sha256']
  assert verify.tokens((raw_root/source).read_text())==verify.tokens((root.parent/source).read_text())
 result={'reviewed':False,'accepted':False,'certified':False,'reconstructed_definitions':count,'unique_selected_definitions':7,'source_prefixes':4,'original_candidate_full_PP_tokens_equal':True,'native_commands':len(stages),'primary_calls_per_view':116,'restricted_primary_calls_per_view':98,'outside_candidate_primary_calls_per_view':18,'helper_calls_per_view':18,'aborts_per_view':6,'whole_TU_strict':whole,'observations':observations,'raw_to_frontend_bindings':raw_binding,'qualifications':['Actual Hop/Dest/Options, At, endian16 and noRTOS bodies; real logger; ICMP excluded by direct/reached abort-only boundary.','Finite GCC/Linux/little-endian UBSan observations, no universal effective-type/provenance or whole API proof.','Restricted98 early/capacity observations only;72 capacity cases initialize reached hdrExtLen byte only.18 outside-primary success/alias cases use128-byte backing with logical64. Original64 fixture retained unexecuted; no64-byte safety claim or repaired-source execution.','18 direct helpers are finite cases, not general helper closure. Three false-post and three ICMP backend aborts stay separate from formal control efficacy.','Seven selected definitions/four prefixes are linkage inventory, not universal execution coverage; nested calls not dynamically counted.','Whole-TU strict statuses independent; selected definitions require strict compilation.','Original native units are checked annotated frontend; raw production source hashes/tokens separately audited.']}
 (a.out/'native.json').write_text(json.dumps(result,indent=2)+'\n');os.sync();print('Native audit passed')
if __name__=='__main__':main()
