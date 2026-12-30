"""Compare independently generated reader outputs without requiring solver identity."""
import argparse,json,pathlib,collections
p=argparse.ArgumentParser();p.add_argument('--reference',type=pathlib.Path,required=True);p.add_argument('--fresh',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);a=p.parse_args();ref=json.loads(a.reference.read_text());new=json.loads(a.fresh.read_text());assert not a.out.exists();assert ref['primary_targets']==new['primary_targets'] and ref['support_helpers']==new['support_helpers'];variance=[]
for phase in ref['phases']:
 old=ref['phases'][phase];fresh=new['phases'][phase];assert [x['name'] for x in old]==[x['name'] for x in fresh]
 for r,n in zip(old,fresh):
  # Missing exports never acquire inferred goal keys from the reference.
  if r['wp']['classification']=='completed_nonempty' and n['wp']['classification']=='completed_nonempty':assert sorted(r['wp']['keys'])==sorted(n['wp']['keys']),(phase,r['name'],'goal identities')
  if r['wp']!=n['wp']:variance.append({'phase':phase,'stage':r['name'],'old_classification':r['wp']['classification'],'new_classification':n['wp']['classification'],'old_valid':r['wp']['passed'],'new_valid':n['wp']['passed'],'old_total':r['wp']['total'],'new_total':n['wp']['total']})
  for name in set(r['reports'])&set(n['reports']):
   def structural(rows):return collections.Counter((x['file'],x['line'],x['function'],x['property kind'],x['property']) for x in rows)
   assert structural(r['reports'][name]['selected_rows'])==structural(n['reports'][name]['selected_rows']),(phase,r['name'],name,'selected property identities')
   if collections.Counter(tuple(x[k] for k in ['file','line','function','property kind','property','status']) for x in r['reports'][name]['selected_rows'])!=collections.Counter(tuple(x[k] for k in ['file','line','function','property kind','property','status']) for x in n['reports'][name]['selected_rows']):variance.append({'phase':phase,'stage':r['name'],'csv':name,'old_rows':r['reports'][name]['selected_rows'],'new_rows':n['reports'][name]['selected_rows']})
for variant in ['original','candidate']:
 for fn in ref['primary_targets']+ref['support_helpers']:
  key=variant+'/'+fn;assert ref['native']['identity']['definitions'][key]['definition_tokens_sha256']==new['native']['identity']['definitions'][key]['definition_tokens_sha256'],key
assert new['native']['outputs_independently_checked']
a.out.write_text(json.dumps({'reviewed':False,'accepted':False,'certified':False,'strict_goal_keys_when_both_complete':True,'missing_exports_not_filled':True,'raw_seven_column_rows_retained_in_each_reader_input':True,'selected_structural_property_keys_checked':True,'full_raw_path_directory_comparison_not_claimed':True,'solver_and_property_status_variances':variance},indent=2)+'\n')
