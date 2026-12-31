"""Bind the actual mapped native output path, independent of historical basename."""
from pathlib import Path
import argparse,hashlib,json,os
p=argparse.ArgumentParser();p.add_argument('--evidence',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();e=a.evidence.resolve();here=Path(__file__).resolve().parent;wrapper=here.parents[1]/'ntp-utilities/runtime-v5/capture.py';root=e/'snapshot01/project/CycloneTCP';mapping=e/'NATIVE_MAP02.json';d=json.loads(mapping.read_text());av=d['inner_argv'];get=lambda name:Path(av[av.index(name)+1]);native=get('--out');capture=get('--runtime-before').parent
assert json.loads((capture/'status.json').read_text())['exit']==0 and json.loads((capture/'freeze.json').read_text())['unchanged']
assert not(e/'native-audit02').exists() and not(e/'native-audit-full02').exists()
inner=['python3','-B',str(here/'native_audit.py'),'--map',str(mapping),'--native',str(native),'--capture',str(capture),'--out',str(e/'native-audit02')];inputs=[here,wrapper.parent,native,capture,get('--headers').parent,get('--fixture').parent,Path(av[2]).parent,e/'prepared02',e/'baseline01'];argv=['python3','-B',str(wrapper),'--root',str(root),'--out',str(e/'native-audit-full02')]
for q in inputs:argv+=['--input-root',str(q)]
argv+=['--config',str(mapping),'--config',str(a.out.resolve()),'--why3-config',str(e/'baseline01/run/why3.conf'),'--',*inner]
h=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest();pins={str(q):h(q)for directory in inputs for q in directory.rglob('*')if q.is_file()};pins[str(mapping)]=h(mapping)
for q in here.glob('*.py'):compile(q.read_text(),str(q),'exec')
with a.out.open('x')as f:json.dump({'argv':argv,'inner_argv':inner,'pins':pins,'actual_native_output':str(native),'scope':'Actual NATIVE_MAP02 argv writes native03: inherited basename, not a third runtime attempt. This read-only audit derives output/capture from the immutable map. No output renaming, native rerun or retrospective capture claim.'},f,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
print(json.dumps({'map':str(a.out),'sha256':h(a.out),'native':str(native),'pins':len(pins)}))
