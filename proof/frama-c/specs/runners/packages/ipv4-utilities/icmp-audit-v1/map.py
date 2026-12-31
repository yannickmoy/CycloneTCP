"""Pin explicit read-only phases; captured tests are separate from target proofs."""
from pathlib import Path
import argparse,hashlib,json,os
p=argparse.ArgumentParser();p.add_argument('--evidence',type=Path,required=True);p.add_argument('--phase',choices=['controls','validation','native-audit','tests','portable-consumption'],required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();e=a.evidence.resolve();here=Path(__file__).resolve().parent;P=here.parent;root=e/'snapshot01/project/CycloneTCP';wrapper=P.parent/'ntp-utilities/runtime-v5/capture.py';candidate=here.parents[3]/'contracts/packages/ipv4-utilities/icmp-v1/dump.acsl'
inputs=[here,wrapper.parent,e/'prepared01',e/'consumption01',e/'baseline01',P/'icmp-formal-v1',P/'icmp-native-v2',P/'icmp-native-source-v1',P/'icmp-publication-v1',P/'icmp-replay-v1']
if a.phase=='controls':
 output=e/'reader-controls01';full=e/'reader-controls-full01';inner=['python3','-B',str(here/'preflight.py'),'--formal',str(e/'formal01'),'--contexts',str(P/'icmp-formal-v1/contexts.c'),'--out',str(output)];inputs+=[e/'formal01']
elif a.phase=='validation':
 output=e/'validation01';full=e/'validation-full01';inner=['python3','-B',str(here/'validate.py'),'--formal',str(e/'formal01'),'--map',str(e/'FORMAL_MAP01.json'),'--freeze',str(e/'formal-full01'),'--out',str(output)];inputs+=[e/'formal01',e/'formal-full01']
elif a.phase=='native-audit':
 output=e/'native-audit01';full=e/'native-audit-full01';inner=['python3','-B',str(here/'native_audit.py'),'--map',str(e/'NATIVE_MAP01.json'),'--native',str(e/'native01'),'--capture',str(e/'native-full01'),'--out',str(output)];inputs+=[e/'native01',e/'native-full01',e/'native-prepared02']
elif a.phase=='tests':
 output=e/'tests01';full=e/'tests-full01';inner=['python3','-B',str(P/'icmp-publication-v1/publish.py'),'tests','--root',str(root),'--evidence',str(e),'--out',str(output)]
else:
 output=e/'portable-consumption01';full=e/'portable-consumption-full01';inner=['python3','-B',str(P/'icmp-replay-v1/consume.py'),'--root',str(root),'--view',str(e/'prepared01'),'--candidate',str(candidate),'--runtime-before',str(full/'inputs-before.json'),'--out',str(output)]
argv=['python3','-B',str(wrapper),'--root',str(root),'--out',str(full)]
for d in inputs:argv+=['--input-root',str(d)]
argv+=['--config',str(a.out.resolve()),'--why3-config',str(e/'baseline01/run/why3.conf'),'--',*inner]
h=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest();pins={str(p):h(p)for d in inputs for p in d.rglob('*')if p.is_file()}
for p in [e/'FORMAL_MAP01.json',e/'CONSUMPTION_MAP01.json',candidate]:pins[str(p)]=h(p)
if a.phase=='native-audit':pins[str(e/'NATIVE_MAP01.json')]=h(e/'NATIVE_MAP01.json')
for d in [here,P/'icmp-publication-v1',P/'icmp-replay-v1']:
 for p in d.glob('*.py'):compile(p.read_text(),str(p),'exec')
with a.out.open('x')as f:json.dump({'argv':argv,'inner_argv':inner,'pins':pins,'phase':a.phase,'scope':'Read-only exact evidence processing or first contemporaneously captured policy/feature tests. No target analysis replay or inherited proof result.'},f,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
print(json.dumps({'map':str(a.out),'sha256':h(a.out),'pins':len(pins)}))
