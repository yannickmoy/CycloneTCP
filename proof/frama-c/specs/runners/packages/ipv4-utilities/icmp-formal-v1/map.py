"""Pin formal readiness or fixed assessment; outputs are external and fresh."""
from pathlib import Path
import argparse,hashlib,json,os,subprocess
p=argparse.ArgumentParser();p.add_argument('--evidence',type=Path,required=True);p.add_argument('--phase',choices=['prepare','formal'],required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();e=a.evidence.resolve();here=Path(__file__).resolve().parent;b=here.parents[1];root=e/'snapshot01/project/CycloneTCP';wrapper=b/'ntp-utilities/runtime-v5/capture.py';candidate=here.parents[3]/'contracts/packages/ipv4-utilities/icmp-v1/dump.acsl';comparison=b/'ntp-utilities/structural-dump-consumption-v1';assert comparison.exists();full=e/('formal-readiness-full01'if a.phase=='prepare'else'formal-full01');readiness=e/'formal-readiness01';prior=readiness;consumption=e/'consumption01/consumption.json';why3=e/'baseline01/run/why3.conf'
if a.phase=='prepare':inner=['python3','-B',str(here/'prepare_formal.py'),'--comparison-tools',str(comparison),'--root',str(root),'--consumption',str(consumption),'--baseline',str(e/'baseline01/run'),'--candidate',str(candidate),'--runtime-before',str(full/'inputs-before.json'),'--out',str(readiness)]
else:inner=['python3','-B',str(here/'replay_formal.py'),'--comparison-tools',str(comparison),'--canonical-audit',str(prior/'canonical-audit.json'),'--interface-metadata',str(prior/'interfaces.json'),'--consumption',str(consumption),'--why3',str(why3),'--out',str(e/'formal01')]
inputs=[here,wrapper.parent,candidate.parent,comparison,e/'prepared01',e/'baseline01',e/'consumption01']
if a.phase=='formal':inputs.append(readiness)
argv=['python3','-B',str(wrapper),'--root',str(root),'--out',str(full)]
for x in inputs:argv+=['--input-root',str(x)]
argv+=['--config',str(a.out.resolve()),'--why3-config',str(why3),'--',*inner]
h=lambda x:hashlib.sha256(Path(x).read_bytes()).hexdigest()
pins={str(x):h(x)for d in inputs for x in d.rglob('*')if x.is_file()}
for x in [e/'PREPARATION_MAP01.json',e/'preparation-full01/freeze.json',e/'preparation-full01/status.json',e/'consumption-full01/freeze.json',e/'consumption-full01/status.json',root/'proof/frama-c/specs/contracts/catalog.json']:pins[str(x)]=h(x)
for x in here.glob('*.py'):compile(x.read_text(),str(x),'exec')
planned=None
if a.phase=='formal':
 r=subprocess.run(inner+['--plan-only'],cwd=root,text=True,capture_output=True,check=True);planned=json.loads(r.stdout);assert len(planned)==39
with a.out.open('x')as f:json.dump({'argv':argv,'inner_argv':inner,'pins':pins,'planned':planned,'scope':'Original-body enabled-profile preparation/fixed assessment. Prior trace-off baseline is diagnostic only. No provider, model or implementation changes. Distinct scopes and missing exports retained.'},f,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
print(json.dumps({'map':str(a.out),'sha256':h(a.out),'pins':len(pins),'stages':len(planned)if planned else None}))
