"""Pin readiness or the fixed initial assessment, with exact source/profile/argv."""
from pathlib import Path
import argparse,hashlib,importlib.util,json,os
p=argparse.ArgumentParser();p.add_argument('--evidence',type=Path,required=True);p.add_argument('--phase',choices=['readiness','assess'],required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();e=a.evidence.resolve();here=Path(__file__).resolve().parent;wrapper=here.parents[1]/'ntp-utilities/runtime-v5/capture.py';root=e/'snapshot01/project/CycloneTCP';consumption=e/'consumption01/consumption.json';why3=e/'baseline01/run/why3.conf';ready=e/'assess-readiness01';full=e/('assess-readiness-full01'if a.phase=='readiness'else'assess-full01');inputs=[here,wrapper.parent,e/'prepared01',e/'consumption01',e/'baseline01',here.parents[3]/'contracts/packages/ipv4-utilities/arp-remove-static-entry-v1'];planned=[]
if a.phase=='readiness':inner=['python3','-B',str(here/'prepare.py'),'--consumption',str(consumption),'--why3',str(why3),'--runtime-before',str(full/'inputs-before.json'),'--out',str(ready)]
else:
 assert json.loads((e/'assess-readiness-full01/status.json').read_text())['exit']==0 and json.loads((e/'assess-readiness-full01/freeze.json').read_text())['unchanged'];inputs.append(ready);inner=['python3','-B',str(here/'replay.py'),'--consumption',str(consumption),'--why3',str(why3),'--canonical-audit',str(ready/'canonical-audit.json'),'--metadata',str(ready/'interfaces.json'),'--out',str(e/'assess01')]
 spec=importlib.util.spec_from_file_location('bound_assess',here/'replay.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);planned=m.schedule(argparse.Namespace(consumption=consumption,why3=why3,out=e/'assess01'));assert len(planned)==30
argv=['python3','-B',str(wrapper),'--root',str(root),'--out',str(full)]
for d in inputs:argv+=['--input-root',str(d)]
argv+=['--config',str(a.out.resolve()),'--why3-config',str(why3),'--',*inner];h=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest();pins={str(p):h(p)for d in inputs for p in d.rglob('*')if p.is_file()}
for p in here.glob('*.py'):compile(p.read_text(),str(p),'exec')
with a.out.open('x')as f:json.dump({'argv':argv,'inner_argv':inner,'planned':planned,'pins':pins,'phase':a.phase,'scope':'Initial source-bound canonical preparation or fixed30-stage dependency-first assessment:2parses,7independent helpers,14candidate and4original Eva/From,2combined,1independent target. Fixed90s/1s/par1. All incomplete/Dead/helper/domain outcomes retained; no prior proof transfer.'},f,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
print(json.dumps({'map':str(a.out),'sha256':h(a.out),'pins':len(pins),'stages':len(planned)}))
