"""Pin fresh read-only readers/tests with exact task assets and external outputs."""
from pathlib import Path
import argparse,hashlib,json,os
p=argparse.ArgumentParser();p.add_argument('--evidence',type=Path,required=True);p.add_argument('--phase',choices=['native-audit','reader-controls','validation','tests'],required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();e=a.evidence.resolve();here=Path(__file__).resolve().parent;P=here.parent;root=e/'snapshot01/project/CycloneTCP';audit=P/'header-audit-v1';publication=P/'header-publication-v1';wrapper=P.parent/'ntp-utilities/runtime-v5/capture.py'
inputs=[here,audit,wrapper.parent,e/'prepared01',e/'formal-readiness01',e/'formal-readiness03',e/'baseline01']
if a.phase=='native-audit':
 inner=['python3','-B',str(audit/'native_audit.py'),'--map',str(e/'NATIVE_MAP02.json'),'--native',str(e/'native02'),'--capture',str(e/'native-full02'),'--out',str(e/'native-audit01')];inputs += [P/'header-native-v4',e/'native02',e/'native-full02',e/'native-fixture-prepared04']
elif a.phase=='reader-controls':
 inner=['python3','-B',str(audit/'preflight.py'),'--out',str(e/'reader-controls01'),'--formal',str(e/'formal01'),'--contexts',str(P/'header-formal-v3/contexts.c')];inputs += [e/'formal01',P/'header-formal-v3']
elif a.phase=='validation':
 inner=['python3','-B',str(audit/'validate.py'),'--formal',str(e/'formal01'),'--map',str(e/'FORMAL_MAP01.json'),'--out',str(e/'validation01'),'--freeze',str(e/'formal-full01')];inputs += [e/'formal01',e/'formal-full01',P/'header-formal-v3']
else:
 inner=['python3','-B',str(publication/'publish.py'),'tests','--root',str(root),'--evidence',str(e),'--out',str(e/'tests01')];inputs += [publication]
full=e/(a.phase+'-full01');argv=['python3','-B',str(wrapper),'--root',str(root),'--out',str(full)]
for x in inputs:argv+=['--input-root',str(x)]
argv+=['--config',str(e/'FORMAL_MAP01.json'),'--config',str(e/'NATIVE_MAP02.json'),'--config',str(a.out.resolve()),'--why3-config',str(e/'baseline01/run/why3.conf'),'--',*inner]
h=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest();pins={str(p):h(p)for d in inputs for p in d.rglob('*')if p.is_file()}
for name in ['NATIVE_MAP02.json','FORMAL_MAP01.json','prepared01/consumption.json']:pins[str(e/name)]=h(e/name)
for p in [*here.glob('*.py'),*audit.glob('*.py'),*publication.glob('*.py')]:compile(p.read_text(),str(p),'exec')
with a.out.open('x')as f:json.dump({'argv':argv,'inner_argv':inner,'pins':pins,'phase':a.phase,'scope':'Read-only strict native/report validation or first local31policy15feature tests under prospective contemporaneous full capture. No proof/native reruns or synthetic proof results.'},f,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
print(json.dumps({'map':str(a.out),'sha256':h(a.out),'pins':len(pins)}))
