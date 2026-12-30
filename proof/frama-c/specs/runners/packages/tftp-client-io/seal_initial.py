"""Hash-only immutable initial phase seal, excluding this writer's live outputs."""
from pathlib import Path
import argparse,json,hashlib
p=argparse.ArgumentParser();p.add_argument('--assets',type=Path,required=True);p.add_argument('--tools',type=Path,required=True);p.add_argument('--contracts',type=Path,required=True);p.add_argument('--record',type=Path,required=True);p.add_argument('--out',type=Path,required=True);z=p.parse_args();A=z.assets.resolve();P=z.tools.resolve();C=z.contracts.resolve();O=z.out.resolve();E=z.record.resolve();assert not O.exists();O.mkdir();H=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();J=lambda p:json.loads(p.read_text())
for phase in ['setup-01','import-01','assess-eva-01','assess-wp-01','native-01']:
 assert J(A/phase/'status.json')['inputs_unchanged']and J(A/(phase+'-sdk')/'status.json')['inputs_unchanged']and J(A/(phase+'-sdk')/'status.json')['child_exit']==0
 assert J(A/(phase+'-runtime')/'freeze.json')['unchanged']and J(A/(phase+'-runtime')/'status.json')['exit']==0
files={f for root in [A,P,C]for f in root.rglob('*')if f.is_file()and O not in f.parents and E not in f.parents and '__pycache__'not in f.parts};files|={p for p in A.parent.glob('tftp-client-io-*.stdout')if p.is_file()};before={str(f):H(f)for f in sorted(files)};assert before=={str(f):H(f)for f in sorted(files)}
(O/'seal.json').write_text(json.dumps({'files':before,'scope':'Closed initial analysis/native evidence and exact initial reusable sources; live metadata writer/record excluded explicitly. No proof acceptance.','reviewed':False,'accepted':False,'certified':False},indent=2)+'\n');print(len(before),H(O/'seal.json'))
