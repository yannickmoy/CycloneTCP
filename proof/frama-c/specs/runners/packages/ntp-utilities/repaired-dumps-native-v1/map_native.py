"""Pin a fresh preparation or execution plan without running its commands."""
from pathlib import Path
import argparse, hashlib, json, os, subprocess

p=argparse.ArgumentParser()
p.add_argument('--evidence',type=Path,required=True)
p.add_argument('--out',type=Path,required=True)
p.add_argument('--phase',choices=['preparation','execution'],required=True)
a=p.parse_args(); e=a.evidence.resolve(); here=Path(__file__).resolve().parent
root=e/'snapshot02/project/CycloneTCP'
candidate=e/'prepared01/candidate/CycloneTCP'
base=e/'baseline01/run/ntp__ntp_debug.c'
full=e/('native-preparation-full01' if a.phase=='preparation' else 'native-full01')
output=e/('native-prepared01' if a.phase=='preparation' else 'native01')
inner=['python3','-B',str(here/'replay_native.py'),'--original',str(root),'--candidate',str(candidate),'--native-command',str(base/'native-command.txt'),'--fixture',str(here/'native.c'),'--out',str(output),'--runtime-before',str(full/'inputs-before.json')]
if a.phase=='preparation':inner+=['--prepare-only']
else:inner+=['--headers',str(e/'native-prepared01/headers.json')]
planned=subprocess.run([*inner,'--plan-only'],capture_output=True,text=True,check=True)
rows=json.loads(planned.stdout)
for path in here.glob('*.py'):compile(path.read_text(),str(path),'exec')
wrapper=here.parent/'repaired-dumps-v1/full_runtime_capture02.py'
launcher=here.parents[1]/'dns-sd-lifecycle/start-stop-audit-v1'
inputs=[here,wrapper.parent,launcher,e/'snapshot02/project',e/'prepared01',e/'baseline01']
if a.phase=='execution':inputs.append(e/'native-prepared01')
argv=['python3','-B',str(wrapper),'--root',str(root),'--out',str(full)]
for path in inputs:argv+=['--input-root',str(path)]
argv+=['--config',str(a.out.resolve()),'--',*inner]
def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
pins={str(path):sha(path) for directory in [here,wrapper.parent,launcher] for path in directory.rglob('*') if path.is_file()}
pins[str(base/'native-command.txt')]=sha(base/'native-command.txt')
for source in ['ntp/ntp_debug.c','ntp/ntp_debug.h','sntp/sntp_client_misc.c','sntp/sntp_client_misc.h','core/ip.c','core/ip.h','../Common/os_port_none.c','../Common/cpu_endian.c','../Common/debug.c']:
 for project in [root,candidate]:
  path=(project/source).resolve();pins[str(path)]=sha(path)
if a.phase=='execution':pins[str(e/'native-prepared01/headers.json')]=sha(e/'native-prepared01/headers.json')
data={'argv':argv,'inner_argv':inner,'pins':pins,'planned_commands':rows,'phase':a.phase,'producer':{'path':str(Path(__file__).resolve()),'sha256':sha(Path(__file__))},'scope':'Actual source and libc logging only. Predicted365 cases in each of four programs and20 sanitizer/false-oracle controls are not outcomes. No substituted providers or network delivery claim. Preparation is112 GCC commands only; execution is120 commands. Exact dependencies and post-link ELF inputs must match contemporaneous capture.'}
with a.out.open('x') as stream:json.dump(data,stream,indent=2);stream.write('\n');stream.flush();os.fsync(stream.fileno())
print(json.dumps({'map':str(a.out),'sha256':sha(a.out),'commands':len(rows),'pins':len(pins)}))
