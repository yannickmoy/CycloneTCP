"""Pin a fresh preparation or execution plan without running its commands."""
from pathlib import Path
import argparse, hashlib, json, os, subprocess

p=argparse.ArgumentParser()
p.add_argument('--evidence',type=Path,required=True)
p.add_argument('--out',type=Path,required=True)
p.add_argument('--phase',choices=['preparation','execution'],required=True)
a=p.parse_args(); e=a.evidence.resolve(); here=Path(__file__).resolve().parent
prior=e/'native-preparation-full01'
assert json.loads((prior/'freeze.json').read_text())['unchanged'] is True
assert json.loads((prior/'inputs-before.json').read_text())==json.loads((prior/'inputs-after.json').read_text())
assert json.loads((prior/'status.json').read_text())['exit']==1
root=e/'snapshot02/project/CycloneTCP'
candidate=e/'prepared01/candidate/CycloneTCP'
base=e/'baseline01/run/ntp__ntp_debug.c'
full=e/('native-preparation-full02' if a.phase=='preparation' else 'native-full03')
output=e/('native-prepared02' if a.phase=='preparation' else 'native03')
inner=['python3','-B',str(here/'replay_native.py'),'--original',str(root),'--candidate',str(candidate),'--native-command',str(base/'native-command.txt'),'--fixture',str(here.with_name('repaired-dumps-native-v2')/'native.c'),'--out',str(output),'--runtime-before',str(full/'inputs-before.json')]
if a.phase=='preparation':inner+=['--prepare-only','--reuse-preparation',str(e/'native-prepared01')]
else:inner+=['--headers',str(e/'native-prepared02/headers.json')]
planned=subprocess.run([*inner,'--plan-only'],capture_output=True,text=True,check=True)
rows=json.loads(planned.stdout)
for path in here.glob('*.py'):compile(path.read_text(),str(path),'exec')
wrapper=here.parent/'repaired-dumps-v1/full_runtime_capture02.py'
launcher=here.parents[1]/'dns-sd-lifecycle/start-stop-audit-v1'
inputs=[here,here.with_name('repaired-dumps-native-v1'),here.with_name('repaired-dumps-native-v2'),wrapper.parent,launcher,e/'snapshot02/project',e/'prepared01',e/'baseline01',e/'native-prepared01',e/'native-preparation-full01']
if a.phase=='execution':inputs.append(e/'native-prepared02')
argv=['python3','-B',str(wrapper),'--root',str(root),'--out',str(full)]
for path in inputs:argv+=['--input-root',str(path)]
argv+=['--config',str(a.out.resolve()),'--',*inner]
def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
pins={str(path):sha(path) for directory in [here,here.with_name('repaired-dumps-native-v1'),here.with_name('repaired-dumps-native-v2'),wrapper.parent,launcher,e/'native-prepared01',e/'native-preparation-full01'] for path in directory.rglob('*') if path.is_file()}
pins[str(base/'native-command.txt')]=sha(base/'native-command.txt')
for source in ['ntp/ntp_debug.c','ntp/ntp_debug.h','sntp/sntp_client_misc.c','sntp/sntp_client_misc.h','core/ip.c','core/ip.h','../Common/os_port_none.c','../Common/cpu_endian.c','../Common/debug.c']:
 for project in [root,candidate]:
  path=(project/source).resolve();pins[str(path)]=sha(path)
if a.phase=='execution':pins[str(e/'native-prepared02/headers.json')]=sha(e/'native-prepared02/headers.json')
data={'argv':argv,'inner_argv':inner,'pins':pins,'planned_commands':rows,'phase':a.phase,'producer':{'path':str(Path(__file__).resolve()),'sha256':sha(Path(__file__))},'scope':'Actual source and libc logging only. Predicted365 cases in each of four programs and20 sanitizer/false-oracle controls are not outcomes. No substituted providers or network delivery claim. Preparation resumes94 GCC commands and reuses18 unchanged successful nonfixture checks from the failed header-order preparation. Execution is124 commands; earlier120 prediction was a plan cardinality error before execution. Old consumed headers are rehashed against the new capture; no historical capture coverage extension. Exact dependencies and post-link ELF inputs must match contemporaneous capture.'}
with a.out.open('x') as stream:json.dump(data,stream,indent=2);stream.write('\n');stream.flush();os.fsync(stream.fileno())
print(json.dumps({'map':str(a.out),'sha256':sha(a.out),'commands':len(rows),'pins':len(pins)}))
