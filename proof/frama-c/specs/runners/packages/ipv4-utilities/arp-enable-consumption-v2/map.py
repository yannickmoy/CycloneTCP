from pathlib import Path
import argparse,json,hashlib,os
p=argparse.ArgumentParser();p.add_argument('--evidence',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();e=a.evidence.resolve();here=Path(__file__).resolve().parent;root=e/'snapshot01/project/CycloneTCP';wrapper=here.parents[1]/'ntp-utilities/runtime-v5/capture.py';view=e/'prepared01';full=e/'consumption-full02'
assert json.loads((e/'preparation-full01/status.json').read_text())['exit']==0 and json.loads((e/'preparation-full01/freeze.json').read_text())['unchanged']
inner=['python3','-B',str(here/'consume.py'),'--root',str(root),'--view',str(view),'--candidate',str(view/'contracts.acsl'),'--out',str(e/'consumption02'),'--runtime-before',str(full/'inputs-before.json')];template=Path(json.loads((view/'reference-addition.json').read_text())['template']);inputs=[here,wrapper.parent,view,e/'preparation-full01',template.parent];argv=['python3','-B',str(wrapper),'--root',str(root),'--out',str(full)]
for d in inputs:argv+=['--input-root',str(d)]
argv+=['--config',str(a.out.resolve()),'--why3-config',str(e/'baseline01/run/why3.conf'),'--',*inner];h=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest();pins={str(p):h(p)for d in inputs for p in d.rglob('*')if p.is_file()}
for p in here.glob('*.py'):compile(p.read_text(),str(p),'exec')
with a.out.open('x')as f:json.dump({'argv':argv,'inner_argv':inner,'pins':pins,'scope':'Read-only exact enable/cache/state/queue/clock/mutex reference and imported consumption, all C/H source bytes and actual dependencies; no analyzer rerun, no proof-header provider and no inherited helper proof.'},f,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
print(json.dumps({'map':str(a.out),'sha256':h(a.out),'pins':len(pins)}))
