"""Pin native profile diagnostics and original-body zero-goal Importer preparation."""
from pathlib import Path
import argparse,json,hashlib,os
p=argparse.ArgumentParser();p.add_argument('--evidence',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();e=a.evidence.resolve();here=Path(__file__).resolve().parent;root=e/'snapshot01/project/CycloneTCP';wrapper=here.parents[1]/'ntp-utilities/runtime-v5/capture.py';candidate=here.parents[3]/'contracts/packages/ipv4-utilities/arp-add-static-entry-v2';full=e/'preparation-full02'
assert json.loads((e/'domain-pilot-full01/status.json').read_text())['exit']==0 and json.loads((e/'domain-pilot-full01/freeze.json').read_text())['unchanged']
assert json.loads((e/'baseline-full01/status.json').read_text())['exit']==0 and json.loads((e/'baseline-full01/freeze.json').read_text())['unchanged']
inner=['python3','-B',str(here/'prepare.py'),'--root',str(root),'--baseline',str(e/'baseline01/run'),'--template',str(candidate/'add.acsl.in'),'--runtime-before',str(full/'inputs-before.json'),'--out',str(e/'prepared02')]
inputs=[here,wrapper.parent,candidate,e/'baseline01'];argv=['python3','-B',str(wrapper),'--root',str(root),'--out',str(full)]
for d in inputs:argv+=['--input-root',str(d)]
argv+=['--config',str(a.out.resolve()),'--why3-config',str(e/'baseline01/run/why3.conf'),'--',*inner]
h=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest();pins={str(p):h(p)for d in inputs for p in d.rglob('*')if p.is_file()}
for p in [e/'ACTIVATION01.json',e/'snapshot01/READY.json',root/'proof/frama-c/specs/contracts/catalog.json',root/'proof/frama-c/models/snmp_boot_clock.h',root/'proof/frama-c/specs/contracts/CycloneTCP/proof/frama-c/models/snmp_boot_clock.h.acsl.in',here.parents[7]/'LEANin/SKILL.md',here.parents[7]/'LEANin/references/shared-contracts.md',here.parents[7]/'LEANin/references/external-contract-sources.md']:pins[str(p)]=h(p)
for item in json.loads((candidate/'dependencies.json').read_text())['candidate_alternatives'].values():
 rel=Path(item['package_relative']);assert not rel.is_absolute() and '..'not in rel.parts;path=(candidate.parent/rel).resolve();assert path.is_relative_to(candidate.parent.resolve()) and h(path)==item['sha256'];pins[str(path)]=item['sha256']
for item in json.loads((candidate/'dependencies.json').read_text())['predecessors'].values():
 rel=Path(item['package_relative']);assert not rel.is_absolute()and '..'not in rel.parts;path=(candidate.parent/rel).resolve();assert path.is_relative_to(candidate.parent.resolve())and h(path)==item['sha256'];pins[str(path)]=item['sha256']
# Pin membership as well as current bytes for every explicit metadata/source input.
for path in pins:
 if path not in argv:argv[argv.index('--'):argv.index('--')]=['--config',path]
for p in here.glob('*.py'):compile(p.read_text(),str(p),'exec')
with a.out.open('x')as f:json.dump({'argv':argv,'inner_argv':inner,'pins':pins,'scope':'Corrected three-clause NULL-MAC guard; original bare forest retains original C/H requirements; ten actual units preserve all original C/H/loops and existing strong helper domains. General pending/formatting/ownership/callback effects remain open. Three fresh native M/macros/strict checks and three zero-goal reference/bare/imported parses. Existing canonical clock clauses reused under measured guard; no proof-header providers, model/body changes or proof claim. Selected actual clock/free bodies remain available for later independent/Eva assessment.'},f,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
print(json.dumps({'map':str(a.out),'sha256':h(a.out),'pins':len(pins)}))
