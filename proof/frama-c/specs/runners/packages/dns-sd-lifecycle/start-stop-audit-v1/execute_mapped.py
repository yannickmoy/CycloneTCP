"""Execute a source-pinned map once after explicitly named input captures close."""
from pathlib import Path
import argparse,hashlib,json,os,subprocess
p=argparse.ArgumentParser();p.add_argument('--map',type=Path,required=True);p.add_argument('--require-closed',type=Path,action='append',default=[]);p.add_argument('--out',type=Path,required=True);a=p.parse_args();assert not a.out.exists();m=json.loads(a.map.read_text())
def h(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
closed=[]
for d in a.require_closed:
 before=json.loads((d/'inputs-before.json').read_text());after=json.loads((d/'inputs-after.json').read_text());f=json.loads((d/'freeze.json').read_text());s=json.loads((d/'status.json').read_text());assert before==after and f.get('stable',f.get('unchanged')) is True and s.get('returncode',s.get('exit'))==0;closed.append({'path':str(d),'before_sha256':h(d/'inputs-before.json'),'after_sha256':h(d/'inputs-after.json')})
for field in ['assets_sha256','prior_inputs','pins']:
 for path,digest in m.get(field,{}).items():assert h(path)==digest,path
a.out.mkdir(parents=True)
with (a.out/'launch.json').open('x') as f:json.dump({'map':str(a.map),'map_sha256':h(a.map),'launcher_sha256':h(__file__),'argv':m['argv'],'cwd':str(Path.cwd()),'closed':closed},f,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
r=subprocess.run(m['argv'],env={**os.environ,'PYTHONDONTWRITEBYTECODE':'1'})
with (a.out/'status.json').open('x') as f:json.dump({'returncode':r.returncode},f);f.write('\n');f.flush();os.fsync(f.fileno())
raise SystemExit(r.returncode)
