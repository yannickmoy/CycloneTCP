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
 for generation in ['generation2','generation3']:
  prepared=e/generation/'prepared';record=json.loads((prepared/'preparation.json').read_text());tokens=[]
  for rel,row in record['copied_sources'].items():
   src=Path(row['source']);dst=prepared/'project'/rel;assert sha(src)==row['sha256'];assert src.read_bytes()==dst.read_bytes() or u.c_tokens(src.read_text())==u.c_tokens(dst.read_text()),(generation,rel);tokens.append({'path':rel,'original':row['sha256'],'candidate':sha(dst),'comparison':'exact byte identity' if src.read_bytes()==dst.read_bytes() else 'strict UTF-8 token identity'})
   current=main/rel.removeprefix('CycloneTCP/') if rel.startswith('CycloneTCP/') else main.parent/rel
   if current.is_file() and sha(current)!=row['sha256']:main_diff.append({'generation':generation,'path':rel,'frozen':row['sha256'],'current_main':sha(current)})
  source_checks[generation]={'files':tokens,'preparation_sha256':sha(prepared/'preparation.json'),'candidate_catalog_sha256':record['candidate_catalog_sha256'],'canonical_differences':record['canonical_differences']}
 old=cp/'slaac-router-prefix-continuous-v2';new=cp/'slaac-router-prefix-continuous-v3';revision=json.loads((new/'revision.json').read_text());assert set(revision['changes'])=={'slaacParsePrefixInfoOption','slaacParseRouterAdv'}
 for name,row in revision['changes'].items():
  x=(old/(name+'.acsl.in')).read_text();y=(new/(name+'.acsl.in')).read_text();guard=row['early_guard'];assert y==x.replace('   terminates \\true;\n   exits \\false;','   terminates '+guard+';\n   exits !\\old('+guard+');');assert sha(old/(name+'.acsl.in'))==row['old'] and sha(new/(name+'.acsl.in'))==row['new']
 for name,digest in revision['unchanged_templates'].items():assert sha(old/name)==sha(new/name)==digest
 binding=json.loads((e/'preflight3/binding.json').read_text());assert binding['setup_tokens_equal_calibration'] and len(binding['contracts'])==9
 tests=json.loads((e/'tests1/tests-status.json').read_text());assert len(tests)==3 and all(x['exit']==0 for x in tests)
 reader_tests=json.loads((e/'reader-tests2/tests-status.json').read_text());assert len(reader_tests)==1 and reader_tests[0]['exit']==0
 native=json.loads((e/'nativecheck1/native.json').read_text());reports=json.loads((e/'reader2/reports.json').read_text());assert all(x is False for x in [native['reviewed'],native['accepted'],native['certified'],reports['reviewed'],reports['accepted'],reports['certified']])
 out={'reviewed':False,'accepted':False,'certified':False,'captures':captures,'unique_current_inputs_verified':len(expected),'source_checks':source_checks,'current_main_source_differences':main_diff,'revision':revision,'effective_bindings_sha256':sha(e/'preflight3/binding.json'),'native_sha256':sha(e/'nativecheck1/native.json'),'reports_sha256':sha(e/'reader2/reports.json'),'tests':tests,'reader_correction_tests':reader_tests,'qualification':'This audit capture closes after this report; its own closure must be checked separately. No proof acceptance and no retrospective enlargement of baseline capture scope.'}
 (a.out/'audit.json').write_text(json.dumps(out,indent=2)+'\n');os.sync();print('Source/input audit passed',len(expected))
if __name__=='__main__':main()
