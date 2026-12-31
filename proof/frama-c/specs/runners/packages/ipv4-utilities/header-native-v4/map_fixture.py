from pathlib import Path
import argparse,json,hashlib,subprocess,os
p=argparse.ArgumentParser();p.add_argument('--evidence',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();e=a.evidence.resolve();here=Path(__file__).resolve().parent;root=e/'snapshot01/project/CycloneTCP';wrapper=here.parents[1]/'ntp-utilities/runtime-v5/capture.py';full=e/'native-fixture-full04';inner=['python3','-B',str(here/'fixture_preparation.py'),'--evidence',str(e),'--out',str(e/'native-fixture-prepared04'),'--runtime-before',str(full/'inputs-before.json')];r=subprocess.run(inner+['--plan-only'],capture_output=True,text=True,check=True);rows=json.loads(r.stdout)
assert json.loads((e/'native-full01/freeze.json').read_text())['unchanged']and json.loads((e/'native-full01/status.json').read_text())['exit']==1
inputs=[here,here.parent/'header-native-source-v3',wrapper.parent,e/'native-prepared03',e/'prepared01',e/'baseline01',e/'native01'];argv=['python3','-B',str(wrapper),'--root',str(root),'--out',str(full)]
for x in inputs:argv+=['--input-root',str(x)]
argv+=['--config',str(a.out.resolve()),'--why3-config',str(e/'baseline01/run/why3.conf'),'--',*inner];h=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest();pins={str(p):h(p)for d in inputs for p in d.rglob('*')if p.is_file()}
for p in here.glob('*.py'):compile(p.read_text(),str(p),'exec')
with a.out.open('x')as f:json.dump({'argv':argv,'inner_argv':inner,'pins':pins,'planned_commands':rows,'scope':'Control4-only fixture correction.16 actual-M/optimized strict compile/preprocess checks, no analysis/link/program. Prior native01 failed before link; retained unchanged units explicitly source-bound.'},f,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
print(json.dumps({'map':str(a.out),'sha256':h(a.out),'commands':len(rows)}))
