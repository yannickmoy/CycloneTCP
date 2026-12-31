"""Capture canonical resolution, exact context dependencies and two zero-goal parses."""
from pathlib import Path
import argparse,hashlib,json,os,shlex,subprocess
HERE=Path(__file__).resolve().parent
p=argparse.ArgumentParser()
for n in ['consumption','why3','runtime_before','out']:p.add_argument('--'+n.replace('_','-'),type=Path,required=True)
a=p.parse_args();assert not a.out.exists();a.out.mkdir(parents=True);c=json.loads(a.consumption.read_text());root=Path(c['root']);view=Path(c['view']);captured=json.loads(a.runtime_before.read_text());resolved={str(Path(p).resolve()):d for p,d in captured.items()};h=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
def save(p,x):
 with p.open('x')as f:json.dump(x,f,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
def run(name,argv,wall_seconds=90):
 save(a.out/(name+'-argv.json'),{'argv':argv,'cwd':str(root),'wall_seconds':wall_seconds})
 with(a.out/(name+'.log')).open('xb')as log:r=subprocess.run(argv,cwd=root,stdout=log,stderr=subprocess.STDOUT,timeout=wall_seconds)
 save(a.out/(name+'-status.json'),{'returncode':r.returncode,'log_sha256':h(a.out/(name+'.log'))});assert r.returncode==0,name
catalog=root/'proof/frama-c/specs/contracts/catalog.json';tools=root/'proof/frama-c/specs/tools';canonical=a.out/'canonical-audit.json';metadata=a.out/'interfaces.json'
run('canonical',['python3','-B',str(HERE/'canonical_audit.py'),'--root',str(root),'--catalog',str(catalog),'--consumption',str(a.consumption),'--candidate',c['sidecar'],'--comparison-tools',str(tools),'--out',str(canonical)])
run('publish',['python3','-B',str(HERE/'publish_interfaces.py'),'--root',str(root),'--canonical-audit',str(canonical),'--consumption',str(a.consumption),'--candidate',c['sidecar'],'--out',str(metadata)])
raw=shlex.split((view/'profile/native-command.txt').read_text());flags=raw[1:raw.index('-fsyntax-only')];deps={}
for when in ['before','after']:
 run('headers-'+when,['gcc',*flags,'-M','-MT','fixture',str(HERE/'contexts.c')]);paths=shlex.split((a.out/('headers-'+when+'.log')).read_text().replace('\\\n',' ').split(':',1)[1]);deps[when]={}
 for path in paths:
  q=Path(path);q=(q if q.is_absolute()else root/q).resolve();assert resolved.get(str(q))==h(q),('Uncaptured header',q);deps[when][str(q)]=h(q)
 if when=='before':run('strict',['gcc',*flags,'-Wall','-Wextra','-Werror','-fsyntax-only',str(HERE/'contexts.c')])
assert deps['before']==deps['after'];save(a.out/'headers.json',deps)
argv=['python3','-B',str(HERE/'replay.py'),'--consumption',str(a.consumption),'--why3',str(a.why3),'--canonical-audit',str(canonical),'--metadata',str(metadata),'--out',str(a.out/'parse'),'--parse-only'];run('parse',argv,195) # Orchestration only: two separately enforced90-second zero-goal child stages.
status=json.loads((a.out/'parse/statuses.json').read_text());assert len(status)==2 and all(x['returncode']==0 and not x['timeout']for x in status)
save(a.out/'result.json',{'native_dependency_paths':len(deps['before']),'zero_goal_parses':2,'canonical_sha256':h(canonical),'metadata_sha256':h(metadata),'source_and_contract_changes':False,'scope':'Only native preprocessing/strict syntax, actual canonical source bindings/publication and exact zero-goal merged-contract checks. No proof, Eva or native program execution.'})
