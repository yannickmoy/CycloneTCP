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
 n=e/'native2';identity=json.loads((n/'native-identity.json').read_text());assert len(identity['definitions'])==18 and len(identity['selection'])==8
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
 assert count==18
 observations=[]
 for label in ['original','candidate']:
  for mode,expected in [('early','EARLY prefix=262 router=16\n'),('accepted','ACCEPTED prefix=8 duplicate_permanent_rows=2\n'),('router','ROUTER empty=2 callbacks=2 reduced_length=0\n')]:
   d=n/(label+'-'+mode);assert json.loads((d/'status.json').read_text())=={'exit':0};assert (d/'stdout.log').read_text()==expected and (d/'stderr.log').read_bytes()==b'';observations.append({'name':d.name,'stdout':expected,'sha256':sha(d/'stdout.log')})
  for mode,marker in [('create-boundary','EXCLUDED_SETADDR'),('direct-set','EXCLUDED_SETADDR'),('direct-dump','EXCLUDED_DUMP'),('false-prefix','FALSE_PREFIX'),('false-router','FALSE_ROUTER')]:
   d=n/(label+'-'+mode);assert json.loads((d/'status.json').read_text())=={'exit':-6};assert marker in (d/'stderr.log').read_text();observations.append({'name':d.name,'marker':marker,'stderr_sha256':sha(d/'stderr.log')})
  run=e/'native-updates2'/(label+'-updates');assert json.loads((run/'status.json').read_text())=={'exit':0};expected='UPDATES primary=1 matching_rows=2 preferred=300000 valid=7200000\n';assert (run/'stdout.log').read_text()==expected and (run/'stderr.log').read_bytes()==b''
  for runtime in [n/(label+'-native-runtime.json'),e/'native-updates2'/(label+'-runtime.json')]:
   x=json.loads(runtime.read_text());binary=n/(label+'-native') if runtime.parent==n else e/'native-updates2'/(label+'-updates.bin');assert sha(binary)==x['binary_sha256'];libs=x['dependencies'];libs={z['path']:z['sha256'] for z in libs} if isinstance(libs,list) else libs
   for path,digest in libs.items():assert sha(path)==digest,path
 updates=json.loads((e/'native-updates2/result.json').read_text());assert updates['prior_identity_sha256']==sha(n/'native-identity.json')
 for path,row in updates['actual_objects'].items():assert Path(path).resolve()==Path(row['resolved']);assert sha(path)==row['sha256']
 result={'reviewed':False,'accepted':False,'certified':False,'reconstructed_definitions':count,'unique_selected_definitions':9,'source_prefixes':8,'original_candidate_full_PP_tokens_equal':True,'initial_primary_calls_per_view':288,'supplement_primary_calls_per_view':1,'supplement_updated_rows_per_view':2,'aborts_per_view':5,'observations':observations,'qualifications':['Native views bind generation2 general candidate; generation3 changes annotations only and is checked separately, not called a fresh native run.','Actual code extracted with full declaration/global prefixes; nine selected definitions do not imply universal execution coverage.','Whole and selected units strict with unused-parameter exception; original seven objects reused after failed link, exact source and object lineage retained.','GCC/Linux/UBSan finite cases; no padding/effective-type/general alias/callback/network theorem.','Native driver historical docstring mentions formatter/stdio from predecessor, while actual selection and observed bodies are the explicit nine listed definitions.','updates1 runner name collision occurred before executing any test binary; recovery output names only, all old artifacts retained.']}
 (a.out/'native.json').write_text(json.dumps(result,indent=2)+'\n');os.sync();print('Native audit passed')
if __name__=='__main__':main()
