"""Pin captured tests and one-shot local publication after closed validation."""
from pathlib import Path
import argparse,hashlib,json,os
p=argparse.ArgumentParser();p.add_argument('--root',type=Path,required=True);p.add_argument('--evidence',type=Path,required=True);p.add_argument('--delivery',type=Path,required=True);a=p.parse_args();here=Path(__file__).resolve().parent;package=here.parent;specs=package.parents[2];e=a.evidence.resolve();root=a.root.resolve();wrapper=package/'repaired-dumps-v1/full_runtime_capture02.py';launcher=package.parent/'dns-sd-lifecycle/start-stop-audit-v1';scope=here/'FINAL_SCOPE.md';assert scope.is_file() and 'PENDING' not in scope.read_text()
def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def save(path,data):
 with path.open('x') as stream:json.dump(data,stream,indent=2);stream.write('\n');stream.flush();os.fsync(stream.fileno())
assets=sorted(x for x in package.glob('repaired-dumps-*') if x.is_dir())+[package/'snapshot-v2',package/'successors-source-v1',launcher]+sorted((specs/'contracts/packages/ntp-utilities').glob('repaired-dumps-*'))
pins={str(path):sha(path) for directory in assets for path in directory.rglob('*') if path.is_file()}
for path in [e/'validation01/result.json',e/'validation03/result.json',e/'native-audit03/result.json',e/'PREDECESSOR_ANCHORS.json',e/'refinement-diagnostic01/result.json']:pins[str(path)]=sha(path)
for name in ['validation-full01','validation-full03','native-audit-full03','refinement-diagnostic-full01']:
 directory=e/name;assert json.loads((directory/'status.json').read_text())['exit']==0;assert json.loads((directory/'freeze.json').read_text())['unchanged'] is True;assert json.loads((directory/'inputs-before.json').read_text())==json.loads((directory/'inputs-after.json').read_text())
testmap=e/'TESTS_MAP01.json';inner=['python3','-B',str(here/'publish.py'),'tests','--root',str(root),'--evidence',str(e),'--out',str(e/'tests01')];argv=['python3','-B',str(wrapper),'--root',str(root),'--out',str(e/'tests-full01')]
for directory in [here,wrapper.parent,launcher,root.parent]:argv+=['--input-root',str(directory)]
argv+=['--config',str(testmap),'--',*inner];save(testmap,{'argv':argv,'inner_argv':inner,'pins':pins,'scope':'First contemporaneously captured31 policy+15feature tests; no proof/native rerun.'})
argv=['python3','-B',str(here/'publish.py'),'seal','--root',str(root),'--evidence',str(e),'--out',str(e/'publication01'),'--scope',str(scope),'--delivery',str(a.delivery.resolve())]
for directory in assets:argv+=['--assets',str(directory)]
save(e/'PUBLICATION_MAP01.json',{'argv':argv,'pins':pins,'scope':'One-shot local self-review after tests close. Launch receipt MUST be outside evidence raw root to avoid a post-seal controller-status mutation. No acceptance or full-function proof promotion.','reviewed':False,'accepted':False,'certified':False})
print(json.dumps({'assets':len(pins),'tests_map_sha256':sha(testmap),'publication_map_sha256':sha(e/'PUBLICATION_MAP01.json')}))
