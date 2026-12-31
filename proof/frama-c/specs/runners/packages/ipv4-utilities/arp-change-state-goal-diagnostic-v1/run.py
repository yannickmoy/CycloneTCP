"""One read-only WP formula export; no prover execution or closure claim."""
from pathlib import Path
import argparse,json,hashlib,subprocess,os,time
p=argparse.ArgumentParser();p.add_argument('--formal-map',type=Path,required=True);p.add_argument('--out',type=Path,required=True);p.add_argument('--plan-only',action='store_true');a=p.parse_args();mapping=json.loads(a.formal_map.read_text());selected=[r for r in mapping['planned']if r['name']=='wp-arpChangeState'];assert len(selected)==1;old=selected[0];argv=old['argv'][:];oldout=Path(argv[argv.index('-wp-report-json')+1]).parent
for i,value in enumerate(argv):
 if value.startswith(str(oldout)+'/'):argv[i]=str(a.out/value[len(str(oldout))+1:])
argv[argv.index('-wp-prover')+1]='none';argv.insert(argv.index('-wp')+1,'-wp-print');row={'argv':argv,'cwd':old['cwd'],'scope':'Formula inspection only on unchanged final inputs; all11 original target goals retained, no solver execution and no success count. Unproved initialized timestamp diagnosis, no assumption or source edit.'}
if a.plan_only:print(json.dumps(row));raise SystemExit
assert not a.out.exists();a.out.mkdir(parents=True)
def save(path,data):
 with path.open('x')as f:json.dump(data,f,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
save(a.out/'command.json',row);save(a.out/'lineage.json',{'formal_map':str(a.formal_map),'sha256':hashlib.sha256(a.formal_map.read_bytes()).hexdigest(),'original_command':old,'changes':['Fresh output paths','-wp-prover none','-wp-print'],'proof_claim':False});started=time.monotonic();timeout=False
with (a.out/'proof.log').open('xb')as stream:
 process=subprocess.Popen(argv,cwd=row['cwd'],stdout=stream,stderr=subprocess.STDOUT,start_new_session=True)
 try:rc=process.wait(timeout=90)
 except subprocess.TimeoutExpired:
  import signal
  timeout=True;os.killpg(process.pid,signal.SIGTERM)
  try:rc=process.wait(timeout=3)
  except subprocess.TimeoutExpired:os.killpg(process.pid,signal.SIGKILL);rc=process.wait()
save(a.out/'status.json',{'returncode':rc,'timeout':timeout,'elapsed':time.monotonic()-started,'log_sha256':hashlib.sha256((a.out/'proof.log').read_bytes()).hexdigest(),'report_exists':(a.out/'report.json').exists(),'diagnostic_only':True});print(json.dumps({'returncode':rc,'timeout':timeout,'diagnostic_only':True}))
