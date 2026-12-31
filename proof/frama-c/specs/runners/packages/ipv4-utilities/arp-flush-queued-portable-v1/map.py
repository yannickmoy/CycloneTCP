"""Fresh portable zero-goal preparation/consumption, with no historical-failure dependency."""
from pathlib import Path
import argparse,json,hashlib,os
p=argparse.ArgumentParser();p.add_argument('--evidence',type=Path,required=True);p.add_argument('--phase',choices=['prepare','consume'],required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();e=a.evidence.resolve();here=Path(__file__).resolve().parent;root=e/'snapshot01/project/CycloneTCP';wrapper=here.parents[1]/'ntp-utilities/runtime-v5/capture.py';candidate=here.parents[3]/'contracts/packages/ipv4-utilities/arp-flush-queued-v2';view=e/'portable-prepared01';full=e/('portable-preparation-full01'if a.phase=='prepare'else'portable-consumption-full01');consumer=here.parent/'arp-flush-queued-consumption-v2'
assert json.loads((e/'formal-full02/status.json').read_text())['exit']==0 and json.loads((e/'formal-full02/freeze.json').read_text())['unchanged']
if a.phase=='prepare':
 inner=['python3','-B',str(here/'prepare.py'),'--root',str(root),'--baseline',str(e/'baseline01/run'),'--template',str(candidate/'queue.acsl.in'),'--runtime-before',str(full/'inputs-before.json'),'--out',str(view)];inputs=[here,wrapper.parent,candidate,e/'baseline01']
else:
 assert json.loads((e/'portable-preparation-full01/status.json').read_text())['exit']==0 and json.loads((e/'portable-preparation-full01/freeze.json').read_text())['unchanged']
 inner=['python3','-B',str(consumer/'consume.py'),'--root',str(root),'--view',str(view),'--candidate',str(view/'contracts.acsl'),'--out',str(e/'portable-consumption01'),'--runtime-before',str(full/'inputs-before.json')];inputs=[here,consumer,wrapper.parent,view,e/'portable-preparation-full01']
argv=['python3','-B',str(wrapper),'--root',str(root),'--out',str(full)]
for d in inputs:argv+=['--input-root',str(d)]
argv+=['--config',str(a.out.resolve()),'--why3-config',str(e/'baseline01/run/why3.conf'),'--',*inner]
h=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest();pins={str(p):h(p)for d in inputs for p in d.rglob('*')if p.is_file()}
for p in here.glob('*.py'):compile(p.read_text(),str(p),'exec')
with a.out.open('x')as f:json.dump({'argv':argv,'inner_argv':inner,'pins':pins,'scope':'Only fresh portable native M/macros/strict and zero-goal reference/bare/imported parse, or read-only consumption. No substantive proof/native program rerun; historical final proof remains source-bound to its original views. Portable driver itself accepts explicit root/baseline/out without initial failed artifacts.'},f,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
print(json.dumps({'map':str(a.out),'sha256':h(a.out),'pins':len(pins)}))
