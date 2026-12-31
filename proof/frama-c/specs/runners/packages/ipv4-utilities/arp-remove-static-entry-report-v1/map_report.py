"""Pin a fresh read-only report aggregation under the full runtime capture."""
from pathlib import Path
import argparse,hashlib,json,os
p=argparse.ArgumentParser();p.add_argument('--evidence',type=Path,required=True);p.add_argument('--scope',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();e=a.evidence.resolve();here=Path(__file__).resolve().parent;wrapper=here.parents[1]/'ntp-utilities/runtime-v5/capture.py';root=e/'snapshot01/project/CycloneTCP'
files={'validation':e/'validation01/result.json','native-audit':e/'native-audit02/result.json','native-map':e/'NATIVE_MAP02.json','consumption':e/'consumption02/consumption.json','selection':e/'selection-audit01/result.json','initial':e/'validation-initial01/result.json','scope':a.scope.resolve()}
inner=['python3','-B',str(here/'report.py')]
for key,value in files.items():inner+=['--'+key,str(value)]
inner+=['--out',str(e/'final-report01')]
argv=['python3','-B',str(wrapper),'--root',str(root),'--out',str(e/'final-report-full01'),'--input-root',str(here),'--input-root',str(wrapper.parent)]
for value in files.values():argv+=['--config',str(value)]
argv+=['--config',str(a.out.resolve()),'--why3-config',str(e/'baseline01/run/why3.conf'),'--',*inner]
h=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest();pins={str(p):h(p)for d in [here,wrapper.parent]for p in d.rglob('*')if p.is_file()};pins.update({str(f):h(f)for f in files.values()})
for phase in ['validation-full01','native-audit-full02','selection-audit-full01','validation-initial-full01','consumption-full02']:
 d=e/phase;assert json.loads((d/'freeze.json').read_text())['unchanged'] and json.loads((d/'status.json').read_text())['exit']==0
 for name in ['freeze.json','status.json']:pins[str(d/name)]=h(d/name)
for q in here.glob('*.py'):compile(q.read_text(),str(q),'exec')
with a.out.open('x')as f:json.dump({'argv':argv,'inner_argv':inner,'pins':pins,'scope':'Read-only final evidence aggregation with exact diagnostic/independent/combined/native/control scopes; no analysis execution.'},f,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
print(json.dumps({'map':str(a.out),'sha256':h(a.out),'pins':len(pins)}))
