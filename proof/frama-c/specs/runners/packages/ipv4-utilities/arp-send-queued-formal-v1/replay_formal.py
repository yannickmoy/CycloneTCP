"""Fresh independent modular and actual-body finite Eva/From/combined schedules."""
from pathlib import Path
import argparse,hashlib,json,os,signal,subprocess,time
HERE=Path(__file__).resolve().parent
TARGETS=['arpSendQueuedPackets']
HELPERS=['osGetSystemTime', 'osAcquireMutex', 'osReleaseMutex', 'osAllocMem', 'osFreeMem', 'memPoolAlloc', 'memPoolFree', 'netBufferSetLength', 'netBufferFree', 'netBufferAlloc', 'netBufferGetLength', 'netBufferAt', 'swapInt16', 'ipv4IsBroadcastAddr', 'ipv4UpdateOutStats', 'nicGetSwitchPort', 'nicGetVlanId', 'nicGetVmanId', 'nicGetLogicalInterface', 'nicGetPhysicalInterface', 'ethEncodeVlanTag', 'ethUpdateOutStats', 'ethSendFrame', 'nicSendPacket']
ENTRIES=['inactiveNone', 'inactiveStale', 'inactiveUnknown', 'emptyQueue', 'actualShort', 'actualHeader', 'actualTwo', 'actualMulticast', 'actualTagged', 'helperStats', 'helperNic', 'falseInactive', 'falseEmpty', 'falsePending', 'nullEntry', 'tinyEntry', 'missingState', 'missingCount', 'missingBuffer', 'missingOffset', 'readonlyEntry', 'nullInterfacePending', 'callerAddEmpty']

def h(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def save(p,x):
 with p.open('x') as f:json.dump(x,f,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
def schedule(a):
 c=json.loads(a.consumption.read_text());base=['frama-c','-wp-why3-config',str(a.why3.resolve()),*c['frontend'],'-acsl-import-keep-unused-symbols','-acsl-import',c['sidecar'],*c['sources'],str(a.contexts.resolve())]
 def wp(out,fct):return ['-wp','-wp-rte','-wp-fct',fct,'-rte-initialized',fct,'-warn-invalid-pointer','-wp-init-const','-wp-no-init-summarize-array','-wp-literals','-wp-pruning','-wp-cache','none','-wp-par','1','-wp-timeout','1','-wp-report-json',str(out/'report.json'),'-wp-session',str(out/'session'),'-wp-script','dry','-wp-prover','qed,alt-ergo,z3,cvc5','-wp-model','Typed','-wp-variant-with-terminates','-wp-alias-vars','systemTicks,__fc_heap_status,__fc_errno']
 def eva(entry):
  fct=','.join([*TARGETS,*HELPERS,entry]);return ['-main',entry,'-then','-warn-invalid-pointer','-rte','-rte-select',fct,'-rte-initialized',fct,'-then','-no-rte','-eva','-eva-msg-key=-initial-state','-eva-precision','4','-eva-no-skip-stdlib-specs','-eva-no-remove-redundant-alarms','-eva-context-depth','2','-eva-context-width','2']
 rows=[]
 def add(name,args,kind,control=None):
  prefix=base[:]
  if control:
   for old,new in control['replacements'].items():assert prefix.count(old)==1;prefix[prefix.index(old)]=new
  rows.append({'name':name,'kind':kind,'argv':prefix+args,'cwd':c['cwd'],'wall_seconds':90,'control':control})
 out=a.out/'parse';add('parse',['-then','-print','-no-unicode','-audit-prepare',str(out/'audit.json'),'-ocode',str(out/'effective.c')],'zero-goal')
 controls=json.loads(a.controls.read_text())['views']
 for control in controls:
  name='parse-'+control['name'];out=a.out/name;add(name,['-then','-print','-no-unicode','-audit-prepare',str(out/'audit.json'),'-ocode',str(out/'effective.c')],'zero-goal-requirement-control',control)
 # Leaves first, then finite actual-body assessment, combined and fresh independent targets.
 for fct in HELPERS:
  name='wp-'+fct;out=a.out/name;add(name,['-then',*wp(out,fct),'-then','-report','-report-csv',str(out/'properties.csv')],'independent-helper-wp')
 for entry in ENTRIES:
  name='eva-'+entry;out=a.out/name;add(name,[*eva(entry),'-then','-from-verify-assigns','-show-indirect-deps','-deps','-then','-report','-report-csv',str(out/'properties.csv')],'finite-eva-from')
 # Missing-input raw-body controls preserve actual implementation alarms separately
 # from imported precondition pruning; no extra requirements or provider changes.
 for entry in ['inactiveNone','emptyQueue','nullEntry','missingState','missingCount','missingOffset']:
  name='eva-original-'+entry;out=a.out/name
  add(name,[*eva(entry),'-then','-from-verify-assigns','-show-indirect-deps','-deps','-then','-report','-report-csv',str(out/'properties.csv')],'finite-original-body-eva-from')
  rows[-1]['argv']=[x for x in rows[-1]['argv'] if x not in ['-acsl-import-keep-unused-symbols','-acsl-import',c['sidecar']]]
 for entry,fct in [(x,TARGETS[0])for x in ['inactiveNone','emptyQueue','actualShort','actualHeader','actualTwo']]:
  name='combined-'+entry;out=a.out/name;add(name,[*eva(entry),'-then','-no-eva',*wp(out,fct),'-then','-report','-report-csv',str(out/'properties.csv')],'finite-eva-wp')
 for fct in [*TARGETS,'falseInactive','falseEmpty','falsePending']:
  name='wp-'+fct;out=a.out/name;add(name,['-then',*wp(out,fct),'-then','-report','-report-csv',str(out/'properties.csv')],'independent-wp')
 for behavior in ['inactive','empty','pending']:
  name='wp-behavior-'+behavior;out=a.out/name;add(name,['-then',*wp(out,TARGETS[0]),'-wp-bhv',behavior,'-then','-report','-report-csv',str(out/'properties.csv')],'independent-selected-behavior-wp')
 for fct in TARGETS:
  name='wp-original-'+fct;out=a.out/name;add(name,['-then',*wp(out,fct),'-then','-report','-report-csv',str(out/'properties.csv')],'independent-original-body-wp')
  rows[-1]['argv']=[x for x in rows[-1]['argv']if x not in ['-acsl-import-keep-unused-symbols','-acsl-import',c['sidecar']]]
 for control in controls:
  name='wp-'+control['name'];out=a.out/name;add(name,['-then',*wp(out,control['function']),'-then','-report','-report-csv',str(out/'properties.csv')],'independent-requirement-control-wp',control)
 # Actual ordinary callers: complete AddStatic attempt and separate all-call requirement scope.
 name='wp-caller-arpAddStaticEntry';out=a.out/name;add(name,['-then',*wp(out,'arpAddStaticEntry'),'-then','-report','-report-csv',str(out/'properties.csv')],'independent-ordinary-caller-wp')
 name='wp-caller-requirements';out=a.out/name;add(name,['-then',*wp(out,'arpAddStaticEntry,arpProcessReply'),'-wp-prop','@requires','-then','-report','-report-csv',str(out/'properties.csv')],'independent-ordinary-call-requirements-wp')
 return rows

def main():
 p=argparse.ArgumentParser();p.add_argument('--comparison-tools',type=Path,required=True);p.add_argument('--canonical-audit',type=Path,required=True);p.add_argument('--interface-metadata',type=Path,required=True);p.add_argument('--consumption',type=Path,required=True);p.add_argument('--controls',type=Path,required=True);p.add_argument('--contexts',type=Path,default=HERE/'contexts.c');p.add_argument('--why3',type=Path,required=True);p.add_argument('--out',type=Path,required=True);p.add_argument('--plan-only',action='store_true');p.add_argument('--parse-only',action='store_true');a=p.parse_args();rows=schedule(a)
 if a.parse_only:rows=[row for row in rows if row['kind'].startswith('zero-goal')]
 if a.plan_only:print(json.dumps(rows,indent=2));return
 assert not a.out.exists() and 'specs' not in a.out.parts;a.out.mkdir(parents=True);save(a.out/'schedule.json',rows);statuses=[];c=json.loads(a.consumption.read_text());assert h(c['sidecar'])==c['sidecar_sha256']
 controls=json.loads(a.controls.read_text());assert all(h(path)==digest for path,digest in controls['input_hashes'].items());metadata=json.loads(a.interface_metadata.read_text());canonical=json.loads(a.canonical_audit.read_text());assert metadata['identities']==['ipv4/arp_cache.c:'+x+':1' for x in TARGETS]
 assert h(a.canonical_audit)==metadata['canonical_binding_report_sha256'];assert metadata['active_sha256']==c['sidecar_sha256']==canonical['candidate_sha256']
 root=Path(c['root']);assert h(root/'ipv4/arp_cache.c')==metadata['target_source_sha256']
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
  if row['kind'].startswith('zero-goal'):
   assert rc==0 and not timeout,'Preflight failure; substantive schedules not started'
   import importlib.util,re,sys
   tools=Path(c['root'])/'proof/frama-c/specs/tools';sys.path.insert(0,str(tools));spec=importlib.util.spec_from_file_location('checked_importer',tools/'import_contracts.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
   expected=dict(c['comparison_effective_contracts']);control=row.get('control')
   if control:
    fn=control['function'];clause=control['normalized_removed_clause'];assert expected[fn].count(clause)==1;expected[fn]=re.sub(r'\s+',' ',expected[fn].replace(clause,'',1)).strip()
   text=(out/'effective.c').read_text();found={r['function']:re.sub(r'\s+',' ',r['body']).strip() for r in m.extract(text) if r['function'] in expected}
   assert found==expected,'Unsupported effective contract change in final parsed schedule'
   audit={'scope':'Exact text equality of all consumed effective contracts; no typedef projection.'}
   save(out/'typedef-comparison.json',audit)
 save(a.out/'statuses.json',statuses)
if __name__=='__main__':main()
