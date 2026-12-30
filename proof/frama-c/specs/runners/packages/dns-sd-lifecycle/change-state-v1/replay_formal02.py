#!/usr/bin/env python3
"""One fixed, original-body four-interface schedule; incomplete exports retained."""
from pathlib import Path
import argparse,hashlib,json,os,signal,subprocess,time
HERE=Path(__file__).resolve().parent
TARGET='dnsSdResponderChangeState'
HELPERS='netLock,netUnlock,osAcquireMutex,osReleaseMutex,osGetSystemTime'
def h(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def save(p,x):
 with p.open('x') as f:json.dump(x,f,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
def schedule(a):
 c=json.loads(a.consumption.read_text());sources=c['sources']+[str(Path(c['cwd'])/'dns_sd/dns_sd_responder.c'),str(Path(c['cwd'])/'core/socket.c'),str(a.contexts.resolve())]
 base=['frama-c','-wp-why3-config',str(a.why3.resolve()),*c['frontend'],'-acsl-import-keep-unused-symbols','-acsl-import',c['sidecar'],*sources]
 def wp(out,fct,bhv=None):
  x=['-wp','-wp-rte','-wp-fct',fct,'-rte-initialized',fct,'-warn-invalid-pointer','-wp-init-const','-wp-no-init-summarize-array','-wp-literals','-wp-pruning','-wp-cache','none','-wp-par','1','-wp-timeout','1','-wp-report-json',str(out/'report.json'),'-wp-session',str(out/'session'),'-wp-script','dry','-wp-prover','qed,alt-ergo,z3,cvc5','-wp-model','Typed','-wp-variant-with-terminates']
  if bhv:x+=['-wp-bhv',bhv]
  return x
 def eva(entry):return ['-main',entry,'-then','-warn-invalid-pointer','-rte','-rte-select',TARGET+','+HELPERS+',callbackMutate,dnsSdResponderTick,'+entry,'-rte-initialized',TARGET+','+HELPERS+',callbackMutate,dnsSdResponderTick,'+entry,'-then','-no-rte','-eva','-eva-precision','4','-eva-no-skip-stdlib-specs','-eva-no-remove-redundant-alarms','-eva-context-depth','2','-eva-context-width','2']
 rows=[]
 def add(name,args,kind):rows.append({'name':name,'kind':kind,'argv':base+args,'cwd':c['cwd'],'wall_seconds':90})
 out=a.out/'parse';add('parse',['-then','-print','-no-unicode','-audit-prepare',str(out/'audit.json'),'-ocode',str(out/'effective.c')],'zero-goal')
 for name,fct,bhv in [('wp-clock','osGetSystemTime',None),('wp-mutexes','osAcquireMutex,osReleaseMutex',None),('wp-netlocks','netLock,netUnlock',None),('wp-fixture-callback','callbackMutate',None),('wp-target',TARGET,None),('wp-no-callback',TARGET,'no_callback'),('wp-actual-caller','dnsSdResponderTick',None),('wp-false-quiet','falseQuiet',None),('wp-false-callback','falseCallbackState',None)]:
  out=a.out/name;add(name,['-then',*wp(out,fct,bhv),'-then','-report','-report-csv',str(out/'properties.csv')],'independent-wp')
 for entry in ['quiet','mutating','falseQuiet','falseCallbackState','missingEvent','nullContext','tickTieBreak']:
  name='eva-'+entry;out=a.out/name;add(name,[*eva(entry),'-then','-from-verify-assigns','-show-indirect-deps','-deps','-then','-report','-report-csv',str(out/'properties.csv')],'finite-eva-from')
 for entry in ['quiet','mutating','tickTieBreak']:
  name='combined-'+entry;out=a.out/name;add(name,[*eva(entry),'-then','-no-eva',*wp(out,TARGET),'-then','-report','-report-csv',str(out/'properties.csv')],'finite-eva-wp')
 return rows

def main():
 p=argparse.ArgumentParser();p.add_argument('--consumption',type=Path,required=True);p.add_argument('--contexts',type=Path,default=HERE/'contexts.c');p.add_argument('--why3',type=Path,required=True);p.add_argument('--out',type=Path,required=True);p.add_argument('--plan-only',action='store_true');p.add_argument('--parse-only',action='store_true');a=p.parse_args();rows=schedule(a)
 if a.parse_only:rows=rows[:1]
 if a.plan_only:print(json.dumps(rows,indent=2));return
 assert not a.out.exists() and 'specs' not in a.out.parts;a.out.mkdir(parents=True);save(a.out/'schedule.json',rows);statuses=[]
 c=json.loads(a.consumption.read_text());assert h(c['sidecar'])==c['sidecar_sha256']
 for row in rows:
  out=a.out/row['name'];out.mkdir();save(out/'command.json',row);t=time.monotonic()
  with (out/'proof.log').open('xb') as f:
   proc=subprocess.Popen(row['argv'],cwd=row['cwd'],stdout=f,stderr=subprocess.STDOUT,start_new_session=True)
   timeout=False
   try:rc=proc.wait(timeout=row['wall_seconds'])
   except subprocess.TimeoutExpired:
    timeout=True;os.killpg(proc.pid,signal.SIGTERM)
    try:rc=proc.wait(timeout=3)
    except subprocess.TimeoutExpired:os.killpg(proc.pid,signal.SIGKILL);rc=proc.wait()
  status={'name':row['name'],'kind':row['kind'],'returncode':rc,'timeout':timeout,'elapsed':time.monotonic()-t,'report_exists':(out/'report.json').exists(),'csv_exists':(out/'properties.csv').exists(),'log_sha256':h(out/'proof.log')};save(out/'status.json',status);statuses.append(status);print(json.dumps(status),flush=True)
  if row['name']=='parse':
   if rc!=0 or timeout:raise ValueError('Preflight parse failed; substantive schedule not started')
   import sys,re
   sys.path.insert(0,str(HERE/'upstream'));import import_contracts as m
   expected=c['matched_effective_contracts'];found={r['function']:re.sub(r'\s+',' ',r['body']).strip() for r in m.extract((out/'effective.c').read_text()) if r['function'] in expected};assert found==expected
  elif rc!=0 and not timeout:
   # Analyzer failures are preserved as diagnostic outcomes; no retries.
   print('Diagnostic analyzer failure retained: '+row['name'],flush=True)
 save(a.out/'statuses.json',statuses)
if __name__=='__main__':main()
