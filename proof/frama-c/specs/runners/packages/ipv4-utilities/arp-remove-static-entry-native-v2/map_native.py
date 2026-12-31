"""Fresh native preparation/execution maps, with exact actual source/header bindings."""
from pathlib import Path
import argparse,hashlib,json,subprocess,os
p=argparse.ArgumentParser();p.add_argument('--evidence',type=Path,required=True);p.add_argument('--phase',choices=['preparation','execution'],required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();e=a.evidence.resolve();here=Path(__file__).resolve().parent
root=e/'snapshot01/project/CycloneTCP';candidate=e/'prepared02/candidate/CycloneTCP';base=e/'prepared02/profile';full=e/('native-preparation-full02' if a.phase=='preparation' else 'native-full02');output=e/('native-prepared02' if a.phase=='preparation' else 'native03');wrapper=here.parents[1]/'ntp-utilities/runtime-v5/capture.py'
inner=['python3','-B',str(here/'replay_native.py'),'--original',str(root),'--candidate',str(candidate),'--native-command',str(base/'native-command.txt'),'--fixture',str(here.parent/'arp-remove-static-entry-native-source-v2/native.c'),'--out',str(output),'--runtime-before',str(full/'inputs-before.json')]
if a.phase=='preparation':inner+=['--prepare-only','--reuse-prefix',str(e/'native-prepared01')]
else:inner+=['--headers',str(e/'native-prepared02/headers.json')]
planned=subprocess.run([*inner,'--plan-only'],capture_output=True,text=True,check=True);rows=json.loads(planned.stdout)
for path in here.glob('*.py'):compile(path.read_text(),str(path),'exec')
inputs=[here,here.parent/'arp-remove-static-entry-native-source-v2',wrapper.parent,e/'prepared02',e/'baseline01',e/'native-prepared01',e/'native-preparation-full01']

if a.phase=='execution':inputs.append(e/'native-prepared02')
argv=['python3','-B',str(wrapper),'--root',str(root),'--out',str(full)]
for path in inputs:argv+=['--input-root',str(path)]
argv+=['--config',str(a.out.resolve()),'--why3-config',str(e/'baseline01/run/why3.conf'),'--',*inner]
def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
pins={str(path):sha(path) for directory in inputs for path in directory.rglob('*') if path.is_file()}
for source in ['ipv4/arp.c','ipv4/arp_cache.c','core/net.c','../Common/os_port_none.c','ipv4/arp.h','ipv4/arp_cache.h','core/net.h','../Common/os_port_none.h']:
 for project in [root,candidate]:
  path=(project/source).resolve();pins[str(path)]=sha(path)
data={'argv':argv,'inner_argv':inner,'pins':pins,'planned_commands':rows,'phase':a.phase,'producer':{'path':str(Path(__file__).resolve()),'sha256':sha(Path(__file__))},'scope':'Four actual units and one exact-type clock delegate. Predicted four178-case matrices and20controls, no outcomes inferred. Real first-match/permanent deletion and nondeletion paths; readonly/sparse storage; queue canaries are not factory-created packets. No backend providers or excluded runtime paths. Strict source/preprocessing and20actualM dependencies; ELF closure bound to before-manifest. Candidate only changes annotations; ordinary caller closure remains separate.'}
with a.out.open('x') as stream:json.dump(data,stream,indent=2);stream.write('\n');stream.flush();os.fsync(stream.fileno())
print(json.dumps({'map':str(a.out),'sha256':sha(a.out),'commands':len(rows),'pins':len(pins)}))
