#!/usr/bin/env python3
"""Read-only validation/tests followed by an explicit local unreviewed seal."""
from pathlib import Path
import argparse,hashlib,json,os,re,subprocess
HERE=Path(__file__).resolve().parent

def h(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def save(p,x):
 with p.open('x') as f:json.dump(x,f,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
def run(argv,out):
 save(out.with_suffix('.argv.json'),{'argv':argv,'cwd':str(Path.cwd())})
 with out.open('xb') as f:r=subprocess.run(argv,stdout=f,stderr=subprocess.STDOUT,timeout=90,env={**os.environ,'PYTHONDONTWRITEBYTECODE':'1'})
 save(out.with_suffix('.status.json'),{'returncode':r.returncode,'log_sha256':h(out)});assert r.returncode==0

def main():
 p=argparse.ArgumentParser();p.add_argument('mode',choices=['validate','tests','seal']);p.add_argument('--evidence',type=Path,required=True);p.add_argument('--contracts',type=Path,required=True);p.add_argument('--out',type=Path,required=True);p.add_argument('--delivery',type=Path);a=p.parse_args();E=a.evidence.resolve();out=a.out.resolve();assert not out.exists() and 'specs' not in out.parts;out.mkdir(parents=True)
 if a.mode=='validate':
  argv=['python3','-B',str(HERE/'validate.py'),'--formal',str(E/'formal02'),'--out',str(out/'formal')]
  for name in ['selective-capture01','formal-capture01','formal-capture02','native-prep-capture01','native-capture01']:argv+=['--freeze',str(E/name)]
  run(argv,out/'formal-validator.log')
  run(['python3','-B',str(HERE/'audit_native_preparation.py'),'--run',str(E/'native-prep01'),'--original',str(E/'prepared01/project'),'--candidate',str(E/'selective01/source-view'),'--out',str(out/'native-preparation.json')],out/'preprocessing-validator.log')
  run(['python3','-B',str(HERE/'audit_native.py'),'--run',str(E/'native01'),'--plan',str(E/'NATIVE_PLAN01.json'),'--fixture',str(HERE/'native.c'),'--out',str(out/'native')],out/'native-validator.log')
  save(out/'result.json',{'formal':h(out/'formal/result.json'),'native':h(out/'native/result.json'),'preprocessing':h(out/'native-preparation.json'),'all_passed':True})
 elif a.mode=='tests':
  rows=[]
  for name,where,pattern,count in [('policy','proof/frama-c','test_proof_policy.py',31),('features','proof/frama-c/codebase','test_features.py',15)]:
   argv=['python3','-B','-m','unittest','discover','-s',where,'-p',pattern];log=out/(name+'.log');run(argv,log);text=log.read_text();counts=re.findall(r'^Ran (\d+) tests? in .+$',text,re.M);assert counts==[str(count)] and re.search(r'^OK$',text,re.M);rows.append({'name':name,'argv':argv,'count':count,'log_sha256':h(log)})
  save(out/'result.json',{'tests':rows,'qualification':'Contemporaneous outer capture records explicit private source/proof/model/tool inputs; no claim about uncaptured SDK roots.'})
 else:
  assert a.delivery and a.delivery.is_dir();v=json.loads((E/'validation01/result.json').read_text());assert v['all_passed'];tests=json.loads((E/'tests01/result.json').read_text());assert [x['count'] for x in tests['tests']]==[31,15]
  for phase in ['validation-capture01','tests-capture01']:
   assert json.loads((E/phase/'freeze.json').read_text())['stable'] and json.loads((E/phase/'status.json').read_text())['returncode']==0
  assets={str(p):h(p) for root in [HERE,a.contracts] for p in sorted(root.rglob('*')) if p.is_file() and '__pycache__' not in p.parts}
  raw={str(p.relative_to(E)):h(p) for p in sorted(E.rglob('*')) if p.is_file() and not p.is_relative_to(out) and '__pycache__' not in p.parts}
  save(out/'assets-manifest.json',assets);save(out/'raw-manifest.json',raw)
  formal=json.loads((E/'validation01/formal/result.json').read_text());native=json.loads((E/'validation01/native/result.json').read_text());counts={name:{k:s['wp'].get(k) for k in ['completed','passed','total','rte_passed','rte_total']} for name,s in formal['stages'].items() if 'wp' in s}
  result={'identity':'dns_sd/dns_sd_responder_misc.c:dnsSdResponderChangeState:1','status':'investigated-general-and-bounded-no-callback; unresolved','reviewed':False,'accepted':False,'certified':False,'evidence':str(E),'source_package':str(HERE),'contracts_package':str(a.contracts),'independent_and_combined_scopes':counts,'native':{'commands':native['commands'],'positive_programs':len(native['positive']),'cases_per_program':35,'controls':len(native['controls']),'actual_header_sets':len(native['headers'])},'tests':tests,'scope_document':{'path':str(HERE/'FINAL_SCOPE02.md'),'sha256':h(HERE/'FINAL_SCOPE02.md')},'assets':len(assets),'raw_files':len(raw),'assets_manifest_sha256':h(out/'assets-manifest.json'),'raw_manifest_sha256':h(out/'raw-manifest.json'),'limitations':['General target has open callback/lifetime/initialization/runtime/call cuts.','No-callback initialized timestamp remains open independently.','Tick general schedule timed out with no JSON.','Finite combined19/19 schedules each have zero exported RTE and are not universal proofs.','Control invalid-memory cases are domain/lifetime diagnostics, not confirmed implementation defects.','Full-catalog importer failures and initial interrupted sequence remain historical diagnostics.','No source/model/provider or shared acceptance changes.']}
  save(out/'result.json',result)
  handoff=f'''# DNS-SD ChangeState handoff\n\nGeneral callback investigation remains unresolved; reviewed/accepted/certified are false.\n\nFinal independent target: {counts['wp-target']['passed']}/{counts['wp-target']['total']}, RTE {counts['wp-target']['rte_passed']}/{counts['wp-target']['rte_total']}. Selected no_callback: {counts['wp-no-callback']['passed']}/{counts['wp-no-callback']['total']}, zero exported RTE; initialized timestamp remains open. Actual Tick: 90 seconds/no JSON. Each of three finite Eva→WP schedules exported19/19 and zero RTE; callback-inactive behavior clauses do not imply callback output preservation. Helpers/controls are separate in result.json.\n\nNative: four35-case original/candidate plain/sanitized runs,26 effective sanitizer/assertion/exclusion controls,98 exact commands,20 before/after actual-M sets. Actual callback mutations, cached-context/re-read lock routing, readonly unused context storage, target-only service-free and actual Tick tie-break behavior observed. Callback-free context UAF and NULL lock contexts expose unresolved dynamic lifetime/call requirements. They need not violate this candidate's entry clauses; no enforced candidate exclusion or confirmed production bug is claimed.\n\nFour explicit sidecars are selectively imported into original bodies with exact effective-interface checks; other interfaces/body annotations and original libc origins remain intact. Private no-RTOS helper contracts are independently tested but not centrally accepted. Actual core/socket.c closes the missing SOCKET_DEFAULT_MSG definition in final02; formal01 failures/interrupt and all full-catalog setup failures remain preserved. One source-closure refinement, no requirement/body/model changes. No combined best-of count.\n\nFull scope: {HERE/'FINAL_SCOPE02.md'}\nReports and replay maps: {E}\nSource runner: {HERE}\nContracts: {a.contracts}\nResult SHA256: {h(out/'result.json')}\nAssets: {len(assets)}; raw files: {len(raw)}. Captured31 policy and15 feature tests pass.\n\nReplay: materialize using selective_prepare.py with a fresh compatible baseline/private snapshot and explicit paths, then replay_formal02.py --consumption ... --why3 ... --out ...; replay_native.py accepts explicit original/candidate roots, native profile, header manifest and output. validate.py accepts a fresh formal output and explicit closed capture paths. See recorded command maps for exact profiles, headers and source closure; no old saved state is reused.\n\nNext source-only preparations: dnsSdResponderSendProbe, then dnsSdResponderSendAnnouncement. No new analysis started before this seal.\n'''
  (out/'HANDOFF.md').write_text(handoff);save(out/'SEAL.json',{'result_sha256':h(out/'result.json'),'handoff_sha256':h(out/'HANDOFF.md'),'assets_manifest_sha256':h(out/'assets-manifest.json'),'raw_manifest_sha256':h(out/'raw-manifest.json'),'reviewed':False,'accepted':False,'certified':False})
  for src,dst in [('HANDOFF.md','HANDOFF_DNS_SD_CHANGE_STATE.md'),('result.json','result-dns-sd-change-state.json')]:
   target=a.delivery/dst;assert not target.exists();target.write_bytes((out/src).read_bytes());assert h(target)==h(out/src)
  assert all(Path(path).is_file() and h(Path(path))==digest for path,digest in assets.items());assert all((E/path).is_file() and h(E/path)==digest for path,digest in raw.items())
  save(out/'POSTSEAL.json',{'asset_files_verified':len(assets),'raw_files_verified':len(raw),'source_packages_unchanged':True,'seal_sha256':h(out/'SEAL.json')})
 print(json.dumps({'mode':a.mode,'out':str(out),'success':True}))
if __name__=='__main__':main()
