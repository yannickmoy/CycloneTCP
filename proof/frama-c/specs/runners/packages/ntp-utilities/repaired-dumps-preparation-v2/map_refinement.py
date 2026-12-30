"""Fresh revision2 maps, gated on closed original attempt; no analysis invocation."""
from pathlib import Path
import argparse,hashlib,json,os,subprocess
p=argparse.ArgumentParser();p.add_argument('--evidence',type=Path,required=True);p.add_argument('--phase',choices=['prepare','formal-prepare','formal'],required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args()
e=a.evidence.resolve();here=Path(__file__).resolve().parent;package=here.parent;specs=package.parents[2];contract=specs/'contracts/packages/ntp-utilities/repaired-dumps-v2/dumps.acsl';root=e/'snapshot02/project/CycloneTCP';wrapper=package/'repaired-dumps-v1/full_runtime_capture02.py';formal=package/'repaired-dumps-formal-v2';comparison=package/'repaired-dumps-consumption-v2';launcher=package.parent/'dns-sd-lifecycle/start-stop-audit-v1'
def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def closed(path):
 assert json.loads((path/'freeze.json').read_text())['unchanged'] is True
 assert json.loads((path/'inputs-before.json').read_text())==json.loads((path/'inputs-after.json').read_text())
 assert json.loads((path/'status.json').read_text())['exit']==0
 return {'path':str(path),'before_sha256':sha(path/'inputs-before.json'),'after_sha256':sha(path/'inputs-after.json')}
prior=[closed(e/'formal-full01')]
assert len(json.loads((e/'formal01/statuses.json').read_text()))==64
trigger=e/'formal01/wp-short-packet';s=json.loads((trigger/'status.json').read_text());assert s['returncode']==4 and not s['report_exists'] and 'Duplicate definition (Definitions.Symbol:IsInit_S239)' in (trigger/'proof.log').read_text()
if a.phase=='prepare':
 full=e/'preparation-full02';out=e/'prepared02';inner=['python3','-B',str(here/'prepare.py'),'--root',str(root),'--baseline',str(e/'baseline01/run'),'--contract',str(contract),'--comparison-tools',str(comparison),'--out',str(out)]
elif a.phase=='formal-prepare':
 prior.append(closed(e/'preparation-full02'));full=e/'formal-preparation-full02';out=e/'formal-prepared02';inner=['python3','-B',str(formal/'prepare_formal.py'),'--root',str(root),'--comparison-tools',str(comparison),'--consumption',str(e/'prepared02/consumption.json'),'--baseline',str(e/'baseline01/run'),'--candidate',str(contract),'--out',str(out)]
else:
 prior.append(closed(e/'formal-preparation-full02'));full=e/'formal-full02';out=e/'formal02';inner=['python3','-B',str(formal/'replay_formal.py'),'--comparison-tools',str(comparison),'--canonical-audit',str(e/'formal-prepared02/canonical-audit.json'),'--interface-metadata',str(e/'formal-prepared02/interfaces.json'),'--consumption',str(e/'prepared02/consumption.json'),'--contexts',str(formal/'contexts.c'),'--why3',str(e/'baseline01/run/ntp__ntp_debug.c/why3.conf'),'--out',str(out)]
inputs=[here,formal,comparison,contract.parent,wrapper.parent,launcher,e/'snapshot02/project',e/'baseline01']
if a.phase!='prepare':inputs.append(e/'prepared02')
if a.phase=='formal':inputs.append(e/'formal-prepared02')
argv=['python3','-B',str(wrapper),'--root',str(root),'--out',str(full)]
for path in inputs:argv+=['--input-root',str(path)]
argv+=['--config',str(a.out.resolve()),'--',*inner]
pins={str(path):sha(path) for directory in [here,formal,comparison,contract.parent,wrapper.parent,launcher] for path in directory.rglob('*') if path.is_file()}
for path in [trigger/'status.json',trigger/'proof.log',e/'FORMAL_MAP01.json']:pins[str(path)]=sha(path)
data={'argv':argv,'inner_argv':inner,'pins':pins,'closed_prior_attempt':prior,'scope':'One bounded Packet header-extent contract refinement after the exact original fixed attempt closed. Byte extent is a changed model expression, not assumed pointer-predicate equivalence. Helpers, bodies, features, time limits and memory model unchanged; both final Eva/From and modular WP schedules required. Historical evidence remains separate.'}
if a.phase=='formal':
 result=subprocess.run([*inner,'--plan-only'],capture_output=True,text=True,check=True);data['planned_schedule']=json.loads(result.stdout);data['expected_stage_count']=64;assert len(data['planned_schedule'])==64
with a.out.open('x') as stream:json.dump(data,stream,indent=2);stream.write('\n');stream.flush();os.fsync(stream.fileno())
print(json.dumps({'map':str(a.out),'sha256':sha(a.out),'phase':a.phase,'pins':len(pins)}))
