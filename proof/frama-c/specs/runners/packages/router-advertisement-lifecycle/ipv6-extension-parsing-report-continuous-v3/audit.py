"""Read-only source, capture, revision and dependency audit; no proof replay."""
from pathlib import Path
import argparse,json,hashlib,importlib.util,os,collections
from raw_reader import sha

def main():
 p=argparse.ArgumentParser();p.add_argument('--evidence',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();e=a.evidence.resolve();a.out.mkdir();root=Path.cwd();rp=Path(__file__).resolve().parent.parent;cp=rp.parents[2]/'contracts/packages/router-advertisement-lifecycle';main=rp.parents[5]
 spec=importlib.util.spec_from_file_location('adapter',rp/'original-body-adapter-continuous-v3/lane_importer.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);u=m.upstream()
 captures=[];expected={};conflicts=[]
 for d in sorted(e.glob('*-full')):
  if not (d/'freeze.json').exists():continue
  f=json.loads((d/'freeze.json').read_text());before=json.loads((d/'inputs-before.json').read_text());after=json.loads((d/'inputs-after.json').read_text());assert f['unchanged']==(before==after)
  if d.name!='baseline1-full':assert before==after,d
  else:
   assert not f['unchanged'];changed=[x for x in before if before[x]!=after.get(x)];assert set(changed)=={str(root/'.git/index'),str(root.parent/'Common/.git/index')};q=json.loads((e/'baseline1-profile-qualification.json').read_text());assert q['all_source_snapshot_files_currently_equal'] and q['all_other_outer_inputs_equal']
  for path,digest in after.items():
   if path in {str(root/'.git/index'),str(root.parent/'Common/.git/index')}:continue
   if path in expected and expected[path]!=digest:conflicts.append({'path':path,'previous':expected[path],'later':digest})
   expected[path]=digest
  captures.append({'name':d.name,'count':len(before),'unchanged':f['unchanged'],'freeze_sha256':sha(d/'freeze.json'),'status':json.loads((d/'status.json').read_text()) if (d/'status.json').exists() else None})
 assert not conflicts,conflicts
 mismatches=[{'path':p,'expected':v,'actual':sha(p) if Path(p).is_file() else None} for p,v in expected.items() if not Path(p).is_file() or sha(p)!=v];assert not mismatches,mismatches
 source_checks={};main_diff=[]
 for generation in ['generation1','generation2']:
  prepared=e/generation/'prepared';record=json.loads((prepared/'preparation.json').read_text());tokens=[]
  for rel,row in record['copied_sources'].items():
   src=Path(row['source']);dst=prepared/'project'/rel;assert sha(src)==row['sha256'];
   if src.read_bytes()!=dst.read_bytes():assert u.c_tokens(src.read_text())==u.c_tokens(dst.read_text()),(generation,rel)
   tokens.append({'path':rel,'original':row['sha256'],'candidate':sha(dst),'comparison':'exact byte identity' if src.read_bytes()==dst.read_bytes() else 'strict UTF-8 token identity'})
   current=main/rel.removeprefix('CycloneTCP/') if rel.startswith('CycloneTCP/') else main.parent/rel
   if current.is_file() and sha(current)!=row['sha256']:main_diff.append({'generation':generation,'path':rel,'frozen':row['sha256'],'current_main':sha(current)})
  source_checks[generation]={'files':tokens,'preparation_sha256':sha(prepared/'preparation.json'),'candidate_catalog_sha256':record['candidate_catalog_sha256'],'canonical_differences':record['canonical_differences']}
 binding=json.loads((e/'initial-source-review.json').read_text());assert len(binding['source_checks'])==3373
 review=json.loads((e/'initial-review-map.json').read_text())
 for path,digest in review['pins'].items():assert sha(path)==digest,path
 for name,needle in [('setup1','Cannot find field routerAlert'),('setup2','Library-model override needs an explicit imported recipe: swapInt32')]:
  assert json.loads((e/(name+'-full/status.json')).read_text())['exit']==1
  text='\n'.join(p.read_text(errors='replace') for p in (e/name).rglob('*.log'))
  assert needle in text,(name,needle)
 assert not (e/'assess1-full/inputs-after.json').exists()
 assert not (e/'assess1-full/freeze.json').exists()
 observation=json.loads((e/'recovery-inspection2/inspection.json').read_text())
 assert observation['historical_outer_closure_available'] is False
 assert observation['current_inputs_equal_observation'] is True
 assert len(observation['completed_inner_stages'])==8
 before=json.loads((e/'assess1-full/inputs-before.json').read_text())
 later=json.loads((e/'recovery-inspection2-full/inputs-before.json').read_text())
 assert all(later.get(k)==v for k,v in before.items())
 assert not (e/'assess1/independent-ipv6SkipExtensionHeaders/analysis.status.json').exists()
 original=json.loads((e/'plans2/schedule.json').read_text())['phases']['assessment']
 continuation=json.loads((e/'recovery-inspection2/plans/schedule.json').read_text())['phases']['assessment-continuation']
 assert continuation==original[9:] and len(continuation)==2
 for row in continuation:
  assert (e/'plans2'/row['analysis']).read_bytes()==(e/'recovery-inspection2/plans'/row['analysis']).read_bytes()
 tests=json.loads((e/'tests1/tests-status.json').read_text());assert len(tests)==3 and all(x['exit']==0 for x in tests)
 native=json.loads((e/'nativecheck1/native.json').read_text());reports=json.loads((e/'reader1/reports.json').read_text());assert all(x is False for x in [native['reviewed'],native['accepted'],native['certified'],reports['reviewed'],reports['accepted'],reports['certified']])
 out={'reviewed':False,'accepted':False,'certified':False,'captures':captures,'missing_historical_assessment_outer_closure':observation,'later_input_equality_is_not_historical_closure':True,'unique_current_inputs_verified':len(expected),'source_checks':source_checks,'current_main_source_differences':main_diff,'revision':{'substantive_refinements':0,'candidate':'ipv6-extension-parsing-continuous-v2','qualification':'Preparation1 public ancillary incomplete type; preparation2 declaration placement correction; setup2 missing explicit swap32 override; setup3 passed. Assessment interruption recovery changes orchestration only. No target/helper/body refinement.'},'effective_bindings_sha256':sha(e/'initial-source-review.json'),'review_map_sha256':sha(e/'initial-review-map.json'),'native_sha256':sha(e/'nativecheck1/native.json'),'reports_sha256':sha(e/'reader1/reports.json'),'tests':tests,'qualification':'This audit capture closes after this report; separately verify its own closure. Baseline Git-index changes, two pre-analysis setup failures and interrupted initial assessment outer capture are preserved. Recovery inspection1 had incomplete reader-input enumeration; inspection2 includes all original inputs and closed unchanged. Its later equality observation does not restore missing historical closure. No proof acceptance or retrospective capture enlargement.'}
 (a.out/'audit.json').write_text(json.dumps(out,indent=2)+'\n');os.sync();print('Source/input audit passed',len(expected))
if __name__=='__main__':main()
