"""Fresh native preparation/execution maps, with exact actual source/header bindings."""
from pathlib import Path
import argparse,hashlib,json,subprocess,os
p=argparse.ArgumentParser();p.add_argument('--evidence',type=Path,required=True);p.add_argument('--phase',choices=['preparation','execution'],required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();e=a.evidence.resolve();here=Path(__file__).resolve().parent
root=e/'snapshot01/project/CycloneTCP';candidate=e/'prepared01/candidate/CycloneTCP';base=e/'prepared01/profile';full=e/('native-preparation-full03' if a.phase=='preparation' else 'native-full02');output=e/('native-prepared03' if a.phase=='preparation' else 'native02');wrapper=here.parents[1]/'ntp-utilities/runtime-v5/capture.py'
inner=['python3','-B',str(here/'replay_native.py'),'--original',str(root),'--candidate',str(candidate),'--native-command',str(base/'native-command.txt'),'--fixture',str(here.parent/'header-native-source-v3/native.c'),'--out',str(output),'--runtime-before',str(full/'inputs-before.json')]
if a.phase=='preparation':raise AssertionError('Use fixture_preparation.py map; unchanged source-unit evidence retained')
else:inner+=['--headers',str(e/'native-fixture-prepared04/headers.json')]
planned=subprocess.run([*inner,'--plan-only'],capture_output=True,text=True,check=True);rows=json.loads(planned.stdout)
for path in here.glob('*.py'):compile(path.read_text(),str(path),'exec')
inputs=[here,here.parent/'header-native-source-v3',wrapper.parent,e/'prepared01',e/'baseline01',e/'native-prepared02']
if a.phase=='execution':inputs.extend([e/'native-fixture-prepared04',e/'native-prepared03'])
argv=['python3','-B',str(wrapper),'--root',str(root),'--out',str(full)]
for path in inputs:argv+=['--input-root',str(path)]
argv+=['--config',str(a.out.resolve()),'--why3-config',str(e/'baseline01/run/why3.conf'),'--',*inner]
def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
pins={str(path):sha(path) for directory in inputs for path in directory.rglob('*') if path.is_file()}
for source in ['ipv4/ipv4.c','ipv4/ipv4.h','../Common/os_port_none.c','../Common/cpu_endian.c']:
 for project in [root,candidate]:
  path=(project/source).resolve();pins[str(path)]=sha(path)
data={'argv':argv,'inner_argv':inner,'pins':pins,'planned_commands':rows,'phase':a.phase,'producer':{'path':str(Path(__file__).resolve()),'sha256':sha(Path(__file__))},'scope':'Three actual source bodies and real libc. Predicted4x779 positive observations and16 abort controls, not outcomes. Native stream reassignment and byte-backed casts are measured compiler/ABI observations. No ordinary network caller program. No provider replacements. ActualM and post-link ELF dependencies must be captured before execution. Initial unsuppressed failure preserved. Exact five original ipv4.c PRIuSIZE warnings only; no other diagnostics accepted and no runtime network caller.'}
with a.out.open('x') as stream:json.dump(data,stream,indent=2);stream.write('\n');stream.flush();os.fsync(stream.fileno())
print(json.dumps({'map':str(a.out),'sha256':sha(a.out),'commands':len(rows),'pins':len(pins)}))
