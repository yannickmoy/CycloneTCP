"""One captured diagnostic baseline; preserve any failure, never treat it as proof."""
from pathlib import Path
import argparse,json,subprocess,hashlib,os
p=argparse.ArgumentParser();p.add_argument('--root',type=Path,required=True);p.add_argument('--evidence',type=Path,required=True);a=p.parse_args();root=a.root.resolve();e=a.evidence.resolve();here=Path(__file__).resolve().parent;rp=here.parent;tool=rp/'ipv6-options-header-baseline-continuous-v1';assert (root.parent/'SOURCE_SNAPSHOT.json').exists();assert all(x['eligible'] for x in json.loads((e/'activation-dedup.json').read_text())['identities'])
cmd=['python3','-B',str(rp/'continuous-runtime-v3/capture.py'),'--root',str(root),'--out',str(e/'baseline1-full'),'--input-root',str(here),'--input-root',str(tool),'--config',str(e/'activation-dedup.json'),'--config',str(root.parent/'SOURCE_SNAPSHOT.json'),'--input-root',str(e/'frontend1'),'--input-root',str(e/'frontend1-catalog'),'--config',str(e/'frontend1-full/freeze.json'),'--','python3','-B',str(tool/'baseline.py'),'--out',str(e/'baseline1')]
assert not(e/'baseline1').exists() and not(e/'baseline1-full').exists()
with (e/'baseline1-plan.json').open('x') as f:json.dump({'argv':cmd,'cwd':str(root),'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'diagnostic_only':True},f,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
with (e/'baseline1-wrapper.log').open('xb') as f:rc=subprocess.run(cmd,cwd=root,stdout=f,stderr=subprocess.STDOUT).returncode;f.flush();os.fsync(f.fileno())
with (e/'baseline1-wrapper-status.json').open('x') as f:json.dump({'exit':rc},f);f.write('\n');f.flush();os.fsync(f.fileno())
os.sync();print('Baseline wrapper exit',rc,'diagnostic only; inspect every capture difference',flush=True)
