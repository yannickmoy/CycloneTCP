"""Read-only literal native preprocessing identity and strict schedule audit."""
from pathlib import Path
import argparse,hashlib,json
p=argparse.ArgumentParser();p.add_argument('--prepare',type=Path,required=True);p.add_argument('--map',type=Path,required=True);p.add_argument('--original',type=Path,required=True);p.add_argument('--candidate',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();assert not a.out.exists()
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
rows=json.loads((a.prepare/'schedule.json').read_text());assert rows==json.loads(a.map.read_text())['planned_schedule'] and len(rows)==348;statuses={r['name']:r for r in json.loads((a.prepare/'results.json').read_text())};assert len(statuses)==348;warnings=json.loads((a.prepare/'warning-policy.json').read_text());assert len(warnings)==12
pairs=[];strict_failures=[]
for row in rows:
 log=a.prepare/(row['name']+'.log');status=json.loads(log.with_suffix('.status.json').read_text());assert {k:v for k,v in statuses[row['name']].items() if k!='name'}==status;assert status['log_sha256']==h(log) and not status['timeout'];cmd=json.loads(log.with_suffix('.argv.json').read_text());assert cmd['argv']==row['argv'] and cmd['cwd']==row['cwd']
 if row['role']=='strict-original' and row['unit'] in ['core/socket_misc.c','ipv4/ipv4_multicast.c','ipv6/ipv6_multicast.c']:
  assert status['returncode']==1;strict_failures.append({'name':row['name'],'log_sha256':h(log),'unit':row['unit']})
 else:assert status['returncode']==0
for mode in ['plain','san']:
 for index in range(21):
  x=a.prepare/f'preprocess-original-{mode}-{index}.log';y=a.prepare/f'preprocess-candidate-{mode}-{index}.log';left=x.read_bytes().replace(str(a.original).encode(),b'PRIVATE_ROOT');right=y.read_bytes().replace(str(a.candidate).encode(),b'PRIVATE_ROOT');assert left==right,(mode,index);pairs.append({'mode':mode,'unit_index':index,'original_sha256':h(x),'candidate_sha256':h(y),'path_normalized_sha256':hashlib.sha256(left).hexdigest()})
headers=json.loads((a.prepare/'headers.json').read_text());assert len(headers)==84;assert len(strict_failures)==12
result={'preparation_commands':348,'actual_M_sets':84,'preprocessing_pairs':pairs,'normalization':'Only exact original/candidate root spelling; no token, assertion location, annotation or clause deletion in preprocessed comparison.','strict_original_sign_compare_failures':strict_failures,'allowed_warnings_sha256':h(a.prepare/'warning-policy.json'),'actual_headers_sha256':h(a.prepare/'headers.json'),'reviewed':False,'accepted':False,'certified':False};a.out.parent.mkdir(parents=True,exist_ok=True);a.out.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps({'commands':348,'pairs':42,'original_diagnostic_failures':12,'actual_M_sets':84}))
