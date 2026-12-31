"""Final frozen dependency-first assessment with target-only guarded refinement and source-bound controls."""
from pathlib import Path
import argparse,hashlib,importlib.util,json,os,re,signal,subprocess,sys,time
HERE=Path(__file__).resolve().parent
TARGET='arpRemoveStaticEntry'
HELPERS=['osGetSystemTime','osAcquireMutex','osReleaseMutex','netLock','netUnlock','arpFindEntry','arpChangeState']
ENTRIES=['removeNull','removeEmpty','removeStatic','removeDynamic','removeLateStatic','removeNoMatch','removeDuplicateDynamic','removeReadonlyNoMatch','removeMissingContext','removeMissingState','removeMissingIp','removeReadonlyPermanent','removeFalseNull','removeFalseStatic']
def h(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def load(p):return json.loads(Path(p).read_text())
def save(p,x):
 with p.open('x')as f:json.dump(x,f,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
def schedule(a):
 c=load(a.consumption);rows=[]
 def add(name,args,kind,original=False):
  base=['frama-c','-wp-why3-config',str(a.why3.resolve()),*(c['original_frontend']if original else c['frontend'])]
  if not original:base+=['-acsl-import-keep-unused-symbols','-acsl-import',c['sidecar']]
  rows.append({'name':name,'kind':kind,'argv':base+[*(c['original_sources']if original else c['sources']),str(HERE/'contexts.c'),*args],'cwd':c['original_cwd']if original else c['cwd'],'wall_seconds':90,'original':original})
 def wp(out,fct):return ['-wp','-wp-rte','-wp-fct',fct,'-rte-initialized',fct,'-warn-invalid-pointer','-wp-init-const','-wp-no-init-summarize-array','-wp-literals','-wp-pruning','-wp-cache','none','-wp-par','1','-wp-timeout','1','-wp-report-json',str(out/'report.json'),'-wp-session',str(out/'session'),'-wp-script','dry','-wp-prover','qed,alt-ergo,z3,cvc5','-wp-model','Typed','-wp-variant-with-terminates','-wp-alias-vars','systemTicks,__fc_heap_status,__fc_errno']
 def eva(entry):
  selected=','.join([TARGET,*HELPERS,entry]);return ['-main',entry,'-then','-warn-invalid-pointer','-rte','-rte-select',selected,'-rte-initialized',selected,'-then','-no-rte','-eva','-eva-msg-key=-initial-state','-eva-precision','4','-eva-no-skip-stdlib-specs','-eva-no-remove-redundant-alarms','-eva-context-depth','2','-eva-context-width','2']
 for mode in ['candidate','original']:
  name='parse-'+mode;out=a.out/name;add(name,['-then','-print','-no-unicode','-audit-prepare',str(out/'audit.json'),'-ocode',str(out/'effective.c')],'zero-goal',mode=='original')
 for fct in HELPERS:
  name='wp-'+fct;out=a.out/name;add(name,['-then',*wp(out,fct),'-then','-report','-report-csv',str(out/'properties.csv')],'independent-helper-wp')
 for entry in ENTRIES:
  name='eva-'+entry;out=a.out/name;add(name,[*eva(entry),'-then','-from-verify-assigns','-show-indirect-deps','-deps','-then','-report','-report-csv',str(out/'properties.csv')],'finite-eva-from')
 for entry in ['removeEmpty','removeStatic','removeReadonlyNoMatch','removeMissingState']:
  name='eva-original-'+entry;out=a.out/name;add(name,[*eva(entry),'-then','-from-verify-assigns','-show-indirect-deps','-deps','-then','-report','-report-csv',str(out/'properties.csv')],'finite-original-body-eva-from',True)
 for entry in ['removeNull','removeEmpty','removeStatic','removeDynamic','removeLateStatic','removeReadonlyNoMatch']:
  name='combined-'+entry;out=a.out/name;add(name,[*eva(entry),'-then','-no-eva',*wp(out,TARGET),'-then','-report','-report-csv',str(out/'properties.csv')],'finite-eva-wp')
 name='wp-'+TARGET;out=a.out/name;add(name,['-then',*wp(out,TARGET),'-then','-report','-report-csv',str(out/'properties.csv')],'independent-wp')
 for behavior in ['invalid','no_delete','deletion']:
  name='wp-behavior-'+behavior;out=a.out/name;add(name,['-then',*wp(out,TARGET),'-wp-bhv',behavior,'-then','-report','-report-csv',str(out/'properties.csv')],'selected-behavior-wp')
 variants=load(a.variants)['variants']
 def variant(name,variant,args,kind):
  add(name,args,kind);row=rows[-1];i=row['argv'].index('-acsl-import');row['argv'][i+1]=variants[variant]['path'];row['variant']=variant;row['variant_sha256']=variants[variant]['sha256']
 for key in ['missing_state','missing_ip','missing_write','false_post']:
  name='wp-control-'+key;out=a.out/name;variant(name,key,['-then',*wp(out,TARGET),'-then','-report','-report-csv',str(out/'properties.csv')],'negative-target-wp')
 for key,entry in [('missing_state','removeMissingState'),('missing_ip','removeMissingIp'),('missing_write','removeReadonlyPermanent'),('false_post','removeNull'),('false_post','removeStatic')]:
  name='eva-control-'+key+'-'+entry;out=a.out/name;variant(name,key,[*eva(entry),'-then','-from-verify-assigns','-show-indirect-deps','-deps','-then','-report','-report-csv',str(out/'properties.csv')],'negative-target-eva')
 for entry in ['removeFalseNull','removeFalseStatic']:
  name='wp-'+entry;out=a.out/name;add(name,['-then',*wp(out,entry),'-then','-report','-report-csv',str(out/'properties.csv')],'negative-constructed-caller-wp')
 assert len(rows)==48 and len({x['name']for x in rows})==48
 return rows

def main():
 p=argparse.ArgumentParser()
 for n in ['consumption','why3','canonical_audit','metadata','variants','out']:p.add_argument('--'+n.replace('_','-'),type=Path,required=True)
 p.add_argument('--parse-only',action='store_true');p.add_argument('--plan-only',action='store_true');a=p.parse_args();rows=schedule(a)
 if a.parse_only:rows=[x for x in rows if x['kind']=='zero-goal']
 if a.plan_only:print(json.dumps(rows,indent=2));return
 assert not a.out.exists();a.out.mkdir(parents=True);c=load(a.consumption);meta=load(a.metadata);ca=load(a.canonical_audit)
 assert h(c['sidecar'])==c['sidecar_sha256']==meta['active_sha256']==ca['candidate_sha256'] and h(a.canonical_audit)==meta['canonical_binding_report_sha256']
 root=Path(c['root']);assert h(root/'ipv4/arp.c')==meta['target_source_sha256']
 for rel,digest in c['source_inputs'].items():assert h(Path(c['view'])/'candidate'/rel)==digest
 for rel,digest in c['original_source_inputs'].items():assert h(root.parent/rel)==h(Path(c['view'])/'original'/rel)==digest
 variant_data=load(a.variants);assert variant_data['positive_sha256']==c['sidecar_sha256']
 for item in variant_data['variants'].values():assert h(item['path'])==item['sha256']
 for group,bindings in c['dependencies'].items():
  for path,digest in bindings.items():assert h(path)==digest
 for binding in ca['bindings']:assert h(binding['source'])==binding['source_sha256'] and h(binding['template'])==binding['template_sha256']
 tools=root/'proof/frama-c/specs/tools';sys.path.insert(0,str(tools));spec=importlib.util.spec_from_file_location('checked_importer',tools/'import_contracts.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
 save(a.out/'schedule.json',rows);statuses=[]
 for row in rows:
  out=a.out/row['name'];out.mkdir();save(out/'command.json',row);t=time.monotonic();timeout=False
  with(out/'proof.log').open('xb')as log:
   child=subprocess.Popen(row['argv'],cwd=row['cwd'],stdout=log,stderr=subprocess.STDOUT,start_new_session=True,env={**os.environ,'PYTHONDONTWRITEBYTECODE':'1'})
   try:rc=child.wait(timeout=row['wall_seconds'])
   except subprocess.TimeoutExpired:
    timeout=True;os.killpg(child.pid,signal.SIGTERM)
    try:rc=child.wait(timeout=3)
    except subprocess.TimeoutExpired:os.killpg(child.pid,signal.SIGKILL);rc=child.wait()
  status={'name':row['name'],'kind':row['kind'],'returncode':rc,'timeout':timeout,'elapsed':time.monotonic()-t,'report_exists':(out/'report.json').exists(),'csv_exists':(out/'properties.csv').exists(),'log_sha256':h(out/'proof.log')};save(out/'status.json',status);statuses.append(status);print(json.dumps(status),flush=True)
  if row['kind']=='zero-goal':
   assert rc==0 and not timeout,'Parse failure; stop substantive stages'
   expected=dict(c['comparison_effective_contracts']) if not row['original'] else {x['function']:re.sub(r'\s+',' ',x['body']).strip()for x in m.extract((Path(c['view'])/'bare.c').read_text())}
   found={x['function']:re.sub(r'\s+',' ',x['body']).strip()for x in m.extract((out/'effective.c').read_text())if x['function']in expected};assert found==expected,'Unexpected effective contract merge'
   save(out/'consumption-check.json',{'all_interfaces':len(expected),'matched':True,'original':row['original'],'scope':'Exact consumed effective contracts before analysis; no inference from parsing alone.'})
 save(a.out/'statuses.json',statuses);save(a.out/'result.json',{'stages':len(rows),'statuses':statuses,'scope':'Final same-source dependency-first assessment and explicit negative variants. Actual canonical helpers, finite Eva/From, combined and independent target are separate; sparse/readonly/error domains and unresolved contracts remain explicit. No synthetic aggregate certificate or inherited helper closure.','reviewed':False,'accepted':False,'certified':False})
if __name__=='__main__':main()
