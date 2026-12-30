"""Fresh independent modular and actual-body finite Eva/From/combined schedules."""
from pathlib import Path
import argparse,hashlib,json,os,signal,subprocess,time
HERE=Path(__file__).resolve().parent
TARGET='dnsSdResponderSendAnnouncement'
HELPERS=['dnsEncodeName','mdnsEncodeName','dnsSdResponderFormatServiceEnumPtrRecord','dnsSdResponderFormatPtrRecord','dnsSdResponderFormatSrvRecord','dnsSdResponderFormatTxtRecord','mdnsCreateMessage','mdnsDeleteMessage','mdnsSendMessage','udpAllocBuffer','ipAllocBuffer','ethAllocBuffer','netBufferAlloc','netBufferFree','netBufferSetLength']
def h(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def save(p,x):
 with p.open('x') as f:json.dump(x,f,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
def schedule(a):
 c=json.loads(a.consumption.read_text());base=['frama-c','-wp-why3-config',str(a.why3.resolve()),*c['frontend'],'-acsl-import-keep-unused-symbols','-acsl-import',c['sidecar'],*c['sources'],str(a.contexts.resolve())]
 def wp(out,fct):return ['-wp','-wp-rte','-wp-fct',fct,'-rte-initialized',fct,'-warn-invalid-pointer','-wp-init-const','-wp-no-init-summarize-array','-wp-literals','-wp-pruning','-wp-cache','none','-wp-par','1','-wp-timeout','1','-wp-report-json',str(out/'report.json'),'-wp-session',str(out/'session'),'-wp-script','dry','-wp-prover','qed,alt-ergo,z3,cvc5','-wp-model','Typed','-wp-variant-with-terminates']
 def eva(entry):
  fct=','.join([TARGET,*HELPERS,entry]);return ['-main',entry,'-then','-warn-invalid-pointer','-rte','-rte-select',fct,'-rte-initialized',fct,'-then','-no-rte','-eva','-eva-precision','4','-eva-no-skip-stdlib-specs','-eva-no-remove-redundant-alarms','-eva-context-depth','2','-eva-context-width','2']
 rows=[]
 def add(name,args,kind):rows.append({'name':name,'kind':kind,'argv':base+args,'cwd':c['cwd'],'wall_seconds':90})
 out=a.out/'parse';add('parse',['-then','-print','-no-unicode','-audit-prepare',str(out/'audit.json'),'-ocode',str(out/'effective.c')],'zero-goal')
 for name,fct in [('wp-encoders','dnsEncodeName,mdnsEncodeName'),('wp-alloc-chain','udpAllocBuffer,ipAllocBuffer,ethAllocBuffer'),('wp-net-buffer','netBufferAlloc,netBufferFree,netBufferSetLength'),('wp-create-delete','mdnsCreateMessage,mdnsDeleteMessage'),('wp-ptr-formatters','dnsSdResponderFormatServiceEnumPtrRecord,dnsSdResponderFormatPtrRecord'),('wp-srv-txt-formatters','dnsSdResponderFormatSrvRecord,dnsSdResponderFormatTxtRecord'),('wp-send','mdnsSendMessage'),('wp-target',TARGET),('wp-actual-caller','dnsSdResponderTick'),('wp-false-return','falseReturn')]:
  out=a.out/name;add(name,['-then',*wp(out,fct),'-then','-report','-report-csv',str(out/'properties.csv')],'independent-wp')
 for entry in ['ordinary','invalidService','nullInterface','initializedNullInterface','missingContext','nullService','falseReturn']:
  name='eva-'+entry;out=a.out/name;add(name,[*eva(entry),'-then','-from-verify-assigns','-show-indirect-deps','-deps','-then','-report','-report-csv',str(out/'properties.csv')],'finite-eva-from')
 for entry in ['ordinary','invalidService','nullInterface']:
  name='combined-'+entry;out=a.out/name;add(name,[*eva(entry),'-then','-no-eva',*wp(out,TARGET),'-then','-report','-report-csv',str(out/'properties.csv')],'finite-eva-wp')
 # Helpers first; finite actual-body assessment/combined precedes fresh independent target/caller/control.
 independent_targets={"wp-target","wp-actual-caller","wp-false-return"}
 return [r for r in rows if r["name"] not in independent_targets]+[r for r in rows if r["name"] in independent_targets]

def main():
 p=argparse.ArgumentParser();p.add_argument('--canonical-audit',type=Path,required=True);p.add_argument('--interface-metadata',type=Path,required=True);p.add_argument('--consumption',type=Path,required=True);p.add_argument('--contexts',type=Path,default=HERE/'contexts.c');p.add_argument('--why3',type=Path,required=True);p.add_argument('--out',type=Path,required=True);p.add_argument('--plan-only',action='store_true');p.add_argument('--parse-only',action='store_true');a=p.parse_args();rows=schedule(a)
 if a.parse_only:rows=rows[:1]
 if a.plan_only:print(json.dumps(rows,indent=2));return
 assert not a.out.exists() and 'specs' not in a.out.parts;a.out.mkdir(parents=True);save(a.out/'schedule.json',rows);statuses=[];c=json.loads(a.consumption.read_text());assert h(c['sidecar'])==c['sidecar_sha256']
 metadata=json.loads(a.interface_metadata.read_text());canonical=json.loads(a.canonical_audit.read_text());assert metadata['identity']=='dns_sd/dns_sd_responder_misc.c:'+TARGET+':1';assert h(a.canonical_audit)==metadata['canonical_binding_report_sha256'];assert metadata['active_sha256']==c['sidecar_sha256']==canonical['candidate_override']['sha256'];assert canonical['candidate_override']['function']==TARGET
 root=Path(c['root']);assert h(root/'dns_sd/dns_sd_responder_misc.c')==metadata['target_source_sha256']
 for name,digest in c['source_inputs'].items():assert h(root.parent/name)==digest,name
 for group,dependencies in c['dependencies'].items():
  for name,digest in dependencies.items():assert h(name)==digest,(group,name)
 for binding in canonical['bindings']:
  assert h(binding['source'])==binding['source_sha256'];assert h(binding['template'])==binding['template_sha256']
 save(a.out/'consumption-recheck.json',{'canonical_sha256':h(a.canonical_audit),'metadata_sha256':h(a.interface_metadata),'source_files':len(c['source_inputs']),'consumed_dependency_sets':{k:len(v) for k,v in c['dependencies'].items()},'sidecar_sha256':c['sidecar_sha256'],'scope':'Current source/template/effective-interface bindings checked before analysis; no inherited acceptance.'})
 for row in rows:
  out=a.out/row['name'];out.mkdir();save(out/'command.json',row);t=time.monotonic()
  with (out/'proof.log').open('xb') as f:
   proc=subprocess.Popen(row['argv'],cwd=row['cwd'],stdout=f,stderr=subprocess.STDOUT,start_new_session=True);timeout=False
   try:rc=proc.wait(timeout=row['wall_seconds'])
   except subprocess.TimeoutExpired:
    timeout=True;os.killpg(proc.pid,signal.SIGTERM)
    try:rc=proc.wait(timeout=3)
    except subprocess.TimeoutExpired:os.killpg(proc.pid,signal.SIGKILL);rc=proc.wait()
  status={'name':row['name'],'kind':row['kind'],'returncode':rc,'timeout':timeout,'elapsed':time.monotonic()-t,'report_exists':(out/'report.json').exists(),'csv_exists':(out/'properties.csv').exists(),'log_sha256':h(out/'proof.log')};save(out/'status.json',status);statuses.append(status);print(json.dumps(status),flush=True)
  if row['name']=='parse':
   assert rc==0 and not timeout,'Preflight failure; substantive schedules not started'
   import importlib.util,re,sys
   tools=Path(c['root'])/'proof/frama-c/specs/tools';sys.path.insert(0,str(tools));spec=importlib.util.spec_from_file_location('checked_importer',tools/'import_contracts.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);expected=c['matched_effective_contracts'];found={r['function']:re.sub(r'\s+',' ',r['body']).strip() for r in m.extract((out/'effective.c').read_text()) if r['function'] in expected};assert found==expected
 save(a.out/'statuses.json',statuses)
if __name__=='__main__':main()
