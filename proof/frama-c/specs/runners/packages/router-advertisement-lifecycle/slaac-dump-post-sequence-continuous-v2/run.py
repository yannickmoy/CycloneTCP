"""One read-only post sequence after the fixed native phase closes; no finalization."""
from pathlib import Path
import argparse,json,hashlib,time,subprocess,os
p=argparse.ArgumentParser();p.add_argument('--root',type=Path,required=True);p.add_argument('--evidence',type=Path,required=True);a=p.parse_args();e=a.evidence.resolve();root=a.root.resolve();rp=Path(__file__).resolve().parent.parent;report=rp/'slaac-dump-report-continuous-v5';pins=json.loads((report/'draft-map.json').read_text());pins[str(report/'draft-map.json')]=hashlib.sha256((report/'draft-map.json').read_bytes()).hexdigest()
cmd=['python3','-B',str(report/'execute_post.py'),'--root',str(root),'--evidence',str(e),'--steps','tests1,reader1,nativecheck1,audit1']
with (e/'post-sequence2-plan.json').open('x') as f:json.dump({'argv':cmd,'cwd':str(root),'source_pins':pins,'sequence':['tests1','reader1','nativecheck1','audit1'],'no_analysis_or_finalization':True},f,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
for _ in range(1800):
 if (e/'native3-status.json').exists():break
 time.sleep(2)
else:raise TimeoutError('Native closure absent; no retry')
for name in ['final1','controls1','callers1','native3']:
 assert json.loads((e/(name+'-status.json')).read_text())=={'exit':0},name
 assert json.loads((e/(name+'-full/freeze.json')).read_text())['unchanged'],name
for path,digest in pins.items():assert hashlib.sha256(Path(path).read_bytes()).hexdigest()==digest,path
assert not (e/'tests1-plan.json').exists()
with (e/'post-sequence2.log').open('xb') as f:rc=subprocess.run(cmd,cwd=root,stdout=f,stderr=subprocess.STDOUT).returncode;f.flush();os.fsync(f.fileno())
with (e/'post-sequence2-status.json').open('x') as f:json.dump({'exit':rc},f);f.write('\n');f.flush();os.fsync(f.fileno())
assert rc==0;os.sync();print('Read-only sequence closed; finalization not executed')
