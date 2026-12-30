from pathlib import Path
import argparse,json,hashlib
p=argparse.ArgumentParser();p.add_argument('--run',type=Path,required=True);p.add_argument('--original',required=True);p.add_argument('--candidate',required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();assert not a.out.exists();rows=[]
for mode in ['plain','san']:
 for i in range(5):
  x=a.run/f'preprocess-original-{mode}-{i}.log';y=a.run/f'preprocess-candidate-{mode}-{i}.log';s=x.read_text().replace(a.original,'SOURCE');t=y.read_text().replace(a.candidate,'SOURCE').replace(a.original,'SOURCE');assert s==t,(mode,i)
  rows.append({'mode':mode,'unit':i,'original':str(x),'candidate':str(y),'original_sha256':hashlib.sha256(x.read_bytes()).hexdigest(),'candidate_sha256':hashlib.sha256(y.read_bytes()).hexdigest(),'path_normalized_equal':True,'normalized_sha256':hashlib.sha256(s.encode()).hexdigest()})
headers=json.loads((a.run/'headers.json').read_text());unique={p:h for d in headers.values() for p,h in d.items()};assert all(hashlib.sha256(Path(p).read_bytes()).hexdigest()==h for p,h in unique.items());result={'preprocessed_pairs':rows,'header_sets':len(headers),'unique_header_paths':len(unique),'headers_current':True,'strict_commands':20,'program_execution':False};a.out.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps({k:v for k,v in result.items() if k!='preprocessed_pairs'}))
