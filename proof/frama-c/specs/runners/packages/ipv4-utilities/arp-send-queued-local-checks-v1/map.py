from pathlib import Path
import argparse,hashlib,json,os
p=argparse.ArgumentParser();p.add_argument('--evidence',type=Path,required=True);p.add_argument('--phase',choices=['tests','anchors'],required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();e=a.evidence.resolve();here=Path(__file__).resolve().parent;wrapper=here.parents[1]/'ntp-utilities/runtime-v5/capture.py';root=e/'snapshot01/project/CycloneTCP';inputs=[here,wrapper.parent];extra=[e/'ACTIVATION01.json'];full=e/(a.phase+'-full01')
if a.phase=='tests':inner=['python3','-B',str(here/'publish.py'),'tests','--root',str(root),'--evidence',str(e),'--out',str(e/'tests01')]
else:
 prior=Path(json.loads((e/'ACTIVATION01.json').read_text())['predecessor']['publication']);inputs.append(prior);extra.append(prior.parent/'PREDECESSOR_ANCHORS.json');extra += [Path(x)for x in json.loads((prior.parent/'PREDECESSOR_ANCHORS.json').read_text())['files']];inner=['python3','-B',str(here/'anchors.py'),'--evidence',str(e),'--out',str(e/'PREDECESSOR_ANCHORS.json')]
argv=['python3','-B',str(wrapper),'--root',str(root),'--out',str(full)]
for d in inputs:argv+=['--input-root',str(d)]
for f in extra:argv+=['--config',str(f)]
argv+=['--config',str(a.out.resolve()),'--why3-config',str(e/'baseline01/run/why3.conf'),'--',*inner];h=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest();pins={str(p):h(p)for d in inputs for p in d.rglob('*')if p.is_file()};pins.update({str(f):h(f)for f in extra})
for f in here.glob('*.py'):compile(f.read_text(),str(f),'exec')
with a.out.open('x')as f:json.dump({'argv':argv,'inner_argv':inner,'pins':pins,'phase':a.phase,'scope':'First contemporaneously captured private policy/feature checks or read-only predecessor anchors. No proof/native rerun, no Create seal branch invocation, no current source/contract change.'},f,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
print(json.dumps({'sha256':h(a.out),'pins':len(pins),'phase':a.phase}))
