"""Pin a fresh read-only audit/test command and its full runtime/input capture."""
from pathlib import Path
import argparse,hashlib,json,os
p=argparse.ArgumentParser();p.add_argument('--evidence',type=Path,required=True);p.add_argument('--phase',choices=['native-audit','native-attribution','reader-controls','validation','tests'],required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();e=a.evidence.resolve();here=Path(__file__).resolve().parent;packages=here.parent;root=e/'snapshot01/project/CycloneTCP';audit=packages/'structural-dump-audit-v3';publication=packages/'structural-dump-publication-v1';wrapper=packages/'runtime-v5/capture.py'
inputs=[here,audit,wrapper.parent,e/'prepared01',e/'consumption02',e/'formal-prepared01',e/'baseline01']
if a.phase=='native-audit':
 inner=['python3','-B',str(audit/'native_audit.py'),'--map',str(e/'NATIVE_MAP01.json'),'--native',str(e/'native01'),'--capture',str(e/'native-full01'),'--out',str(e/'native-audit01')];inputs += [packages/'structural-dump-native-v1',e/'native01',e/'native-full01',e/'native-prepared01']
elif a.phase=='native-attribution':
 inner=['python3','-B',str(audit/'native_attribution_check.py'),'--audit',str(e/'native-audit01/result.json'),'--out',str(e/'native-attribution01')];inputs += [e/'native-audit01',e/'native-audit-full01',e/'native01',packages/'structural-dump-native-v1']
elif a.phase=='reader-controls':
 inner=['python3','-B',str(audit/'preflight.py'),'--out',str(e/'reader-controls01'),'--formal',str(e/'formal01'),'--contexts',str(packages/'structural-dump-formal-v1/contexts.c')];inputs += [e/'formal01',packages/'structural-dump-formal-v1']
elif a.phase=='validation':
 inner=['python3','-B',str(audit/'validate.py'),'--formal',str(e/'formal01'),'--map',str(e/'FORMAL_MAP01.json'),'--out',str(e/'validation01'),'--freeze',str(e/'formal-full01')];inputs += [e/'formal01',e/'formal-full01',packages/'structural-dump-formal-v1']
else:
 inner=['python3','-B',str(publication/'publish.py'),'tests','--root',str(root),'--evidence',str(e),'--out',str(e/'tests01')];inputs += [publication]
full=e/(a.phase+'-full01');argv=['python3','-B',str(wrapper),'--root',str(root),'--out',str(full)]
for path in inputs:argv+=['--input-root',str(path)]
argv+=['--config',str(e/'FORMAL_MAP01.json'),'--config',str(e/'NATIVE_MAP01.json'),'--config',str(e/'consumption02/consumption.json'),'--config',str(a.out.resolve()),'--why3-config',str(e/'baseline01/run/why3.conf'),'--',*inner]
def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
pins={str(path):sha(path) for directory in inputs for path in directory.rglob('*') if path.is_file()}
for name in ['NATIVE_MAP01.json','FORMAL_MAP01.json','consumption02/consumption.json']:
 path=e/name;pins[str(path)]=sha(path)
for path in [*audit.glob('*.py'),*publication.glob('*.py'),*here.glob('*.py')]:compile(path.read_text(),str(path),'exec')
data={'argv':argv,'inner_argv':inner,'pins':pins,'phase':a.phase,'producer':{'path':str(Path(__file__).resolve()),'sha256':sha(Path(__file__))},'scope':'Read-only exact native/report validation or first local policy/feature tests under prospective contemporaneous full capture. No synthetic target reports or proof reruns.'}
with a.out.open('x') as stream:json.dump(data,stream,indent=2);stream.write('\n');stream.flush();os.fsync(stream.fileno())
print(json.dumps({'map':str(a.out),'sha256':sha(a.out),'pins':len(pins)}))
