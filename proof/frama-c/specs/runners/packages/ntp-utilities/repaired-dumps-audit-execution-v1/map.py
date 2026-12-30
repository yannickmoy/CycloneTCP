"""Create explicit closed-phase read-only validation maps."""
from pathlib import Path
import argparse,hashlib,json,os
p=argparse.ArgumentParser();p.add_argument('--evidence',type=Path,required=True);p.add_argument('--phase',choices=['formal01','formal02','native03'],required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();e=a.evidence.resolve();here=Path(__file__).resolve().parent;package=here.parent;wrapper=package/'repaired-dumps-v1/full_runtime_capture02.py';launcher=package.parent/'dns-sd-lifecycle/start-stop-audit-v1';root=e/'snapshot02/project/CycloneTCP'
def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def closed(path):
 assert json.loads((path/'freeze.json').read_text())['unchanged'] is True
 assert json.loads((path/'inputs-before.json').read_text())==json.loads((path/'inputs-after.json').read_text())
 assert json.loads((path/'status.json').read_text())['exit']==0
if a.phase.startswith('formal'):
 version=a.phase[-2:];capture=e/('formal-full'+version);closed(capture);assert len(json.loads((e/a.phase/'statuses.json').read_text()))==64
 tools=package/'repaired-dumps-audit-v2';phase_map=e/('FORMAL_MAP'+version+'.json');output=e/('validation'+version);full=e/('validation-full'+version)
 inner=['python3','-B',str(tools/'validate.py'),'--formal',str(e/a.phase),'--map',str(phase_map),'--freeze',str(capture),'--out',str(output)]
 roots=[here,tools,package/('repaired-dumps-formal-v'+str(int(version))),package/'repaired-dumps-consumption-v2',e/a.phase,capture,e/('prepared'+version),e/('formal-prepared'+version),e/'baseline01',root.parent]
else:
 capture=e/'native-full03';closed(capture);tools=package/'repaired-dumps-native-audit-v1';phase_map=e/'NATIVE_MAP03.json';output=e/'native-audit03';full=e/'native-audit-full03'
 inner=['python3','-B',str(tools/'audit.py'),'--map',str(phase_map),'--native',str(e/'native03'),'--capture',str(capture),'--out',str(output)]
 roots=[here,tools,package/'repaired-dumps-native-v3',package/'repaired-dumps-native-v2',e/'native03',capture,e/'native-prepared02',e/'prepared01',e/'baseline01',root.parent]
roots += [wrapper.parent,launcher]
argv=['python3','-B',str(wrapper),'--root',str(root),'--out',str(full)]
for path in roots:argv+=['--input-root',str(path)]
argv+=['--config',str(a.out.resolve()),'--config',str(phase_map),'--',*inner]
pins={str(path):sha(path) for directory in [here,tools,wrapper.parent,launcher] for path in directory.rglob('*') if path.is_file()};pins[str(phase_map)]=sha(phase_map)
with a.out.open('x') as stream:json.dump({'argv':argv,'inner_argv':inner,'pins':pins,'scope':'Read-only exact completed phase inspection. Failed/empty/timeout exports remain distinct, without historical outcome substitution or acceptance.'},stream,indent=2);stream.write('\n');stream.flush();os.fsync(stream.fileno())
print(json.dumps({'map':str(a.out),'sha256':sha(a.out),'phase':a.phase}))
