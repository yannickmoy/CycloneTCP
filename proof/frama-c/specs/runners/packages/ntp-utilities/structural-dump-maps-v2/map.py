"""Pin explicit original-body preparation and fresh structural logger schedules."""
from pathlib import Path
import argparse, hashlib, json, os, subprocess

p=argparse.ArgumentParser()
p.add_argument('--evidence',type=Path,required=True)
p.add_argument('--phase',choices=['prepare','formal-prepare','formal'],required=True)
p.add_argument('--out',type=Path,required=True)
a=p.parse_args()
e=a.evidence.resolve(); here=Path(__file__).resolve().parent; P=here.parent
root=e/'snapshot01/project/CycloneTCP'; baseline=e/'baseline01/run'
candidate=P.parents[2]/'contracts/packages/ntp-utilities/structural-dump-v2/dump.acsl'
preparation=P/'structural-dump-preparation-v1'; formal=P/'structural-dump-formal-v1'
wrapper=P/'runtime-v5/capture.py'
assert candidate.is_file() and (baseline/'why3.conf').is_file() and not a.out.exists()
inputs=[here,wrapper.parent,candidate.parent,e/'baseline01']
planned=None
if a.phase=='prepare':
    inputs += [preparation]
    inner=['python3','-B',str(preparation/'prepare.py'),'--root',str(root),
           '--baseline',str(baseline),'--contract',str(candidate),'--out',str(e/'prepared01')]
    full=e/'preparation-full01'
elif a.phase=='formal-prepare':
    inputs += [formal,e/'prepared01',e/'consumption02',preparation,P/'structural-dump-consumption-v1']
    inner=['python3','-B',str(formal/'prepare_formal.py'),'--comparison-tools',str(formal),
           '--root',str(root),'--consumption',str(e/'consumption02/consumption.json'),
           '--baseline',str(baseline),'--candidate',str(candidate),'--out',str(e/'formal-prepared01')]
    full=e/'formal-preparation-full01'
else:
    inputs += [formal,e/'prepared01',e/'consumption02',e/'formal-prepared01',preparation,P/'structural-dump-consumption-v1']
    inner=['python3','-B',str(formal/'replay_formal.py'),'--comparison-tools',str(formal),
           '--canonical-audit',str(e/'formal-prepared01/canonical-audit.json'),
           '--interface-metadata',str(e/'formal-prepared01/interfaces.json'),
           '--consumption',str(e/'consumption02/consumption.json'),
           '--why3',str(baseline/'why3.conf'),'--out',str(e/'formal01')]
    planned=json.loads(subprocess.check_output([*inner,'--plan-only'],cwd=root,text=True))
    assert len(planned)==36 and len({row['name'] for row in planned})==36
    assert all(row['wall_seconds']==90 for row in planned)
    full=e/'formal-full01'
assert not full.exists()
argv=['python3','-B',str(wrapper),'--root',str(root),'--out',str(full)]
for path in inputs:
    assert path.is_dir()
    argv+=['--input-root',str(path)]
argv+=['--config',str(a.out.resolve()),'--why3-config',str(baseline/'why3.conf'),'--',*inner]
def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
pins={str(path):sha(path) for directory in inputs for path in directory.rglob('*') if path.is_file()}
pins[str(e/'ACTIVATION01.json')]=sha(e/'ACTIVATION01.json')
for path in [*here.glob('*.py'),*preparation.glob('*.py'),*formal.glob('*.py')]:
    compile(path.read_text(),str(path),'exec')
data={'argv':argv,'inner_argv':inner,'pins':pins,'phase':a.phase,
      'producer':{'path':str(Path(__file__).resolve()),'sha256':sha(Path(__file__))},
      'candidate':{'path':str(candidate),'sha256':sha(candidate)},
      'scope':'Structural debug formatting/memory/termination only. Original bodies, unchanged helper interfaces and no successful providers. Generated-view/profile capture is explicit; setup is zero-goal. Independent, selected-behavior, finite actual-body Eva/From and combined scopes stay separate. No cryptographic operation or claim.'}
if planned is not None:
    data.update(planned_schedule=planned,expected_stage_count=len(planned))
with a.out.open('x') as stream:
    json.dump(data,stream,indent=2);stream.write('\n');stream.flush();os.fsync(stream.fileno())
print(json.dumps({'map':str(a.out),'sha256':sha(a.out),'pins':len(pins),'stages':len(planned) if planned else None}))
