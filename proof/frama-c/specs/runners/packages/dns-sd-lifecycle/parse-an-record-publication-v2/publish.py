"""Captured tests and one-shot source/evidence publication; no acceptance promotion."""
from pathlib import Path
import argparse,hashlib,json,os,re,subprocess

def h(p):
 d=hashlib.sha256()
 with Path(p).open('rb') as f:
  for b in iter(lambda:f.read(1024*1024),b''):d.update(b)
 return d.hexdigest()
def save(p,x):
 with p.open('x') as f:json.dump(x,f,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
def schedules(v):return {n:{k:s['wp'].get(k)for k in ['completed','passed','total','rte_passed','rte_total','report_present','announced','parse_error']}for n,s in v['stages'].items()if 'wp'in s}
def main():
 p=argparse.ArgumentParser();p.add_argument('mode',choices=['tests','seal']);p.add_argument('--root',type=Path,required=True);p.add_argument('--evidence',type=Path,required=True);p.add_argument('--out',type=Path,required=True);p.add_argument('--assets',type=Path,action='append',default=[]);p.add_argument('--scope',type=Path);p.add_argument('--delivery',type=Path);p.add_argument('--pins',type=Path);a=p.parse_args();E=a.evidence.resolve();out=a.out.resolve();assert not out.exists()and 'specs'not in out.parts;out.mkdir(parents=True)
 if a.mode=='tests':
  results=[]
  for name,where,pattern,count in [('policy','proof/frama-c','test_proof_policy.py',31),('features','proof/frama-c/codebase','test_features.py',15)]:
   argv=['python3','-B','-m','unittest','discover','-s',where,'-p',pattern];log=out/(name+'.log');save(out/(name+'-argv.json'),{'argv':argv,'cwd':str(a.root)})
   with log.open('xb')as f:r=subprocess.run(argv,cwd=a.root,stdout=f,stderr=subprocess.STDOUT,timeout=90,env={**os.environ,'PYTHONDONTWRITEBYTECODE':'1'})
   save(out/(name+'-status.json'),{'returncode':r.returncode,'log_sha256':h(log)});assert r.returncode==0;assert re.findall(r'^Ran (\d+) tests? in .+$',log.read_text(),re.M)==[str(count)]and re.search(r'^OK$',log.read_text(),re.M);results.append({'name':name,'argv':argv,'count':count,'log_sha256':h(log)})
  save(out/'result.json',{'tests':results,'scope':'First contemporaneously captured tests for this task; outer full runtime/source capture required. No historical capture extension.'});return
 assert a.scope and a.delivery and a.pins and len(a.assets)>=7
 assert 'PENDING' not in a.scope.read_text()
 validation_map=json.loads((E/'VALIDATION_MAP01.json').read_text());assert str(Path(__file__).parent.parent/'parse-an-record-audit-v3/validate.py') in validation_map['inner_argv']
 assert 'parse-an-record-audit-v3/validate.py' in (Path(__file__).parent/'REPLAY.md').read_text()
 pins=json.loads(a.pins.read_text());assert all(Path(n).is_file()and h(n)==v for n,v in pins.items())
 final=json.loads((E/'validation01/result.json').read_text());native=json.loads((E/'native-audit01/result.json').read_text());tests=json.loads((E/'tests01/result.json').read_text());assert len(final['stages'])==76 and [r['count']for r in tests['tests']]==[31,15]
 captures=[]
 for q in sorted(E.rglob('freeze.json')):
  if q.is_relative_to(out):continue
  directory=q.parent;b=directory/'inputs-before.json';aft=directory/'inputs-after.json';assert b.is_file()and aft.is_file();before=json.loads(b.read_text());after=json.loads(aft.read_text());f=json.loads(q.read_text());stable=before==after and f.get('stable',f.get('unchanged'))is True;assert stable,directory
  st=directory/'status.json';captures.append({'path':str(directory),'count':len(before),'before_sha256':h(b),'after_sha256':h(aft),'stable':stable,'status':json.loads(st.read_text())if st.exists()else None,'scope':'Historical exact capture; failures remain failures. No retroactive scope or current all-input rehash inferred.'})
 for name in ['formal-full01','native-full01','validation-full01','native-audit-full01','tests-full01']:
  c=next(x for x in captures if x['path']==str(E/name));assert c['status'].get('returncode',c['status'].get('exit'))==0,name
 assets={str(q):h(q)for directory in a.assets for q in sorted(directory.rglob('*'))if q.is_file()};raw={str(q.relative_to(E)):h(q)for q in sorted(E.rglob('*'))if q.is_file()and not q.is_relative_to(out)};save(out/'assets-manifest.json',assets);save(out/'raw-manifest.json',raw)
 reports={str(q.relative_to(E)):h(q)for q in E.rglob('result.json')if q.is_file()and not q.is_relative_to(out)}
 result={'identities':['dns_sd/dns_sd_responder_misc.c:dnsSdResponderParseAnRecord:1'],'reviewed':False,'accepted':False,'certified':False,'status':'Investigated; general safety, active parsing/helper/frame/termination closure unresolved','evidence':str(E),'source_packages':[str(x)for x in a.assets],'final_schedules':schedules(final),'general_functions_proved_independent':[],'general_functions_proved_combined':[],'general_functions_proved_intersection':[],'general_functions_proved_union':[],'native':native,'profile_source_binding':json.loads((E/'formal-prepared01/canonical-audit.json').read_text()),'interface_revision':json.loads((E/'formal-prepared01/interfaces.json').read_text()),'body_comparison':json.loads((E/'prepared01/profile-body-audit.json').read_text()),'native_preprocessing':json.loads((E/'source-audit01/preprocessing.json').read_text()),'consumer_audit':{'path':str(E/'source-audit01/consumers.json'),'sha256':h(E/'source-audit01/consumers.json')},'source_selection':{'path':str(E/'source-audit01/effective.json'),'sha256':h(E/'source-audit01/effective.json')},'preparation_history':json.loads((E/'PREPARATION_HISTORY.json').read_text()),'native_scope':'Twenty-three actual native units plus fixture; formal-only socket.c is explicit. Three exact typed delegates, direct IP backend abort only; actual record parsing/comparison helpers are not substituted providers. Finite independent byte/ASCII comparison oracle, actual three-callback caller, readonly/malformed/flag checks are distinct from universal API/provenance/helper closure; native poison is not Eva uninitialized storage.','tests':tests,'capture_closures':captures,'reports':reports,'final_scope':{'path':str(a.scope),'sha256':h(a.scope)},'assets':len(assets),'raw_files':len(raw),'assets_manifest_sha256':h(out/'assets-manifest.json'),'raw_manifest_sha256':h(out/'raw-manifest.json')};save(out/'result.json',result)
 lines=['| Final schedule | Passed/total | RTE passed/total | Completed nonempty export |','|---|---:|---:|---|'];lines += [f"| {n} | {r['passed']}/{r['total']} | {r['rte_passed']}/{r['rte_total']} | {r['completed']} |"for n,r in result['final_schedules'].items()]
 native_summary=f"\n\nNative original/candidate plain/sanitized programs: {len(native['positive'])}; cases per program: {[x['total'] for x in native['positive']]}; negative executions: {len(native['controls'])}; exact commands: {native['commands']}; actual header dependency sets: {native['headers']}. These finite observations are separate from formal closure.\n"
 native_summary+='\n| Negative execution | Observed category | Printed access widths | Spatial region offsets |\n|---|---|---|---|\n'
 for control in native['controls']:
  access=', '.join(x['operation']+str(x['width']) for x in control.get('reported_accesses',[])) or 'not printed'
  regions=', '.join('offset '+str(x['reported_offset'])+'; extent '+str(x['allocation_bytes']) for x in control.get('allocation_geometry',[])) or 'not printed'
  native_summary+='| '+control['name']+' | '+control['category']+' | '+access+' | '+regions+' |\n'
 native_summary+='\nExact first reported frames, source/hash/line, addresses and geometry are in native-audit01/result.json. A UAF remains temporally invalid even when spatial bounds are in range; signal/null-member widths are not inferred. These are local invalid-memory controls, not network reachability findings.\n'
 handoff=a.scope.read_text()+'\n\n'+'\n'.join(lines)+native_summary+f"\n\nThese schedules are separate scopes, not a disjoint goal partition. Actual overlapping identities are recorded and are not added. Full four-part goal identities, seven-field literal CSV, controls, failed exports and exact argv remain in the external read-only reports. The unchanged candidate received actual-body Eva/From, fresh finite combined and independent modular schedules; no prior result fills an open obligation.\n\nEvidence: {E}\nResult SHA256: {h(out/'result.json')}\nAssets: {len(assets)}; raw files: {len(raw)}; closed stable captures: {len(captures)}. Captured31 policy+15feature tests passed. Worker self-review only; reviewed/accepted/certified=false.\n";(out/'HANDOFF.md').write_text(handoff)
 save(out/'SEAL.json',{'result_sha256':h(out/'result.json'),'handoff_sha256':h(out/'HANDOFF.md'),'assets_manifest_sha256':h(out/'assets-manifest.json'),'raw_manifest_sha256':h(out/'raw-manifest.json'),'reviewed':False,'accepted':False,'certified':False})
 for src,dst in [('HANDOFF.md','HANDOFF_DNS_SD_PARSE_AN_RECORD.md'),('result.json','result-dns-sd-parse-an-record.json')]:
  target=a.delivery/dst;assert not target.exists();target.write_bytes((out/src).read_bytes());assert h(target)==h(out/src)
 assert all(h(n)==v for n,v in assets.items());assert all(h(E/n)==v for n,v in raw.items());assert all(h(n)==v for n,v in pins.items());save(out/'POSTSEAL.json',{'assets_verified':len(assets),'raw_verified':len(raw),'seal_sha256':h(out/'SEAL.json'),'capture_manifests_verified':len(captures),'historical_current_input_rehash':'Not claimed; exact closed captures remain source-bound.','prior_pins_verified':len(pins)})
if __name__=='__main__':main()
