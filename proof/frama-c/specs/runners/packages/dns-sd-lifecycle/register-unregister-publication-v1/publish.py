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
 pins=json.loads(a.pins.read_text());assert all(Path(n).is_file()and h(n)==v for n,v in pins.items())
 initial=json.loads((E/'validation-initial01/result.json').read_text());final=json.loads((E/'validation-final02/result.json').read_text());native=json.loads((E/'native-audit02/result.json').read_text());tests=json.loads((E/'tests01/result.json').read_text());assert len(initial['stages'])==63 and len(final['stages'])==64 and [r['count']for r in tests['tests']]==[31,15]
 captures=[]
 for q in sorted(E.rglob('freeze.json')):
  if q.is_relative_to(out):continue
  directory=q.parent;b=directory/'inputs-before.json';aft=directory/'inputs-after.json';assert b.is_file()and aft.is_file();before=json.loads(b.read_text());after=json.loads(aft.read_text());f=json.loads(q.read_text());stable=before==after and f.get('stable',f.get('unchanged'))is True;assert stable,directory
  st=directory/'status.json';captures.append({'path':str(directory),'count':len(before),'before_sha256':h(b),'after_sha256':h(aft),'stable':stable,'status':json.loads(st.read_text())if st.exists()else None,'scope':'Historical exact capture; failures remain failures. No current all-input rehash or retroactive coverage inferred.'})
 for name in ['formal-full01','formal-full02','native-full01','validation-initial-full01','native-audit-full02','native-identity-full03','validation-final-full02','tests-full01']:
  c=next(x for x in captures if x['path']==str(E/name));assert c['status'].get('returncode',c['status'].get('exit'))==0,name
 assets={str(q):h(q)for directory in a.assets for q in sorted(directory.rglob('*'))if q.is_file()};raw={str(q.relative_to(E)):h(q)for q in sorted(E.rglob('*'))if q.is_file()and not q.is_relative_to(out)};save(out/'assets-manifest.json',assets);save(out/'raw-manifest.json',raw)
 reports={str(q.relative_to(E)):h(q)for q in E.rglob('result.json')if q.is_file()and not q.is_relative_to(out)}
 result={'identities':['dns_sd/dns_sd_responder.c:dnsSdResponderRegisterService:1','dns_sd/dns_sd_responder.c:dnsSdResponderUnregisterService:1'],'reviewed':False,'accepted':False,'certified':False,'status':'Investigated; general proof and selected runtime/frame/initialization/dependency obligations remain open','evidence':str(E),'source_packages':[str(x)for x in a.assets],'initial_schedules':schedules(initial),'final_schedules':schedules(final),'general_functions_proved_independent':[],'general_functions_proved_combined':[],'general_functions_proved_intersection':[],'general_functions_proved_union':[],'native':native,'native_geometry_postprocessing_correction':json.loads((E/'NATIVE_GEOMETRY_DELTA_AUDIT02.json').read_text()),'profile_interpretation_correction':json.loads((E/'PROFILE_INTERPRETATION01.json').read_text()),'source_selection':json.loads((E/'SOURCE_SELECTION01.json').read_text()),'loop_revision':json.loads((E/'FUNCTION_BODY_DELTA02.json').read_text()),'failed_identity_capture':json.loads((E/'NATIVE_IDENTITY_COVERAGE_DIAGNOSTIC02.json').read_text()),'native_scope':'Initial annotations and 20-unit native closure plus fixture only; final primary source preprocessing identity checked separately; formal-only socket.c unit unchanged, no native-count transfer. Standard libc and captured ABI limitations retained.','tests':tests,'capture_closures':captures,'reports':reports,'final_scope':{'path':str(a.scope),'sha256':h(a.scope)},'assets':len(assets),'raw_files':len(raw),'assets_manifest_sha256':h(out/'assets-manifest.json'),'raw_manifest_sha256':h(out/'raw-manifest.json')};save(out/'result.json',result)
 tables=[]
 for label,key in [('Initial','initial_schedules'),('Final','final_schedules')]:
  lines=['| '+label+' schedule | Passed/total | RTE passed/total | Completed nonempty export |','|---|---:|---:|---|'];lines += [f"| {n} | {r['passed']}/{r['total']} | {r['rte_passed']}/{r['rte_total']} | {r['completed']} |"for n,r in result[key].items()];tables.append('\n'.join(lines))
 handoff=a.scope.read_text()+'\n\n'+'\n\n'.join(tables)+f"\n\nSchedules overlap; these counts are not added. The final function/helper interfaces and source sets equal initial ones; only checked loop annotations differ. Full four-part goal identities, seven-field CSV, failure exports, controls and argv are in the external read-only reports.\n\nEvidence: {E}\nResult SHA256: {h(out/'result.json')}\nAssets: {len(assets)}; raw files: {len(raw)}; closed stable captures: {len(captures)}. Captured31 policy+15feature tests passed. Worker self-review only; reviewed/accepted/certified=false.\n";(out/'HANDOFF.md').write_text(handoff)
 save(out/'SEAL.json',{'result_sha256':h(out/'result.json'),'handoff_sha256':h(out/'HANDOFF.md'),'assets_manifest_sha256':h(out/'assets-manifest.json'),'raw_manifest_sha256':h(out/'raw-manifest.json'),'reviewed':False,'accepted':False,'certified':False})
 for src,dst in [('HANDOFF.md','HANDOFF_DNS_SD_REGISTER_UNREGISTER.md'),('result.json','result-dns-sd-register-unregister.json')]:
  target=a.delivery/dst;assert not target.exists();target.write_bytes((out/src).read_bytes());assert h(target)==h(out/src)
 assert all(h(n)==v for n,v in assets.items());assert all(h(E/n)==v for n,v in raw.items());assert all(h(n)==v for n,v in pins.items());save(out/'POSTSEAL.json',{'assets_verified':len(assets),'raw_verified':len(raw),'seal_sha256':h(out/'SEAL.json'),'capture_manifests_verified':len(captures),'historical_current_input_rehash':'Not claimed; exact closed captures remain source-bound.','prior_pins_verified':len(pins)})
if __name__=='__main__':main()
