"""Captured local tests and one-shot source-bound NTP handoff, never acceptance."""
from pathlib import Path
import argparse,hashlib,json,os,re,subprocess
def h(path):
 digest=hashlib.sha256()
 with Path(path).open('rb') as stream:
  for chunk in iter(lambda:stream.read(1024*1024),b''):digest.update(chunk)
 return digest.hexdigest()
def load(path):return json.loads(Path(path).read_text())
def save(path,data):
 with path.open('x') as stream:json.dump(data,stream,indent=2);stream.write('\n');stream.flush();os.fsync(stream.fileno())
def schedule_report(report):
 return {name:{key:stage['wp'].get(key) for key in ['completed','passed','total','rte_passed','rte_total','report_present','sha256','announced','parse_error']} for name,stage in report['stages'].items() if 'wp' in stage}
def main():
 p=argparse.ArgumentParser();p.add_argument('mode',choices=['tests','seal']);p.add_argument('--root',type=Path,required=True);p.add_argument('--evidence',type=Path,required=True);p.add_argument('--out',type=Path,required=True);p.add_argument('--assets',type=Path,action='append',default=[]);p.add_argument('--scope',type=Path);p.add_argument('--delivery',type=Path);a=p.parse_args();e=a.evidence.resolve();out=a.out.resolve();assert not out.exists() and 'specs' not in out.parts;out.mkdir(parents=True)
 if a.mode=='tests':
  results=[]
  for name,where,pattern,count in [('policy','proof/frama-c','test_proof_policy.py',31),('features','proof/frama-c/codebase','test_features.py',15)]:
   argv=['python3','-B','-m','unittest','discover','-s',where,'-p',pattern];log=out/(name+'.log');save(out/(name+'-argv.json'),{'argv':argv,'cwd':str(a.root)})
   with log.open('xb') as stream:result=subprocess.run(argv,cwd=a.root,stdout=stream,stderr=subprocess.STDOUT,timeout=90,env={**os.environ,'PYTHONDONTWRITEBYTECODE':'1'})
   save(out/(name+'-status.json'),{'returncode':result.returncode,'log_sha256':h(log)});assert result.returncode==0
   text=log.read_text();assert re.findall(r'^Ran (\d+) tests? in .+$',text,re.M)==[str(count)] and re.search(r'^OK$',text,re.M);results.append({'name':name,'argv':argv,'count':count,'log_sha256':h(log)})
  save(out/'result.json',{'tests':results,'scope':'First tests for this task under a contemporaneous outer runtime/source capture. No historical test capture is inferred.'});return
 assert a.scope and a.delivery and a.assets and 'PENDING' not in a.scope.read_text()
 anchors=load(e/'PREDECESSOR_ANCHORS.json')['files'];assert all(h(path)==digest for path,digest in anchors.items())
 initial=load(e/'validation01/result.json');final=load(e/'validation03/result.json');native=load(e/'native-audit03/result.json');tests=load(e/'tests01/result.json')
 assert len(initial['stages'])==len(final['stages'])==64 and [x['count'] for x in tests['tests']]==[31,15]
 assert native['commands']==124 and len(native['positive'])==4 and len(native['controls'])==20
 assert 'repaired-dumps-audit-v3/validate.py' in ' '.join(load(e/'VALIDATION_MAP03.json')['inner_argv'])
 old_consumption=load(e/'preparation-audit02/consumption.json');new_consumption=load(e/'prepared02/consumption.json')
 assert old_consumption['source_inputs']==new_consumption['source_inputs']
 assert old_consumption['candidate_functions']==new_consumption['candidate_functions']
 assert [x.replace(str(e/'prepared01'),str(e/'prepared02')) for x in old_consumption['frontend']]==new_consumption['frontend']
 source_argv_pairs=[]
 assert len(old_consumption['sources'])==len(new_consumption['sources'])==19
 for old_source,new_source in zip(old_consumption['sources'],new_consumption['sources']):
  mapped=old_source.replace(str(e/'prepared01'),str(e/'prepared02'))
  common_names=['os_port_none.c','cpu_endian.c','debug.c']
  if mapped!=new_source:
   assert Path(old_source).name in common_names
   assert Path(old_source)==e/'snapshot02/project/Common'/Path(old_source).name
   assert Path(new_source)==e/'prepared02/candidate/CycloneTCP/../Common'/Path(old_source).name
  assert h(old_source)==h(new_source)
  source_argv_pairs.append({'retained_path':old_source,'exploratory_path':new_source,'sha256':h(old_source),'root_mapping_suffices':mapped==new_source})
 captures=[]
 for freeze in sorted(directory/'freeze.json' for directory in e.iterdir() if directory.is_dir() and (directory/'freeze.json').is_file()):
  directory=freeze.parent;before=directory/'inputs-before.json';after=directory/'inputs-after.json';assert before.is_file() and after.is_file()
  b=load(before);f=load(freeze);assert b==load(after) and f.get('stable',f.get('unchanged')) is True,directory
  status=directory/'status.json';captures.append({'path':str(directory),'count':len(b),'before_sha256':h(before),'after_sha256':h(after),'stable':True,'status':load(status) if status.exists() else None,'scope':'Exact historical capture, including failures; no retrospective scope extension or current rehash of every old runtime input.'})
 snapshots=[]
 for name in ['snapshot01','snapshot02']:
  directory=e/name;ready=load(directory/'READY.json');assert ready['stable'] is True
  assert load(directory/'inputs-before.json')==load(directory/'inputs-after.json')
  assert h(directory/'inputs-before.json')==ready['inputs_before_sha256'] and h(directory/'inputs-after.json')==ready['inputs_after_sha256']
  snapshots.append({'path':str(directory),'ready_sha256':h(directory/'READY.json'),'ready':ready,'used_for_analysis':name=='snapshot02'})
 for name in ['formal-full01','native-full03','validation-full01','validation-full03','native-audit-full03','tests-full01']:
  capture=next(x for x in captures if x['path']==str(e/name));assert capture['status'].get('returncode',capture['status'].get('exit'))==0,name
 # The native programs ran before revision2; verify exact executable-source
 # applicability rather than silently assigning them the new contract scope.
 applicability=[]
 for path,digest in native['source_inputs'].items():
  original=Path(path);alternate=Path(path.replace(str(e/'prepared01/candidate'),str(e/'prepared02/candidate')))
  assert h(original)==digest and h(alternate)==digest
  applicability.append({'native_source':str(original),'exploratory_revision2_view_source':str(alternate),'identical_sha256':digest})
 for name in ['ntp/ntp_debug.c','ntp/ntp_debug.h']:
  before=e/'prepared01/candidate/CycloneTCP'/name;after=e/'prepared02/candidate/CycloneTCP'/name;assert before.read_bytes()==after.read_bytes()
  applicability.append({'native_source':str(before),'exploratory_revision2_view_source':str(after),'identical_sha256':h(before)})
 save(out/'native-source-applicability.json',{'bindings':applicability,'scope':'Exact original-body C/H identity between the tested native view and the untested revision2 view. Retained formal01/native scopes remain revision1; no proof or native contract validation is transferred. Full consumed header identities stay in the native report.'})
 assets={str(path):h(path) for directory in a.assets for path in sorted(directory.rglob('*')) if path.is_file()}
 raw={str(path.relative_to(e)):h(path) for path in sorted(e.rglob('*')) if path.is_file() and not path.is_relative_to(out)}
 save(out/'assets-manifest.json',assets);save(out/'raw-manifest.json',raw)
 reports={str(path.relative_to(e)):h(path) for path in e.rglob('result.json') if path.is_file() and not path.is_relative_to(out)}
 result={'identities':['ntp/ntp_debug.c:ntpDumpExtensions:1','ntp/ntp_debug.c:ntpDumpPacket:1'],'reviewed':False,'accepted':False,'certified':False,'status':'Investigated; general logging/helper/frame/runtime and ordinary-caller closure remains unresolved','evidence':str(e),'source_packages':[str(x) for x in a.assets],'earlier_reader':{'path':str(e/'validation01/result.json'),'sha256':h(e/'validation01/result.json'),'qualification':'Same formal01 reports; conservative false-row mismatch corrected read-only by validation03.'},'final_schedules':schedule_report(final),'general_functions_proved_independent':[],'general_functions_proved_combined':[],'general_functions_proved_intersection':[],'general_functions_proved_union':[],'native':native,'native_source_applicability':{'path':str(out/'native-source-applicability.json'),'sha256':h(out/'native-source-applicability.json')},'canonical_binding':load(e/'formal-prepared01/canonical-audit.json'),'interface_revision':load(e/'formal-prepared01/interfaces.json'),'body_comparison':load(e/'prepared01/profile-body-audit.json'),'typedef_comparison':old_consumption['typedef_comparison'],'native_preprocessing':load(e/'native-prepared02/preprocessing.json'),'native_preparation_scope':'112 logical GCC checks, comprising18 explicitly reused successful nonfixture checks and94 fresh checks after a fixture header-order correction. Initial20-command failure remains separate. Execution124 actual commands is distinct from the earlier failed120-count plan assertion.','tests':tests,'capture_closures':captures,'reports':reports,'final_scope':{'path':str(a.scope),'sha256':h(a.scope)},'assets':len(assets),'raw_files':len(raw),'assets_manifest_sha256':h(out/'assets-manifest.json'),'raw_manifest_sha256':h(out/'raw-manifest.json'),'prior_anchors':len(anchors)}
 result['source_snapshots']=snapshots
 result['exploratory_refinement_source_identity']={'original_c_h_files':len(new_consumption['source_inputs']),'source_inputs_identical':True,'frontend_argv_identical_after_view_root_mapping':True,'source_argv_pairs':source_argv_pairs,'source_argv_qualification':'Sixteen project units map by view root; three exact byte-identical Common units move from snapshot02/project/Common to private candidate/Common. This path distinction was omitted by failed publication01; no revised analysis ran.','scope':'Same captured C/H source universe, helper clauses and profile in the untested refinement preparation. Only the two mapped Packet requirements change; no equivalence between the old and new storage predicates is assumed.'}
 diagnostic=load(e/'refinement-diagnostic01/result.json')
 assert diagnostic['executed_stages']==1 and diagnostic['substantive_stages_executed']==0
 result['untested_refinement']=diagnostic
 result['retained_candidate_revision']='repaired-dumps-v1'
 save(out/'result.json',result)
 lines=['| Final schedule | Passed/total | RTE passed/total | Completed nonempty export |','|---|---:|---:|---|']
 lines += [f"| {name} | {r['passed']}/{r['total']} | {r['rte_passed']}/{r['rte_total']} | {r['completed']} |" for name,r in result['final_schedules'].items()]
 text=a.scope.read_text()+'\n\n'+'\n'.join(lines)+'\n\nSchedules overlap and are not added into a certificate. The initial candidate remains the retained source-bound attempt; untested revision2 is separate; full four-part goal keys, strict passed verdicts, seven-field literal CSV and all failed/empty exports remain external.\n\n'
 text+=f"Native: {len(native['positive'])} original/candidate plain/sanitized programs, {[x['total'] for x in native['positive']]} finite cases, {len(native['controls'])} negative executions, {native['commands']} commands, {native['headers']} actual dependency sets. Exact control categories, first frames/source hashes, printed widths and numerical allocation geometry are in native-audit03/result.json. No missing access width is inferred.\n\n"
 text+=f"Evidence: {e}\nResult SHA256: {h(out/'result.json')}\nAssets: {len(assets)}; raw files: {len(raw)}; closed stable captures: {len(captures)}; prior anchors: {len(anchors)}. Captured31 policy+15feature tests passed. Worker self-review only; reviewed/accepted/certified=false.\n"
 (out/'HANDOFF.md').write_text(text)
 save(out/'SEAL.json',{'result_sha256':h(out/'result.json'),'handoff_sha256':h(out/'HANDOFF.md'),'assets_manifest_sha256':h(out/'assets-manifest.json'),'raw_manifest_sha256':h(out/'raw-manifest.json'),'reviewed':False,'accepted':False,'certified':False})
 for src,name in [('HANDOFF.md','HANDOFF_REPAIRED_NTP_DUMPS.md'),('result.json','result-repaired-ntp-dumps.json')]:
  path=a.delivery/name;assert not path.exists();path.write_bytes((out/src).read_bytes());assert h(path)==h(out/src)
 assert all(h(path)==digest for path,digest in assets.items());assert all(h(e/path)==digest for path,digest in raw.items());assert all(h(path)==digest for path,digest in anchors.items())
 save(out/'POSTSEAL.json',{'assets_verified':len(assets),'raw_verified':len(raw),'prior_anchors_verified':len(anchors),'capture_manifests_verified':len(captures),'seal_sha256':h(out/'SEAL.json'),'historical_current_runtime_rehash':'Not claimed; exact closed captures remain source-bound.'})
if __name__=='__main__':main()
