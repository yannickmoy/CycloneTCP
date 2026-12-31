"""Fresh native preparation/execution maps, with exact actual source/header bindings."""
from pathlib import Path
import argparse,hashlib,json,subprocess,os
p=argparse.ArgumentParser();p.add_argument('--evidence',type=Path,required=True);p.add_argument('--phase',choices=['preparation','execution'],required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();e=a.evidence.resolve();here=Path(__file__).resolve().parent
root=e/'snapshot01/project/CycloneTCP';candidate=e/'prepared01/candidate/CycloneTCP';base=e/'prepared01/profile';full=e/('native-preparation-full01' if a.phase=='preparation' else 'native-full01');output=e/('native-prepared01' if a.phase=='preparation' else 'native01');wrapper=here.parents[1]/'ntp-utilities/runtime-v5/capture.py'
inner=['python3','-B',str(here/'replay_native.py'),'--original',str(root),'--candidate',str(candidate),'--native-command',str(base/'native-command.txt'),'--fixture',str(here.parent/'arp-create-entry-native-source-v1/native.c'),'--out',str(output),'--runtime-before',str(full/'inputs-before.json')]
if a.phase=='preparation':inner+=['--prepare-only']
else:inner+=['--headers',str(e/'native-prepared01/headers.json')]
planned=subprocess.run([*inner,'--plan-only'],capture_output=True,text=True,check=True);rows=json.loads(planned.stdout)
for path in here.glob('*.py'):compile(path.read_text(),str(path),'exec')
inputs=[here,here.parent/'arp-create-entry-native-source-v1',wrapper.parent,e/'prepared01',e/'baseline01']

if a.phase=='execution':inputs.append(e/'native-prepared01')
argv=['python3','-B',str(wrapper),'--root',str(root),'--out',str(full)]
for path in inputs:argv+=['--input-root',str(path)]
argv+=['--config',str(a.out.resolve()),'--why3-config',str(e/'baseline01/run/why3.conf'),'--',*inner]
def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
pins={str(path):sha(path) for directory in inputs for path in directory.rglob('*') if path.is_file()}
for source in ['ipv4/arp_cache.c','ipv4/arp_cache.h','ipv4/arp.h','core/net_mem.c','core/net_mem.h','../Common/os_port_none.c','../Common/os_port_none.h','ipv4/arp.c','core/net.c','core/net.h']:
 for project in [root,candidate]:
  path=(project/source).resolve();pins[str(path)]=sha(path)
data={'argv':argv,'inner_argv':inner,'pins':pins,'planned_commands':rows,'phase':a.phase,'producer':{'path':str(Path(__file__).resolve()),'sha256':sha(Path(__file__))},'scope':'Five actual source bodies. Predicted4x1646 observations and28 controls; no outcomes inferred. Exact-type actual clock/free delegation with explicit post-sample volatile-counter advance; actualM and ELF runtime checks. Readonly all-permanent target remains within candidate read domain; first-empty destination writability is guarded. Real allocator successful observations remain finite; invalid ownership controls do not establish enforced target exclusion. No successful providers or later clock equality assumption.'}
with a.out.open('x') as stream:json.dump(data,stream,indent=2);stream.write('\n');stream.flush();os.fsync(stream.fileno())
print(json.dumps({'map':str(a.out),'sha256':sha(a.out),'commands':len(rows),'pins':len(pins)}))
