"""Wait for the fixed final sequence; run pinned read-only checks once, never finalize."""
from pathlib import Path
import argparse,json,hashlib,time,subprocess,os
p=argparse.ArgumentParser();p.add_argument('--root',type=Path,required=True);p.add_argument('--evidence',type=Path,required=True);a=p.parse_args();r=a.root.resolve();e=a.evidence.resolve();rp=Path(__file__).parent.parent;report=rp/'slaac-router-prefix-report-continuous-v1';mapping=report/'draft-map-02.json';pins=json.loads(mapping.read_text());pins[str(mapping)]=hashlib.sha256(mapping.read_bytes()).hexdigest()
cmd=['python3','-B',str(report/'execute_post.py'),'--root',str(r),'--evidence',str(e),'--steps','tests1,reader1,nativecheck1,audit1'];plan={'argv':cmd,'cwd':str(r),'pins':pins,'sequence':['tests1','reader1','nativecheck1','audit1'],'no_analysis_or_finalization':True};(e/'post-sequence-plan.json').write_text(json.dumps(plan,indent=2)+'\n');os.sync()
for _ in range(720):
 if (e/'final-sequence-controller-status.json').exists():break
 time.sleep(5)
else:raise TimeoutError('No final sequence closure; no postprocessing')
assert json.loads((e/'final-sequence-controller-status.json').read_text())=={'exit':0}
for name in ['final2','controls2','callers2','native2','native-updates2']:
 assert json.loads((e/(name+'-full/freeze.json')).read_text())['unchanged'];assert json.loads((e/(name+'-full/status.json')).read_text())['exit']==0
for path,digest in pins.items():assert hashlib.sha256(Path(path).read_bytes()).hexdigest()==digest,path
with (e/'post-sequence.log').open('x') as f:rc=subprocess.run(cmd,cwd=r,stdout=f,stderr=subprocess.STDOUT).returncode
(e/'post-sequence-status.json').write_text(json.dumps({'exit':rc})+'\n');os.sync();assert rc==0;print('Read-only checks closed; finalizer not executed')
