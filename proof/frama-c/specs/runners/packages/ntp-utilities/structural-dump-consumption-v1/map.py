from pathlib import Path
import argparse,hashlib,json,subprocess,os
p=argparse.ArgumentParser();p.add_argument('--evidence',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args()
e=a.evidence.resolve();here=Path(__file__).resolve().parent;P=here.parent;root=e/'snapshot01/project/CycloneTCP';wrapper=P/'runtime-v5/capture.py'
inner=['python3','-B',str(here/'continue_setup.py'),'--root',str(root),'--prepared',str(e/'prepared01'),'--previous-capture',str(e/'preparation-full01'),'--predecessor',str(P/'structural-dump-preparation-v1/prepare.py'),'--baseline',str(e/'baseline01/run'),'--out',str(e/'consumption02')]
planned=json.loads(subprocess.check_output([*inner,'--plan-only'],cwd=root,text=True));assert len(planned)==3
inputs=[here,wrapper.parent,P/'structural-dump-preparation-v1',e/'prepared01',e/'preparation-full01',e/'baseline01']
argv=['python3','-B',str(wrapper),'--root',str(root),'--out',str(e/'consumption-full02')]
for path in inputs:argv+=['--input-root',str(path)]
argv+=['--config',str(a.out.resolve()),'--why3-config',str(e/'baseline01/run/why3.conf'),'--',*inner]
def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
pins={str(path):sha(path) for directory in inputs for path in directory.rglob('*') if path.is_file()}
for path in here.glob('*.py'):compile(path.read_text(),str(path),'exec')
data={'argv':argv,'inner_argv':inner,'pins':pins,'planned_commands':planned,'scope':'Three fresh zero-goal default-print diagnostics only. Preserve the completed full-print attempt and all unchanged source/helper/model clauses. Failure capture is explicitly checked by the continuation, not accepted as a successful proof phase.','producer':{'path':str(Path(__file__).resolve()),'sha256':sha(Path(__file__))}}
with a.out.open('x') as stream:json.dump(data,stream,indent=2);stream.write('\n');stream.flush();os.fsync(stream.fileno())
print(json.dumps({'map':str(a.out),'sha256':sha(a.out),'pins':len(pins),'commands':len(planned)}))
