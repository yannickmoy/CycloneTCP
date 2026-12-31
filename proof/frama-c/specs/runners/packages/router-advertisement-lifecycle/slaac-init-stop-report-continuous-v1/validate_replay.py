"""Compare independently generated reader outputs without requiring solver identity."""
import argparse,json,pathlib,collections
p=argparse.ArgumentParser();p.add_argument('--reference',type=pathlib.Path,required=True);p.add_argument('--fresh',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);a=p.parse_args();ref=json.loads(a.reference.read_text());new=json.loads(a.fresh.read_text());assert not a.out.exists();assert ref['primary_targets']==new['primary_targets'] and ref['support_helpers']==new['support_helpers'];variance=[]
for phase in ref['phases']:
 old=ref['phases'][phase];fresh=new['phases'][phase];assert [x['name'] for x in old]==[x['name'] for x in fresh]
 for r,n in zip(old,fresh):
  if r['semantic_command'] is not None and n['semantic_command'] is not None:assert r['semantic_command']==n['semantic_command'],(phase,r['name'],'actual argv/cwd after declared root substitutions')
  elif r['semantic_command']!=n['semantic_command']:variance.append({'phase':phase,'stage':r['name'],'classification':'Missing actual analysis argv; not reconstructed from reference'})
  # Missing exports never acquire inferred goal keys from the reference.
  if r['wp']['classification']=='completed_nonempty' and n['wp']['classification']=='completed_nonempty':assert sorted(r['wp']['keys'])==sorted(n['wp']['keys']),(phase,r['name'],'goal identities')
  if r['wp']!=n['wp']:variance.append({'phase':phase,'stage':r['name'],'old_classification':r['wp']['classification'],'new_classification':n['wp']['classification'],'old_valid':r['wp']['passed'],'new_valid':n['wp']['passed'],'old_total':r['wp']['total'],'new_total':n['wp']['total']})
  if r['warnings']!=n['warnings']:variance.append({'phase':phase,'stage':r['name'],'classification':'warning text variance, raw logs retained','reference':r['warnings'],'fresh':n['warnings']})
  for name in set(r['reports'])&set(n['reports']):
   old_report=r['reports'][name];new_report=n['reports'][name]
   def structural(rows):return collections.Counter(tuple(row[:5]+row[6:]) for row in rows)
   assert structural(old_report['semantic_seven_column_rows'])==structural(new_report['semantic_seven_column_rows']),(phase,r['name'],name,'all property identities/multiplicities')
   if collections.Counter(map(tuple,old_report['semantic_seven_column_rows']))!=collections.Counter(map(tuple,new_report['semantic_seven_column_rows'])):
    variance.append({'phase':phase,'stage':r['name'],'csv':name,'classification':'Genuine status variance after exact directory-prefix normalization','reference_raw_sha256':old_report['sha256'],'fresh_raw_sha256':new_report['sha256']})
for variant in ['original','candidate']:
 for fn in ref['primary_targets']+ref['support_helpers']:
  key=variant+'/'+fn;assert ref['native']['identity']['definitions'][key]['definition_tokens_sha256']==new['native']['identity']['definitions'][key]['definition_tokens_sha256'],key
assert new['native']['outputs_independently_checked']
assert ref['native']['full_preprocessing_token_hashes']==new['native']['full_preprocessing_token_hashes'],'Actual full preprocessing/declaration/layout token identity changed'
a.out.write_text(json.dumps({'reviewed':False,'accepted':False,'certified':False,'strict_goal_keys_when_both_complete':True,'missing_exports_not_filled':True,'raw_seven_column_rows_retained_in_each_reader_input':True,'all_seven_field_rows_preserved_and_all_structural_keys_checked':True,'only_exact_stage_evidence_project_directory_prefixes_normalized':True,'full_raw_path_directory_equality_not_claimed':True,'solver_and_property_status_variances':variance},indent=2)+'\n')
