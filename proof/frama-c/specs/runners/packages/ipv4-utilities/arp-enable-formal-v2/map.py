"""Pin explicit original-body preparation or fresh two-mode assessment paths."""
from pathlib import Path
import argparse,hashlib,json,os,subprocess
p=argparse.ArgumentParser();p.add_argument('--evidence',type=Path,required=True);p.add_argument('--phase',choices=['prepare','formal'],required=True);p.add_argument('--tag',default='01');p.add_argument('--consumption',type=Path);p.add_argument('--readiness',type=Path);p.add_argument('--out',type=Path,required=True);a=p.parse_args();assert a.tag.isdigit()
e=a.evidence.resolve();here=Path(__file__).resolve().parent;wrapper=here.parents[1]/'ntp-utilities/runtime-v5/capture.py';consumption=(a.consumption or e/'consumption01/consumption.json').resolve();c=json.loads(consumption.read_text());root=Path(c['root']);view=Path(c['view']);candidate=Path(c['sidecar']);comparison=here.parents[1]/'ntp-utilities/structural-dump-consumption-v1';readiness=(a.readiness or e/('formal-readiness'+a.tag)).resolve();why3=e/'baseline01/run/why3.conf';template=Path(json.loads((view/'reference-addition.json').read_text())['template']);full=e/(('formal-readiness-full'if a.phase=='prepare'else'formal-full')+a.tag)
if a.phase=='prepare':inner=['python3','-B',str(here/'prepare_formal.py'),'--comparison-tools',str(comparison),'--root',str(root),'--consumption',str(consumption),'--baseline',str(e/'baseline01/run'),'--candidate',str(candidate),'--runtime-before',str(full/'inputs-before.json'),'--out',str(readiness)]
else:inner=['python3','-B',str(here/'replay_formal.py'),'--comparison-tools',str(comparison),'--canonical-audit',str(readiness/'canonical-audit.json'),'--interface-metadata',str(readiness/'interfaces.json'),'--consumption',str(consumption),'--controls',str(readiness/'controls/controls.json'),'--why3',str(why3),'--out',str(e/('formal'+a.tag))]
inputs=[here,wrapper.parent,view,comparison,e/'baseline01',consumption.parent,template.parent]
if a.phase=='formal':inputs.append(readiness)
argv=['python3','-B',str(wrapper),'--root',str(root),'--out',str(full)]
for d in inputs:argv+=['--input-root',str(d)]
argv+=['--config',str(a.out.resolve()),'--why3-config',str(why3),'--',*inner]
h=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest();pins={str(p):h(p)for d in inputs for p in d.rglob('*')if p.is_file()}
for p in here.glob('*.py'):compile(p.read_text(),str(p),'exec')
planned=None
if a.phase=='formal':
 result=subprocess.run(inner+['--plan-only'],cwd=root,text=True,capture_output=True,check=True);planned=json.loads(result.stdout);assert len(planned)==65 and len({r['name']for r in planned})==65
with a.out.open('x')as f:json.dump({'argv':argv,'inner_argv':inner,'pins':pins,'planned':planned,'scope':'Actual clock/lock/cleanup helper checks, general Enable primary plus absent/enabling/disabling behavior and constructed API contexts (no located direct production caller). Six zero-goal consumption checks include five isolated requirement-removal controls. Fresh fixed65 assessment; existing helper contracts independently checked against actual bodies, no inherited closure, successful provider or clock-value equality bridge. Original target terminates-false/exits-true retained. Source/template/runtime inputs frozen; old diagnostics remain separate.'},f,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
print(json.dumps({'map':str(a.out),'sha256':h(a.out),'pins':len(pins),'stages':len(planned)if planned else None}))
