"""One-shot sequential continuation after the already running original capture."""
from pathlib import Path
import argparse,hashlib,json,os,subprocess,time
p=argparse.ArgumentParser();p.add_argument('--evidence',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();e=a.evidence.resolve();out=a.out.resolve();assert not out.exists();out.mkdir();package=Path(__file__).resolve().parents[1];launcher=package.parent/'dns-sd-lifecycle/start-stop-audit-v1/execute_mapped.py';mapper=package/'repaired-dumps-preparation-v2/map_refinement.py'
def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def save(path,data):
 with path.open('x') as stream:json.dump(data,stream,indent=2);stream.write('\n');stream.flush();os.fsync(stream.fileno())
save(out/'controller.json',{'source':str(Path(__file__).resolve()),'sha256':sha(Path(__file__)),'scope':'Orchestration only. Wait for old fixed schedule closure, then exactly one native run and one mapped refinement batch. No automatic retry. Each substantive phase has its own full capture and recorded exact argv.'})
deadline=time.monotonic()+7200
while not (e/'formal-launch01/status.json').exists():
 assert time.monotonic()<deadline,'Orchestration wait expired, not an analyzer timeout increase'
 time.sleep(10)
assert json.loads((e/'formal-launch01/status.json').read_text())['returncode']==0
steps=[]
def run(name,argv):
 save(out/(name+'-argv.json'),{'argv':argv,'cwd':str(Path.cwd())})
 with (out/(name+'.log')).open('xb') as stream:result=subprocess.run(argv,stdout=stream,stderr=subprocess.STDOUT,env={**os.environ,'PYTHONDONTWRITEBYTECODE':'1'})
 record={'name':name,'returncode':result.returncode,'log_sha256':sha(out/(name+'.log'))};save(out/(name+'-status.json'),record);steps.append(record);print(json.dumps(record),flush=True);assert result.returncode==0,name
run('native03',['python3','-B',str(launcher),'--map',str(e/'NATIVE_MAP03.json'),'--require-closed',str(e/'formal-full01'),'--require-closed',str(e/'native-preparation-full02'),'--out',str(e/'native-launch03')])
for phase,mapping,launch,required in [('prepare','PREPARATION_MAP02.json','preparation-launch02','formal-full01'),('formal-prepare','FORMAL_PREPARATION_MAP02.json','formal-preparation-launch02','preparation-full02'),('formal','FORMAL_MAP02.json','formal-launch02','formal-preparation-full02')]:
 run('map-'+phase,['python3','-B',str(mapper),'--evidence',str(e),'--phase',phase,'--out',str(e/mapping)])
 run(phase,['python3','-B',str(launcher),'--map',str(e/mapping),'--require-closed',str(e/required),'--out',str(e/launch)])
save(out/'result.json',{'steps':steps,'scope':'One native sequence and one bounded formal refinement; all failures stop the continuation. Individual proof/analysis failures within a completed fixed schedule remain in its raw reports and are not promoted to success.'})
