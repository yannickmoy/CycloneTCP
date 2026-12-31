from pathlib import Path
import argparse,hashlib,json,os
p=argparse.ArgumentParser();p.add_argument('--evidence',type=Path,required=True);p.add_argument('--prior',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();e=a.evidence.resolve();prior=a.prior.resolve();here=Path(__file__).resolve().parent;wrapper=here.parents[1]/'ntp-utilities/runtime-v5/capture.py';root=e/'snapshot01/project/CycloneTCP';full=e/'provenance-full02';family=here.parents[3]/'contracts/packages/ipv4-utilities';inputs=[here,wrapper.parent,family/'arp-enable-v1',family/'arp-flush-cache-v1',family/'arp-flush-cache-v2',e/'consumption01',e/'consumption02',e/'provenance-full01',here.parent/'arp-enable-provenance-v1'];extra=[]
for base,tag in [(prior,'01'),(prior,'02'),(e,'01')]:extra += [base/('prepared'+tag)/'generated-inputs-before.json',base/('consumption-full'+tag)/'inputs-before.json',base/('consumption-full'+tag)/'inputs-after.json']
extra += [e/'formal-full01/inputs-before.json',e/'formal-full01/inputs-after.json',e/'consumption-full02/inputs-before.json',e/'consumption-full02/inputs-after.json',e/'consumption-full02/freeze.json',e/'consumption-full02/status.json']
inner=['python3','-B',str(here/'audit.py'),'--evidence',str(e),'--prior',str(prior),'--runtime-before',str(full/'inputs-before.json'),'--out',str(e/'provenance02')];argv=['python3','-B',str(wrapper),'--root',str(root),'--out',str(full)]
for x in inputs:argv+=['--input-root',str(x)]
for x in extra:argv+=['--config',str(x)]
argv+=['--config',str(a.out.resolve()),'--why3-config',str(e/'baseline01/run/why3.conf'),'--',*inner];h=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();pins={str(p):h(p)for d in inputs for p in d.rglob('*')if p.is_file()};pins.update({str(p):h(p)for p in extra})
for p in here.glob('*.py'):compile(p.read_text(),str(p),'exec')
with a.out.open('x')as f:json.dump({'argv':argv,'inner_argv':inner,'pins':pins,'scope':'Captured read-only consumer membership qualification and exact current corroboration. No old seal writes or analyzer/native execution.'},f,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
print(json.dumps({'map':str(a.out),'sha256':h(a.out),'pins':len(pins)}))
