"""Fresh native preparation/execution maps, with exact actual source/header bindings."""
from pathlib import Path
import argparse,hashlib,json,subprocess,os
p=argparse.ArgumentParser();p.add_argument('--evidence',type=Path,required=True);p.add_argument('--phase',choices=['preparation','execution'],required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();e=a.evidence.resolve();here=Path(__file__).resolve().parent
root=e/'snapshot01/project/CycloneTCP';candidate=e/'prepared01/candidate/CycloneTCP';base=e/'baseline01/run/ntp__ntp_debug.c';full=e/('native-preparation-full01' if a.phase=='preparation' else 'native-full01');output=e/('native-prepared01' if a.phase=='preparation' else 'native01');wrapper=here.parent/'runtime-v5/capture.py'
inner=['python3','-B',str(here/'replay_native.py'),'--original',str(root),'--candidate',str(candidate),'--native-command',str(base/'native-command.txt'),'--fixture',str(here/'native.c'),'--out',str(output),'--runtime-before',str(full/'inputs-before.json')]
if a.phase=='preparation':inner+=['--prepare-only']
else:inner+=['--headers',str(e/'native-prepared01/headers.json')]
planned=subprocess.run([*inner,'--plan-only'],capture_output=True,text=True,check=True);rows=json.loads(planned.stdout)
for path in here.glob('*.py'):compile(path.read_text(),str(path),'exec')
inputs=[here,wrapper.parent,e/'prepared01',e/'baseline01']
if a.phase=='execution':inputs.append(e/'native-prepared01')
argv=['python3','-B',str(wrapper),'--root',str(root),'--out',str(full)]
for path in inputs:argv+=['--input-root',str(path)]
argv+=['--config',str(a.out.resolve()),'--why3-config',str(e/'baseline01/run/why3.conf'),'--',*inner]
def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
pins={str(path):sha(path) for directory in inputs for path in directory.rglob('*') if path.is_file()}
for source in ['ntp/ntp_debug.c','ntp/ntp_debug.h','ntp/ntp_common.h','../Common/os_port_none.c','../Common/cpu_endian.c','../Common/debug.c']:
 for project in [root,candidate]:
  path=(project/source).resolve();pins[str(path)]=sha(path)
data={'argv':argv,'inner_argv':inner,'pins':pins,'planned_commands':rows,'phase':a.phase,'producer':{'path':str(Path(__file__).resolve()),'sha256':sha(Path(__file__))},'scope':'Four actual source bodies and real libc. Predicted4x146 positive observations and20 abort controls, not outcomes. Native stream reassignment and byte-backed casts are measured compiler/ABI observations. Native poison is not Eva uninitialized storage. Actual Extension and Extensions callers check exact complete output and finite input frame. Structural byte formatting only; no cryptographic operation or claim. No provider replacements. ActualM and post-link ELF dependencies must be captured before execution.'}
with a.out.open('x') as stream:json.dump(data,stream,indent=2);stream.write('\n');stream.flush();os.fsync(stream.fileno())
print(json.dumps({'map':str(a.out),'sha256':sha(a.out),'commands':len(rows),'pins':len(pins)}))
