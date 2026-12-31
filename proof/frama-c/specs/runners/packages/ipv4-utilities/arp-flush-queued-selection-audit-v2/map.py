from pathlib import Path
import argparse,json,hashlib,os
p=argparse.ArgumentParser();p.add_argument('--evidence',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();e=a.evidence.resolve();here=Path(__file__).resolve().parent;root=e/'snapshot01/project/CycloneTCP';wrapper=here.parents[1]/'ntp-utilities/runtime-v5/capture.py';full=e/'selection-audit-full02';inner=['python3','-B',str(here/'audit.py'),'--root',str(root),'--baseline',str(e/'baseline01/run'),'--consumption',str(e/'consumption01/consumption.json'),'--runtime-before',str(full/'inputs-before.json'),'--out',str(e/'selection-audit02/result.json')];inputs=[here.parent/'arp-flush-queued-selection-audit-v1',e/'selection-audit-full01',here,wrapper.parent,e/'baseline01',e/'prepared02',e/'consumption01'];argv=['python3','-B',str(wrapper),'--root',str(root),'--out',str(full)]
for d in inputs:argv+=['--input-root',str(d)]
argv+=['--config',str(a.out.resolve()),'--why3-config',str(e/'baseline01/run/why3.conf'),'--',*inner];h=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest();pins={str(p):h(p)for d in inputs for p in d.rglob('*')if p.is_file()}
for p in here.glob('*.py'):compile(p.read_text(),str(p),'exec')
with a.out.open('x')as f:json.dump({'argv':argv,'inner_argv':inner,'pins':pins,'scope':'Read-only exact selected/omitted C units and generated annotations audit, no proof or compiler invocation.'},f,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
print(json.dumps({'map':str(a.out),'sha256':h(a.out),'pins':len(pins)}))
