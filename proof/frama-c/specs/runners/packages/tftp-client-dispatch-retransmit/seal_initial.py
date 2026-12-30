"""Seal closed initial evidence before a separately mapped annotation revision."""
from pathlib import Path
import argparse,json,hashlib,sys,os
p=argparse.ArgumentParser();p.add_argument('--assets',type=Path,required=True);p.add_argument('--tools',type=Path,required=True);p.add_argument('--contracts',type=Path,required=True);p.add_argument('--drafts',type=Path,required=True);p.add_argument('--out',type=Path,required=True);z=p.parse_args();A=z.assets.resolve();P=z.tools.resolve();C=z.contracts.resolve();D=z.drafts.resolve();O=z.out.resolve();assert not O.exists();J=lambda p:json.loads(p.read_text());cache={}
def H(p):
 p=Path(p);s=p.stat();k=(str(p),s.st_size,s.st_mtime_ns,s.st_ctime_ns)
 if k not in cache:cache[k]=hashlib.sha256(p.read_bytes()).hexdigest()
 return cache[k]
closed={}
for name in ['setup-01','import-01','assess-eva-01','assess-wp-01','native-01']:
 inner=A/name;sdk=A/(name+'-sdk');rt=A/(name+'-runtime');assert J(inner/'status.json')['inputs_unchanged']and J(sdk/'status.json')['inputs_unchanged']and J(sdk/'status.json')['child_exit']==0 and J(rt/'freeze.json')['unchanged']and J(rt/'status.json')['exit']==0
 for folder,stems in [(inner,['inputs','models']),(sdk,['inputs','sdk','installed']),(rt,['inputs'])]:
  for stem in stems:
   x=J(folder/(stem+'-before.json'));assert x==J(folder/(stem+'-after.json'))and all(H(k)==h for k,h in x.items());closed[str(folder)+'/'+stem]={'files':len(x),'before_sha256':H(folder/(stem+'-before.json')),'after_sha256':H(folder/(stem+'-after.json'))}
assert J(A/'native-review-01-record/status.json')['exit']==0;assert J(A/'wp-review-01/summary.json')['totals']['complete']==40
files={f for root in [A,P,C,D]for f in root.rglob('*')if f.is_file()and '__pycache__'not in f.parts};files|={f for f in A.parent.glob('tftp-client-dispatch-retransmit-*.stdout')if f.is_file()};before={str(f):H(f)for f in sorted(files)};O.mkdir();(O/'record.json').write_text(json.dumps({'argv':[sys.executable,*sys.argv],'cwd':str(Path.cwd()),'closed_captures':closed,'before':before,'scope':'Initial source-bound assessment/native seal; no proof acceptance. All existing draft versions are immutable after this point.','reviewed':False,'accepted':False,'certified':False},indent=2)+'\n');after={str(f):H(f)for f in sorted(files)};assert before==after
manifest={'files':{**after,str(O/'record.json'):H(O/'record.json')},'reviewed':False,'accepted':False,'certified':False};(O/'manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
for f in O.iterdir():
 with f.open('rb')as q:os.fsync(q.fileno())
fd=os.open(O,os.O_RDONLY);os.fsync(fd);os.close(fd);print(json.dumps({'files':len(manifest['files']),'manifest_sha256':H(O/'manifest.json'),'capture_pairs':len(closed)}))
