"""Portable fresh native mapping without requiring historical failed preparation."""
from pathlib import Path
import argparse,hashlib,json,os,subprocess
p=argparse.ArgumentParser();p.add_argument('--evidence',type=Path,required=True);p.add_argument('--phase',choices=['prepare','execute'],required=True);p.add_argument('--phase-out',type=Path,required=True);p.add_argument('--capture-out',type=Path,required=True);p.add_argument('--headers',type=Path);p.add_argument('--out',type=Path,required=True);a=p.parse_args();e=a.evidence.resolve();here=Path(__file__).resolve().parent;base=here.parent;root=e/'snapshot01/project/CycloneTCP';view=e/'prepared02';driver=base/'arp-add-static-entry-native-v3/replay_native.py';fixture=base/'arp-add-static-entry-native-source-v3/native.c';wrapper=base.parent/'ntp-utilities/runtime-v5/capture.py';why3=e/'baseline01/run/why3.conf'
for q in [a.phase_out,a.capture_out,a.out]:assert not q.exists()and'specs'not in q.resolve().parts
inner=['python3','-B',str(driver),'--original',str(root),'--candidate',str(view/'candidate/CycloneTCP'),'--native-command',str(view/'profile/native-command.txt'),'--fixture',str(fixture),'--out',str(a.phase_out.resolve()),'--runtime-before',str(a.capture_out.resolve()/'inputs-before.json')]
inputs=[here,driver.parent,fixture.parent,wrapper.parent,view,e/'baseline01']
if a.phase=='prepare':
 assert a.headers is None;inner+=['--prepare-only']
else:
 assert a.headers is not None and a.headers.is_file();inner+=['--headers',str(a.headers.resolve())];inputs.append(a.headers.resolve().parent)
raw=subprocess.run(inner+['--plan-only'],cwd=root,text=True,capture_output=True,check=True);rows=json.loads(raw.stdout);assert len(rows)==(180 if a.phase=='prepare' else 222);assert len({r['name']for r in rows})==len(rows)
argv=['python3','-B',str(wrapper),'--root',str(root),'--out',str(a.capture_out.resolve())]
for d in inputs:argv+=['--input-root',str(d)]
argv+=['--config',str(a.out.resolve()),'--why3-config',str(why3),'--',*inner]
h=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest();pins={str(p):h(p)for d in inputs for p in d.rglob('*')if p.is_file()}
with a.out.open('x')as f:json.dump({'argv':argv,'inner_argv':inner,'pins':pins,'planned_commands':rows,'phase':a.phase,'historical_dependency':False,'scope':'Fresh full180-command native preparation, or222-command execution. Does not read/reuse historical failed preparation or native outputs. Actual driver/fixture/source/profile/runtime and subsequent exact headers still checked. Plan availability is not a replay outcome or proof.'},f,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
print(json.dumps({'map':str(a.out),'sha256':h(a.out),'planned_commands':len(rows)}))
