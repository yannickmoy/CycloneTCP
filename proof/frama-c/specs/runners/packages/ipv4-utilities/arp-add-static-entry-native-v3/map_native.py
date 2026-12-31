"""Fresh native preparation/execution maps, with exact actual source/header bindings."""
from pathlib import Path
import argparse,hashlib,json,subprocess,os
p=argparse.ArgumentParser();p.add_argument('--evidence',type=Path,required=True);p.add_argument('--phase',choices=['preparation','execution'],required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();e=a.evidence.resolve();here=Path(__file__).resolve().parent
root=e/'snapshot01/project/CycloneTCP';candidate=e/'prepared02/candidate/CycloneTCP';base=e/'prepared02/profile';full=e/('native-preparation-full03' if a.phase=='preparation' else 'native-full03');output=e/('native-prepared03' if a.phase=='preparation' else 'native03');wrapper=here.parents[1]/'ntp-utilities/runtime-v5/capture.py'
inner=['python3','-B',str(here/'replay_native.py'),'--original',str(root),'--candidate',str(candidate),'--native-command',str(base/'native-command.txt'),'--fixture',str(here.parent/'arp-add-static-entry-native-source-v3/native.c'),'--out',str(output),'--runtime-before',str(full/'inputs-before.json')]
if a.phase=='preparation':inner+=['--prepare-only','--reuse-preparation',str(e/'native-prepared02'),'--reuse-early',str(e/'native-prepared01')]
else:inner+=['--headers',str(e/'native-prepared03/headers.json')]
planned=subprocess.run([*inner,'--plan-only'],capture_output=True,text=True,check=True);rows=json.loads(planned.stdout)
for path in here.glob('*.py'):compile(path.read_text(),str(path),'exec')
inputs=[here,here.parent/'arp-add-static-entry-native-source-v3',wrapper.parent,e/'prepared02',e/'baseline01',e/'native-prepared01',e/'native-preparation-full01',e/'native-prepared02',e/'native-preparation-full02']

if a.phase=='execution':inputs.append(e/'native-prepared03')
argv=['python3','-B',str(wrapper),'--root',str(root),'--out',str(full)]
for path in inputs:argv+=['--input-root',str(path)]
argv+=['--config',str(a.out.resolve()),'--why3-config',str(e/'baseline01/run/why3.conf'),'--',*inner]
def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
pins={str(path):sha(path) for directory in inputs for path in directory.rglob('*') if path.is_file()}
for source in ['ipv4/arp_cache.c', 'core/net_mem.c', '../Common/os_port_none.c', 'ipv4/arp.c', 'core/net.c', 'ipv4/ipv4_misc.c', 'core/ethernet.c', 'core/ethernet_misc.c', 'core/nic.c', '../Common/cpu_endian.c', 'ipv4/arp_cache.h', 'ipv4/arp.h', 'core/net_mem.h', 'core/net.h', 'core/nic.h', 'core/ethernet.h', 'core/ethernet_misc.h', 'ipv4/ipv4_misc.h', '../Common/os_port_none.h', '../Common/cpu_endian.h']:
 for project in [root,candidate]:
  path=(project/source).resolve();pins[str(path)]=sha(path)
data={'argv':argv,'inner_argv':inner,'pins':pins,'planned_commands':rows,'phase':a.phase,'producer':{'path':str(Path(__file__).resolve()),'sha256':sha(Path(__file__))},'scope':'Ten actual source units and four exact-type always-delegating observers. Predicted4x287 positives/26 controls; no outcomes inferred. Real cache selection/replacement, typed source aliases, pending header/statistics and NULL-NIC error paths; one abort-only callback with direct control. Full actualM/runtime capture, no successful allocation/network provider, no entropy/cryptographic claim. Original/candidate source tokens unchanged; native ordinary cases broader than the formal invalid behavior.'}
with a.out.open('x') as stream:json.dump(data,stream,indent=2);stream.write('\n');stream.flush();os.fsync(stream.fileno())
print(json.dumps({'map':str(a.out),'sha256':sha(a.out),'commands':len(rows),'pins':len(pins)}))
