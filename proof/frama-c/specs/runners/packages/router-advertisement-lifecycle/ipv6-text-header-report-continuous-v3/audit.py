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
 for generation in ['generation1','byte-generation1']:
  prepared=e/generation/'prepared';record=json.loads((prepared/'preparation.json').read_text());tokens=[]
  for rel,row in record['copied_sources'].items():
   src=Path(row['source']);dst=prepared/'project'/rel;assert sha(src)==row['sha256'];
   if src.read_bytes()!=dst.read_bytes():
    if rel=='CycloneTCP/ipv6/ipv6.c':
     spec=importlib.util.spec_from_file_location('guard',rp/'ipv6-text-header-native-continuous-v1/source_guard.py');guard=importlib.util.module_from_spec(spec);spec.loader.exec_module(guard);guard.checked_tokens(src.read_text(),dst.read_text(),rel,u.c_tokens)
    else:assert u.c_tokens(src.read_text())==u.c_tokens(dst.read_text()),(generation,rel)
   tokens.append({'path':rel,'original':row['sha256'],'candidate':sha(dst),'comparison':'exact byte identity' if src.read_bytes()==dst.read_bytes() else 'strict UTF-8 token identity'})
   current=main/rel.removeprefix('CycloneTCP/') if rel.startswith('CycloneTCP/') else main.parent/rel
   if current.is_file() and sha(current)!=row['sha256']:main_diff.append({'generation':generation,'path':rel,'frozen':row['sha256'],'current_main':sha(current)})
  source_checks[generation]={'files':tokens,'preparation_sha256':sha(prepared/'preparation.json'),'candidate_catalog_sha256':record['candidate_catalog_sha256'],'canonical_differences':record['canonical_differences']}
 binding=json.loads((e/'preflight1/result.json').read_text());assert binding['setup_tokens_equal_calibration'] and len(binding['bindings'])==6
 byte_binding=json.loads((e/'byte-preflight1/result.json').read_text());assert len(byte_binding['source_checks'])==3373 and len(byte_binding['helper_identity_reuse'])==4
 for helper in byte_binding['helper_identity_reuse']:
  assert helper['effective_contract_equal'] and sha(helper['initial_final_report'])==helper['report_sha256']
 tests=json.loads((e/'tests1/tests-status.json').read_text());assert len(tests)==3 and all(x['exit']==0 for x in tests)
 native=json.loads((e/'nativecheck1/native.json').read_text());reports=json.loads((e/'reader1/reports.json').read_text());assert all(x is False for x in [native['reviewed'],native['accepted'],native['certified'],reports['reviewed'],reports['accepted'],reports['certified']])
 out={'reviewed':False,'accepted':False,'certified':False,'captures':captures,'unique_current_inputs_verified':len(expected),'source_checks':source_checks,'current_main_source_differences':main_diff,'revision':{'substantive_refinements':1,'initial_candidate':'ipv6-text-header-continuous-v1','header_variant':'ipv6-text-header-byte-header-continuous-v1','qualification':'Only two Header memory requirements and comment changed. Fixed bytes are a distinct domain/model, not a byte-to-typed initialization bridge. Formatter remains initial final result; no whole-project proof union.'},'byte_effective_bindings_sha256':sha(e/'byte-preflight1/result.json'),'unchanged_helper_original_evidence':byte_binding['helper_identity_reuse'],'effective_bindings_sha256':sha(e/'preflight1/result.json'),'native_sha256':sha(e/'nativecheck1/native.json'),'reports_sha256':sha(e/'reader1/reports.json'),'tests':tests,'qualification':'This audit capture closes after this report; its own closure must be checked separately. No proof acceptance and no retrospective enlargement of baseline capture scope.'}
 (a.out/'audit.json').write_text(json.dumps(out,indent=2)+'\n');os.sync();print('Source/input audit passed',len(expected))
if __name__=='__main__':main()
