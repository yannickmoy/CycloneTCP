"""Read-only staged evidence audits, recording exact reader subprocesses."""
from pathlib import Path
import argparse,json,os,subprocess
p=argparse.ArgumentParser();p.add_argument('--plan',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();assert not a.out.exists();a.out.mkdir(parents=True)
for i,row in enumerate(json.loads(a.plan.read_text())):
 (a.out/f'{i}-argv.json').write_text(json.dumps(row,indent=2)+'\n')
 with(a.out/f'{i}.log').open('xb')as f:r=subprocess.run(row['argv'],cwd=row['cwd'],stdout=f,stderr=subprocess.STDOUT,env={**os.environ,'PYTHONDONTWRITEBYTECODE':'1'})
 (a.out/f'{i}-status.json').write_text(json.dumps({'returncode':r.returncode})+'\n');assert r.returncode==0,(i,row['argv'])
