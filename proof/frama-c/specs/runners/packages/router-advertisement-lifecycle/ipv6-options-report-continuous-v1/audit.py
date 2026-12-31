"""Read-only stable input/source/contract and preparation-history audit."""
from pathlib import Path
import argparse,json,importlib.util,os
from raw_reader import sha

def main():
 p=argparse.ArgumentParser();p.add_argument('--evidence',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();e=a.evidence.resolve();a.out.mkdir();root=Path.cwd();rp=Path(__file__).resolve().parent.parent
 spec=importlib.util.spec_from_file_location('adapter',rp/'original-body-adapter-continuous-v4/lane_importer.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);u=m.upstream()
 expected={};captures=[];failed={'baseline1-full':1,'setup1-full':1,'calibration1-full':1,'review1-full':1,'review2-full':1,'review3-full':1}
 for d in sorted(e.glob('*-full')):
  if not (d/'freeze.json').exists():
   assert d.name=='audit1-full',d
   continue
  f=json.loads((d/'freeze.json').read_text());before=json.loads((d/'inputs-before.json').read_text());after=json.loads((d/'inputs-after.json').read_text());assert f['unchanged']==(before==after)
  assert json.loads((d/'status.json').read_text())['exit']==failed.get(d.name,0),d
  if d.name=='baseline1-full':
   changed={x for x in before if before[x]!=after.get(x)}
   assert set(before)==set(after) and changed=={str(root/'.git/index'),str(root.parent/'Common/.git/index')}
   q=json.loads((e/'baseline1-profile-qualification.json').read_text());assert q['all_source_snapshot_files_currently_equal'] and q['all_other_outer_inputs_equal']
  else:assert before==after,d
  for path,digest in after.items():
   if path in {str(root/'.git/index'),str(root.parent/'Common/.git/index')}:continue
   assert path not in expected or expected[path]==digest,(path,expected.get(path),digest)
   expected[path]=digest
  captures.append({'name':d.name,'count':len(before),'unchanged':f['unchanged'],'freeze_sha256':sha(d/'freeze.json'),'exit':failed.get(d.name,0)})
 mismatches=[{'path':p,'expected':v,'actual':sha(p) if Path(p).is_file() else None} for p,v in expected.items() if not Path(p).is_file() or sha(p)!=v];assert not mismatches,mismatches
 source_checks={}
 for generation in ['generation1','generation2']:
  prepared=e/generation/'prepared';record=json.loads((prepared/'preparation.json').read_text());checks=[]
  for rel,row in record['copied_sources'].items():
   original=Path(row['source']);candidate=prepared/'project'/rel;assert sha(original)==row['sha256']
   assert original.read_bytes()==candidate.read_bytes() or u.c_tokens(u.read(original))==u.c_tokens(u.read(candidate)),(generation,rel)
   checks.append({'path':rel,'original':row['sha256'],'candidate':sha(candidate),'exact_bytes':original.read_bytes()==candidate.read_bytes(),'tokens_equal':True})
  source_checks[generation]={'files':checks,'preparation_sha256':sha(prepared/'preparation.json'),'candidate_catalog_sha256':record['candidate_catalog_sha256'],'canonical_differences':record['canonical_differences']}
 review=json.loads((e/'initial-review-map.json').read_text())
 for path,digest in review['pins'].items():assert sha(path)==digest,path
 binding=json.loads((e/'initial-source-review.json').read_text());assert len(binding['contract_pairs'])==5 and len(binding['effective_bindings'])==10
 assert 'assert len(definitions) == 1' in (e/'setup1/wrapper.log').read_text()
 assert 'Outer capture omitted setup input' in (e/'calibration1/parse-wrapper.log').read_text()
 assert not (e/'calibration1/parse/analysis.argv.json').exists()
 assert "assert (native2/'native.c').read_text()==new_native" in (e/'review1-full/command.log').read_text()
 assert json.loads((e/'calibration2/native-v2-status.json').read_text())=={'exit':0}
 assert json.loads((e/'review4-full/status.json').read_text())['exit']==0
 tests=json.loads((e/'tests1/tests-status.json').read_text());assert len(tests)==3 and all(x['exit']==0 for x in tests)
 native=json.loads((e/'nativecheck1/native.json').read_text());reports=json.loads((e/'reader1/reports.json').read_text())
 for x in [native,reports]:assert x['reviewed'] is False and x['accepted'] is False and x['certified'] is False
 out={'reviewed':False,'accepted':False,'certified':False,'captures':captures,'unique_current_inputs_verified':len(expected),'source_checks':source_checks,'current_main_source_differences':[],'current_main_comparison_status':'Bound to source11/function-sidecar schema2 and checked annotated compatibility frontend. Main subsequently externalized body annotations/schema3. No current-main equality or migration transfer claim; integration must compare settled main.','revision':{'substantive_refinements':0,'candidate':'ipv6-options-header-continuous-v2','qualification':'Only preparation adds fresh actual noRTOS C/H contracts; native active/alias allocation128 instead64 remains outside primary theorem. Calibration/review corrections are tooling-only with failed captures retained.'},'effective_bindings_sha256':sha(e/'initial-source-review.json'),'review_map_sha256':sha(e/'initial-review-map.json'),'native_sha256':sha(e/'nativecheck1/native.json'),'reports_sha256':sha(e/'reader1/reports.json'),'tests':tests,'qualification':'This audit capture closes after this report; separately verify its own closure. Baseline changed only two private Git indexes, qualified by separate full source/profile check. No installed runtime byte archive claim or proof acceptance.'}
 (a.out/'audit.json').write_text(json.dumps(out,indent=2)+'\n');os.sync();print('Source/input audit passed',len(expected))
if __name__=='__main__':main()
