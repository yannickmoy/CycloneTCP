from pathlib import Path
import argparse,json,subprocess,hashlib,os
p=argparse.ArgumentParser();p.add_argument('--plan',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();assert not a.out.exists();a.out.mkdir();plan=json.loads(a.plan.read_text());statuses=[]
for i,row in enumerate(plan):
 log=a.out/(str(i)+'.log')
 with log.open('xb')as f:r=subprocess.run(row['argv'],cwd=row['cwd'],stdout=f,stderr=subprocess.STDOUT,env={**os.environ,'PYTHONDONTWRITEBYTECODE':'1'})
 status={'index':i,'argv':row['argv'],'cwd':row['cwd'],'returncode':r.returncode,'log_sha256':hashlib.sha256(log.read_bytes()).hexdigest()};statuses.append(status);(a.out/(str(i)+'.json')).write_text(json.dumps(status,indent=2)+'\n');assert r.returncode==0,status
(a.out/'statuses.json').write_text(json.dumps(statuses,indent=2)+'\n')
