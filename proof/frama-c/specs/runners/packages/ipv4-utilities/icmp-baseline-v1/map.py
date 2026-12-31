"""Pin a fresh original ambient-profile diagnostic; enabled logger profile is separate."""
from pathlib import Path
import argparse,hashlib,json,os
p=argparse.ArgumentParser();p.add_argument('--evidence',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();e=a.evidence.resolve();here=Path(__file__).resolve().parent;root=e/'snapshot01/project/CycloneTCP';wrapper=here.parents[1]/'ntp-utilities/runtime-v5/capture.py';assert wrapper.is_file()
inner=['python3','-B',str(here/'baseline.py'),'--root',str(root),'--target','icmpDumpEchoMessage','--target','icmpDumpErrorMessage','--out',str(e/'baseline01')]
argv=['python3','-B',str(wrapper),'--root',str(root),'--out',str(e/'baseline-full01'),'--input-root',str(here),'--input-root',str(wrapper.parent),'--config',str(e/'ACTIVATION01.json'),'--config',str(e/'snapshot01/READY.json'),'--config',str(a.out.resolve()),'--',*inner]
def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
pins={str(path):sha(path)for directory in [here,wrapper.parent]for path in directory.rglob('*')if path.is_file()}
for path in [e/'ACTIVATION01.json',e/'snapshot01/READY.json',root/'ipv4/icmp.c',root/'ipv4/icmp.h',root/'proof/frama-c/specs/tools/runtime_inputs.py',root/'proof/frama-c/specs/contracts/catalog.json']:pins[str(path)]=sha(path)
for path in here.glob('*.py'):compile(path.read_text(),str(path),'exec')
with a.out.open('x')as f:json.dump({'argv':argv,'inner_argv':inner,'pins':pins,'producer':{'path':str(Path(__file__).resolve()),'sha256':sha(Path(__file__))},'scope':'Fixed15s original ambient profile only, not an enabled logger certificate. Actual trace macros must be measured and explicit enabled-body profile prepared separately before substantive analysis.'},f,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
print(json.dumps({'map':str(a.out),'sha256':sha(a.out),'pins':len(pins)}))
