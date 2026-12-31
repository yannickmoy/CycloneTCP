from pathlib import Path
import argparse,json,hashlib,datetime
p=argparse.ArgumentParser();p.add_argument('--evidence',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();h=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest();act=json.loads((a.evidence/'ACTIVATION01.json').read_text());prior=Path(act['predecessor']['publication']);old=prior.parent/'PREDECESSOR_ANCHORS.json';files=dict(json.loads(old.read_text())['files'])
for p in prior.iterdir():
 if p.is_file():files[str(p)]=h(p)
assert all(h(p)==d for p,d in files.items())
with a.out.open('x')as f:json.dump({'files':files,'created_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'scope':'Supplementary current rehash of preserved prior publication anchors; activation already pinned immediate result/handoff/seal before this task. No retrospective initial capture claim.'},f,indent=2);f.write('\n')
print(json.dumps({'anchors':len(files),'sha256':h(a.out)}))
