"""Bounded initial domain diagnostic; no general API or helper closure claim."""
from pathlib import Path
import argparse,json,hashlib,subprocess,os,signal,time
H=Path(__file__).resolve().parent
ENTRIES=['addNullInterface','addNullMacInitializedContextPointer','addNullMacUnusedContextPointer','addNullMacReadonlyInterface','addFalseNullInterface']
def h(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def save(p,v):
 with p.open('x')as f:json.dump(v,f,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
def schedule(consumption,out):
 c=json.loads(consumption.read_text());common=['frama-c',*c['frontend']];rows=[]
 for mode in ['candidate','original']:
  imports=['-acsl-import-keep-unused-symbols','-acsl-import',c['sidecar']]if mode=='candidate'else[]
  base=[*common,*imports,*c['sources'],str(H/'contexts.c')]
  rows.append({'name':'parse-'+mode,'kind':'zero-goal','argv':[*base,'-then','-print','-no-unicode','-ocode',str(out/('parse-'+mode)/'parsed.c')],'cwd':c['cwd']})
  for entry in ENTRIES:
   name='eva-'+mode+'-'+entry;selected='arpAddStaticEntry,'+entry
   argv=[*base,'-main',entry,'-then','-warn-invalid-pointer','-rte','-rte-select',selected,'-rte-initialized',selected,'-then','-no-rte','-eva','-eva-msg-key=-initial-state','-eva-precision','4','-eva-no-skip-stdlib-specs','-eva-no-remove-redundant-alarms','-then','-from-verify-assigns','-show-indirect-deps','-deps','-then','-report','-report-csv',str(out/name/'properties.csv')]
   rows.append({'name':name,'kind':'finite-domain-eva-from','argv':argv,'cwd':c['cwd'],'entry':entry,'interface_mode':mode})
 return rows

def main():
 p=argparse.ArgumentParser();p.add_argument('--consumption',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();assert not a.out.exists();a.out.mkdir(parents=True);c=json.loads(a.consumption.read_text());assert h(c['sidecar'])==c['sidecar_sha256']
 for bindings in c['dependencies'].values():
  for path,digest in bindings.items():assert h(path)==digest
 rows=schedule(a.consumption,a.out);save(a.out/'schedule.json',rows);statuses=[]
 for row in rows:
  out=a.out/row['name'];out.mkdir();save(out/'command.json',row);start=time.monotonic();timedout=False
  with(out/'proof.log').open('xb')as log:
   child=subprocess.Popen(row['argv'],cwd=row['cwd'],stdout=log,stderr=subprocess.STDOUT,start_new_session=True,env={**os.environ,'PYTHONDONTWRITEBYTECODE':'1'})
   try:rc=child.wait(timeout=90)
   except subprocess.TimeoutExpired:
    timedout=True;os.killpg(child.pid,signal.SIGTERM)
    try:rc=child.wait(timeout=5)
    except subprocess.TimeoutExpired:os.killpg(child.pid,signal.SIGKILL);rc=child.wait()
  status={'name':row['name'],'kind':row['kind'],'returncode':rc,'timeout':timedout,'elapsed':time.monotonic()-start,'csv_exists':(out/'properties.csv').exists(),'log_sha256':h(out/'proof.log')};save(out/'status.json',status);statuses.append(status)
  if row['kind']=='zero-goal':assert rc==0 and not timedout, 'Preparation parse failed; subsequent contexts blocked'
 save(a.out/'statuses.json',statuses);save(a.out/'result.json',{'stages':len(rows),'statuses':statuses,'scope':'Initial candidate and original-interface diagnostics use identical actual C bodies. Target old C-only requirements intentionally retained; observed invalid/Unknown/pruned paths are not success. No independent WP, network/native execution or full API theorem claimed by this pilot.','reviewed':False,'accepted':False,'certified':False})
if __name__=='__main__':main()
