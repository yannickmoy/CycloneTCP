"""Pin original profile measurement and intended additive Importer merge checks."""
from pathlib import Path
import argparse,hashlib,json,os
p=argparse.ArgumentParser();p.add_argument('--evidence',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();e=a.evidence.resolve();here=Path(__file__).resolve().parent;root=e/'snapshot01/project/CycloneTCP';wrapper=here.parents[1]/'ntp-utilities/runtime-v5/capture.py';candidate=here.parents[3]/'contracts/packages/ipv4-utilities/arp-flush-queued-v2';full=e/'preparation-full03'
inner=['python3','-B',str(here/'prepare.py'),'--root',str(root),'--baseline',str(e/'baseline01/run'),'--template',str(candidate/'queue.acsl.in'),'--runtime-before',str(full/'inputs-before.json'),'--prior',str(e/'prepared01'),'--out',str(e/'prepared03')]
assert json.loads((e/'formal-full01/freeze.json').read_text())['unchanged'] and json.loads((e/'formal-full01/status.json').read_text())['exit']==0
assert len(json.loads((e/'formal01/statuses.json').read_text()))==49
inputs=[e/'formal-full01',e/'formal01',here,wrapper.parent,candidate,e/'baseline01',e/'prepared01',e/'preparation-full01',here.parent/'arp-flush-queued-preparation-v1'];argv=['python3','-B',str(wrapper),'--root',str(root),'--out',str(full)]
for d in inputs:argv+=['--input-root',str(d)]
argv+=['--config',str(a.out.resolve()),'--why3-config',str(e/'baseline01/run/why3.conf'),'--',*inner]
h=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest();pins={str(p):h(p)for d in inputs for p in d.rglob('*')if p.is_file()}
for p in [e/'ACTIVATION01.json',e/'baseline-full01/freeze.json',e/'baseline-full01/status.json',root/'proof/frama-c/specs/contracts/catalog.json',Path('/home/moy/framac_by_llm_project/LEANin/SKILL.md'),Path('/home/moy/framac_by_llm_project/LEANin/references/external-contract-sources.md'),Path('/home/moy/framac_by_llm_project/LEANin/references/parallel-investigations.md')]:pins[str(p)]=h(p)
for p in here.glob('*.py'):compile(p.read_text(),str(p),'exec')
with a.out.open('x')as f:json.dump({'argv':argv,'inner_argv':inner,'pins':pins,'scope':'Reuse3 successful nativeM/macro/strict checks after dependency rehash, then3 fresh zero-goal original/reference/imported parses. No WP/Eva/native program. Full queued domain not removed; existing contracts/loops preserved. Intended additive merge and actual helper source closure checked before substantive schedule.','reviewed':False,'accepted':False,'certified':False},f,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
print(json.dumps({'map':str(a.out),'sha256':h(a.out),'pins':len(pins)}))
