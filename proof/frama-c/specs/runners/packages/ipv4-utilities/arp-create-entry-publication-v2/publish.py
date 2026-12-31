"""Captured local tests and one-shot source-bound ARP borrowed-slot creation handoff, never acceptance."""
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
 final=load(e/'validation01/result.json');native=load(e/'native-audit01/result.json');tests=load(e/'tests01/result.json');report=load(e/'final-report01/result.json');assert report['native_attribution_verified']==28 and len(report['finite_contexts'])==33
 assert len(final['stages'])==69 and [x['count'] for x in tests['tests']]==[31,15]
 assert native['commands']==144 and len(native['positive'])==4 and len(native['controls'])==28
 captures=[]
 for freeze in sorted(directory/'freeze.json' for directory in e.iterdir() if directory.is_dir() and (directory/'freeze.json').is_file()):
  directory=freeze.parent;before=directory/'inputs-before.json';after=directory/'inputs-after.json';assert before.is_file() and after.is_file()
  b=load(before);f=load(freeze);assert b==load(after) and f.get('stable',f.get('unchanged')) is True,directory
  status=directory/'status.json';captures.append({'path':str(directory),'count':len(b),'before_sha256':h(before),'after_sha256':h(after),'stable':True,'status':load(status) if status.exists() else None,'scope':'Exact historical capture, including failures; no retrospective scope extension or current rehash of every old runtime input.'})
 for name in ['formal-full01','native-full01','validation-full01','native-audit-full01','reader-controls-full01','tests-full01','final-report-full01']:
  capture=next(x for x in captures if x['path']==str(e/name));assert capture['status'].get('returncode',capture['status'].get('exit'))==0,name
 ready=load(e/'snapshot01/READY.json');assert ready['stable'] is True
 assert load(e/'snapshot01/inputs-before.json')==load(e/'snapshot01/inputs-after.json')
 assert h(e/'snapshot01/inputs-before.json')==ready['inputs_before_sha256']
 consumption=load(e/'consumption01/consumption.json')
 source_inputs=consumption['source_inputs'];root=Path(consumption['root'])
 for name,digest in source_inputs.items():assert h(root.parent/name)==digest,name
 assets={str(path):h(path) for directory in a.assets for path in sorted(directory.rglob('*')) if path.is_file()}
 raw={str(path.relative_to(e)):h(path) for path in sorted(e.rglob('*')) if path.is_file() and not path.is_relative_to(out)}
 save(out/'assets-manifest.json',assets);save(out/'raw-manifest.json',raw)
 reports={str(path.relative_to(e)):h(path) for path in e.rglob('result.json') if path.is_file() and not path.is_relative_to(out)}
 result={'identities':['ipv4/arp_cache.c:arpCreateEntry:1'],'reviewed':False,'accepted':False,'certified':False,'status':'Current-source borrowed cache-slot selection, clearing and eviction investigation; general cleanup, timestamp/init, ownership, frame and caller obligations remain open.','evidence':str(e),'source_packages':[str(x) for x in a.assets],'final_schedules':schedule_report(final),'general_functions_proved_independent':[],'general_functions_proved_combined':[],'general_functions_proved_intersection':[],'general_functions_proved_union':[],'native':native,'final_report':{'path':str(e/'final-report01/result.json'),'sha256':h(e/'final-report01/result.json')},'preparation_history':{'caller_census_failure':str(e/'formal-readiness01/0.log'),'scope':'Readiness01 rejected overbroad affected-caller selection ProcessRequest before GCC/Frama commands. Readiness02 removes only that selection. Preparation-v1 was mapped but never executed; v2 places unchanged new requirements before original termination/exit clauses.'},'selection_omission_audit':{'path':str(e/'selection-audit01/result.json'),'sha256':h(e/'selection-audit01/result.json'),'scope':'Actual baseline argv omitted generated interfaces, entries and strategies explicitly recorded; The omitted ipv4UpdateOutStats C contract is outside Create/cleanup closure but reachable from ordinary caller send paths; its remaining public hypothesis is captured. Memory helpers are actual loaded C.'},'canonical_binding':load(e/'formal-readiness02/canonical-audit.json'),'interface_revision':load(e/'formal-readiness02/interfaces.json'),'source_inputs':source_inputs,'snapshot':{'ready':ready,'ready_sha256':h(e/'snapshot01/READY.json')},'consumption':{'path':str(e/'consumption01/consumption.json'),'sha256':h(e/'consumption01/consumption.json'),'effective_interfaces':len(consumption['comparison_effective_contracts']),'scope':'Exact equality of502 effective interfaces between annotated reference and imported original bodies. Original C/H and loops retained; new guarded requirements/posts/behaviors additive. Existing canonical clock and noRTOS mutex clauses imported against actual bodies without proof-header providers;80 printed bodies exact and20 exact brace-only print pairs qualified. No substantive contract refinement or historical proof transfer.'},'native_preprocessing':{'original_candidate':load(e/'native-prepared01/preprocessing.json'),'scope':'All24 actual-M sets and12 original/candidate preprocessing pairs bound to native-source-v1; strict fixture code-generation checks retained. No compiler diagnostic exceptions beyond inherited unused-parameter handling. Native01 and formal01 share the same candidate01 annotation/source set. Candidate native C/H is byte-identical to original; two exact-type observers always delegate; the clock observer explicitly mutates the actual volatile counter after its first real sample. ACSL clauses are neither executed nor proved by native tests.'},'tests':tests,'capture_closures':captures,'reports':reports,'final_scope':{'path':str(a.scope),'sha256':h(a.scope)},'assets':len(assets),'raw_files':len(raw),'assets_manifest_sha256':h(out/'assets-manifest.json'),'raw_manifest_sha256':h(out/'raw-manifest.json'),'historical_task_scope':'Reserved Create body. Original fixed15-second timeout baseline and exact omitted generated interfaces/strategies remain diagnostic. Initial readiness caller-selection failure preserved; native closed before formal. Candidate/function/helper clauses unchanged throughout. No historical helper proof transfer.'}
 for name in ['wp-arpCreateEntry']:
  w=final['stages'][name].get('wp',{})
  if w.get('completed') and w['passed']==w['total']:
   result['general_functions_proved_independent'].append(name.removeprefix('wp-'))
 result['conditional_complete_target_schedules']=result['general_functions_proved_independent'][:]
 result['general_functions_proved_independent']=[]
 result['general_functions_proved_union']=[]
 result['proof_list_qualification']='Completed target schedules under captured imported contracts only; helper closure must be checked separately. Combined runs are finite contexts and are never general proofs.'
 bindings=result['interface_revision']['helper_candidates']['resolved_predecessors']
 for item in bindings.values():assert h(item['path'])==item['sha256']
 result['replay_portability']={'historical_resolved_predecessor_bindings':bindings,'package_relative_resolution':True,'current_bound_sources_verified':True,'qualification':'Replay maps derive project/evidence paths from explicit --evidence; checked predecessor templates resolve package-relative with exact hashes and pre-analysis capture membership. Historical resolved paths remain recorded. A full relocated replay and different installed-tool/ABI profile are not claimed.'}
 save(out/'result.json',result)
 lines=['| Final schedule | Passed/total | RTE passed/total | Completed nonempty export |','|---|---:|---:|---|']
 lines += [f"| {name} | {r['passed']}/{r['total']} | {r['rte_passed']}/{r['rte_total']} | {r['completed']} |" for name,r in result['final_schedules'].items()]
 text=a.scope.read_text()+'\n\n'+'\n'.join(lines)+'\n\nSchedule goal-key overlaps are reported explicitly by validation; missing exports prevent comparison for those pairs. Schedules are not added into a certificate. Full four-part goal keys, strict passed verdicts, seven-field literal CSV and all failed/empty exports remain external.\n\n'
 text+=f"Native: {len(native['positive'])} original/candidate plain/sanitized programs, {[x['total'] for x in native['positive']]} finite cases, {len(native['controls'])} negative executions, {native['commands']} commands, {native['headers']} actual dependency sets. Exact control categories, first frames/source hashes, printed widths and numerical allocation geometry are in native-audit01/result.json. No missing access width is inferred.\n\n"
 text+='Replay portability: '+result['replay_portability']['qualification']+'\n\n'
 text+=f"Evidence: {e}\nResult SHA256: {h(out/'result.json')}\nAssets: {len(assets)}; raw files: {len(raw)}; closed stable captures: {len(captures)}. Captured31 policy+15feature tests passed. Worker self-review only; reviewed/accepted/certified=false.\n"
 (out/'HANDOFF.md').write_text(text)
 save(out/'SEAL.json',{'result_sha256':h(out/'result.json'),'handoff_sha256':h(out/'HANDOFF.md'),'assets_manifest_sha256':h(out/'assets-manifest.json'),'raw_manifest_sha256':h(out/'raw-manifest.json'),'reviewed':False,'accepted':False,'certified':False})
 for src,name in [('HANDOFF.md','HANDOFF_ARP_CREATE_ENTRY.md'),('result.json','result-arp-create-entry.json')]:
  path=a.delivery/name;assert not path.exists();path.write_bytes((out/src).read_bytes());assert h(path)==h(out/src)
 assert all(h(path)==digest for path,digest in assets.items());assert all(h(e/path)==digest for path,digest in raw.items());assert all(h(path)==digest for path,digest in anchors.items())
 save(out/'POSTSEAL.json',{'assets_verified':len(assets),'raw_verified':len(raw),'capture_manifests_verified':len(captures),'seal_sha256':h(out/'SEAL.json'),'historical_current_runtime_rehash':'Not claimed; exact closed captures remain source-bound.'})
if __name__=='__main__':main()
