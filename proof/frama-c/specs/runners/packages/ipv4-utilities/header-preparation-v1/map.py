"""Pin initial enabled-profile setup only; no WP/Eva/native program execution."""
from pathlib import Path
import argparse,hashlib,json,os
p=argparse.ArgumentParser();p.add_argument('--evidence',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();e=a.evidence.resolve();here=Path(__file__).resolve().parent;root=e/'snapshot01/project/CycloneTCP';wrapper=here.parents[1]/'ntp-utilities/runtime-v5/capture.py';candidate=here.parents[3]/'contracts/packages/ipv4-utilities/header-v2/dump.acsl';assert wrapper.is_file()and candidate.is_file();full=e/'preparation-full01'
inner=['python3','-B',str(here/'prepare.py'),'--root',str(root),'--baseline',str(e/'baseline01/run'),'--contract',str(candidate),'--out',str(e/'prepared01'),'--runtime-before',str(full/'inputs-before.json')]
inputs=[here,wrapper.parent,candidate.parent,e/'baseline01'];argv=['python3','-B',str(wrapper),'--root',str(root),'--out',str(full)]
for path in inputs:argv+=['--input-root',str(path)]
argv+=['--config',str(e/'ACTIVATION01.json'),'--config',str(a.out.resolve()),'--why3-config',str(e/'baseline01/run/why3.conf'),'--',*inner]
def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
pins={str(path):sha(path)for directory in inputs for path in directory.rglob('*')if path.is_file()}
for path in [e/'ACTIVATION01.json',e/'snapshot01/READY.json',root/'ipv4/ipv4.c',root/'ipv4/ipv4.h',root.parent/'Common/os_port_none.c',root.parent/'Common/cpu_endian.c',root/'proof/frama-c/specs/tools/runtime_inputs.py',root/'proof/frama-c/specs/tools/import_contracts.py',root/'proof/frama-c/specs/contracts/catalog.json']:pins[str(path)]=sha(path)
for path in here.glob('*.py'):compile(path.read_text(),str(path),'exec')
with a.out.open('x')as f:json.dump({'argv':argv,'inner_argv':inner,'pins':pins,'producer':{'path':str(Path(__file__).resolve()),'sha256':sha(Path(__file__))},'planned_commands':['frama-c -print-share-path','GCC actual-M profile dependency discovery','GCC strict profile syntax/layout checks','Frama reference zero-goal default-print/audit','Frama bare zero-goal default-print/audit','Frama imported zero-goal default-print/audit'],'scope':'Initial original-body enabled IPv4 header logger preparation only. Exact command arguments are saved immediately before each compiler invocation by this pinned producer. Inner generated-input capture precedes all five compilers; outer source/runtime capture covers existing inputs. Native actual-M closure must match outer or generated-before manifest before strict compilation. No target proof, network provider or source repair.'},f,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
print(json.dumps({'map':str(a.out),'sha256':sha(a.out),'pins':len(pins)}))
