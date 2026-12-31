"""Read-only result comparison; require independent source/runtime audit separately."""
from pathlib import Path
import argparse,json,collections,hashlib
p=argparse.ArgumentParser();p.add_argument('--reference',type=Path,required=True);p.add_argument('--candidate',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();old=json.loads(a.reference.read_text());new=json.loads(a.candidate.read_text());assert set(old['phases'])==set(new['phases']);differences=[];coverage=[]
for phase in old['phases']:
 x={s['name']:s for s in old['phases'][phase]};y={s['name']:s for s in new['phases'][phase]};assert x.keys()==y.keys(),phase
 for name in x:
  u=x[name];v=y[name];assert u['semantic_command']==v['semantic_command'],(phase,name,'argv')
  if u['wp']['keys'] and v['wp']['keys']:assert set(map(tuple,u['wp']['keys']))==set(map(tuple,v['wp']['keys'])),(phase,name,'goal identity')
  elif u['wp_requested']:coverage.append({'phase':phase,'stage':name,'reference':u['wp']['classification'],'candidate':v['wp']['classification'],'qualification':'Missing or empty inventory prevents exact cross-run goal-union comparison.'})
  if (u['analysis_status'],u['wp']['passed'],u['wp']['classification'])!=(v['analysis_status'],v['wp']['passed'],v['wp']['classification']):differences.append({'phase':phase,'stage':name,'reference_status':u['analysis_status'],'candidate_status':v['analysis_status'],'reference_wp':{k:u['wp'][k] for k in ['passed','total','classification']},'candidate_wp':{k:v['wp'][k] for k in ['passed','total','classification']}})
  for report in set(u['reports'])&set(v['reports']):
   def identity(rows):return collections.Counter(tuple(row[:5]+row[6:]) for row in rows)
   left=u['reports'][report]['semantic_seven_column_rows'];right=v['reports'][report]['semantic_seven_column_rows'];assert identity(left)==identity(right),(phase,name,report,'property identity/multiplicity')
   if collections.Counter(map(tuple,left))!=collections.Counter(map(tuple,right)):differences.append({'phase':phase,'stage':name,'report':report,'classification':'Genuine property-status variance; all other six fields/multiplicity match.'})
  if set(u['reports'])!=set(v['reports']):coverage.append({'phase':phase,'stage':name,'reference_reports':list(u['reports']),'candidate_reports':list(v['reports']),'qualification':'Missing property export remains missing; not synthesized.'})
result={'reviewed':False,'accepted':False,'certified':False,'report_identity_checks_passed':True,'reference_sha256':hashlib.sha256(a.reference.read_bytes()).hexdigest(),'candidate_sha256':hashlib.sha256(a.candidate.read_bytes()).hexdigest(),'solver_and_status_variances':differences,'coverage_qualifications':coverage,'limits':'Input/source/profile/model/native equivalence must also pass the separately captured audit/check_native stages. This tool compares reports and exact normalized commands only; no proof acceptance or missing-inventory union claim.'}
with a.out.open('x') as f:json.dump(result,f,indent=2);f.write('\n')
print('Report comparison passed; variance/coverage qualifications retained')
