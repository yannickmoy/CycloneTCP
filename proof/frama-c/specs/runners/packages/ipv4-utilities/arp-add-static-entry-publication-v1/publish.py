"""One-shot local source-bound AddStatic publication; coordinator acceptance remains separate."""
from pathlib import Path
import argparse,hashlib,json,os

def h(p):
 d=hashlib.sha256()
 with Path(p).open('rb')as f:
  for b in iter(lambda:f.read(1024*1024),b''):d.update(b)
 return d.hexdigest()
def load(p):return json.loads(Path(p).read_text())
def save(p,x):
 with p.open('x')as f:json.dump(x,f,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
def main():
 p=argparse.ArgumentParser();p.add_argument('--evidence',type=Path,required=True);p.add_argument('--out',type=Path,required=True);p.add_argument('--delivery',type=Path,required=True);p.add_argument('--assets',type=Path,action='append',required=True);a=p.parse_args();e=a.evidence.resolve();out=a.out.resolve();assert not out.exists()and'specs'not in out.parts
 report=load(e/'final-report01/result.json');v=load(e/'validation01/result.json');n=load(e/'native-audit03/result.json');tests=load(e/'tests01/result.json');reader=load(e/'reader-controls01/result.json');assert len(v['stages'])==76 and n['commands']==222 and len(n['controls'])==26 and report['native_attribution_verified']==26
 assert [x['count']for x in tests['tests']]==[31,15] and reader['controls'] and all(x['actual']==x['expected']for x in reader['controls'])
 anchors=load(e/'PREDECESSOR_ANCHORS.json')['files'];assert all(h(f)==d for f,d in anchors.items())
 captures=[]
 for directory in sorted(e.iterdir()):
  if not directory.is_dir()or directory.name=='snapshot01'or not(directory/'inputs-before.json').exists():continue
  before=directory/'inputs-before.json';after=directory/'inputs-after.json';freeze=directory/'freeze.json';status=directory/'status.json';assert after.is_file()and freeze.is_file()and status.is_file(),('Unclosed capture',directory)
  b=load(before);f=load(freeze);assert b==load(after)and f.get('stable',f.get('unchanged'))is True
  captures.append({'path':str(directory),'count':len(b),'before_sha256':h(before),'after_sha256':h(after),'freeze_sha256':h(freeze),'status':load(status),'scope':'Exact historical stable capture, including explicit failed preparation. No retrospective input-scope extension or current rehash of every historical runtime file.'})
 required=['baseline-full01','preparation-full01','consumption-full01','domain-pilot-full01','preparation-full02','consumption-full02','formal-readiness-full01','formal-full01','native-preparation-full02','native-preparation-full03','native-full03','validation-full01','native-audit-full03','reader-controls-full01','tests-full01','selection-audit-full01','anchors-full01','final-report-full01']
 for name in required:
  c=next(x for x in captures if x['path']==str(e/name));assert c['status'].get('exit',c['status'].get('returncode'))==0,name
 old=next(x for x in captures if x['path']==str(e/'native-preparation-full01'));assert old['status']['exit']==1
 ready=load(e/'snapshot01/READY.json');assert ready['stable']and load(e/'snapshot01/inputs-before.json')==load(e/'snapshot01/inputs-after.json')and h(e/'snapshot01/inputs-before.json')==ready['inputs_before_sha256']
 c=load(e/'consumption02/consumption.json');root=Path(c['root']);original=load(e/'prepared02/parsed-comparison.json')['source_inputs'];candidate=c['source_inputs']
 for name,digest in original.items():assert h(root.parent/name)==digest,name
 for name,digest in candidate.items():assert h(Path(c['view'])/'candidate'/name)==digest,name
 changed={name for name in original if original[name]!=candidate[name]};assert changed=={'CycloneTCP/ipv4/arp.c'}
 assert h(root/'ipv4/arp.c')==c['requirement_replacement']['source_sha256'];assert candidate['CycloneTCP/ipv4/arp.c']==c['requirement_replacement']['candidate_sha256']
 assets={str(f):h(f)for directory in a.assets for f in sorted(directory.rglob('*'))if f.is_file()};assert assets
 out.mkdir(parents=True)
 raw={str(f.relative_to(e)):h(f)for f in sorted(e.rglob('*'))if f.is_file()and not f.is_relative_to(out)}
 save(out/'assets-manifest.json',assets);save(out/'raw-manifest.json',raw)
 reports={str(f.relative_to(e)):h(f)for f in e.rglob('result.json')if f.is_file()and not f.is_relative_to(out)}
 result={'identities':['ipv4/arp.c:arpAddStaticEntry:1'],'reviewed':False,'accepted':False,'certified':False,'status':'Scoped invalid-argument refinement with general cache, alias, ownership and helper/model obligations retained. No general API certificate.','evidence':str(e),'source_packages':[str(x)for x in a.assets],'final_schedules':report['final_schedules'],'general_functions_proved_independent':[],'general_functions_proved_combined':[],'general_functions_proved_union':[],'general_functions_proved_intersection':[],'final_report':{'path':str(e/'final-report01/result.json'),'sha256':h(e/'final-report01/result.json')},'native':n,'tests':tests,'reader_controls':{'path':str(e/'reader-controls01/result.json'),'sha256':h(e/'reader-controls01/result.json'),'count':len(reader['controls'])},'original_source_inputs':original,'candidate_source_inputs':candidate,'source_inputs':original,'snapshot':{'ready':ready,'sha256':h(e/'snapshot01/READY.json')},'consumption':{'path':str(e/'consumption02/consumption.json'),'sha256':h(e/'consumption02/consumption.json'),'requirement_replacement':c['requirement_replacement'],'scope':'Original forest is byte-identical to snapshot; only three old C-only requires clauses are blanked in candidate C, then guarded replacements imported. All public H/helper/loop clauses and executable tokens unchanged. Reference/imported effective interfaces match exactly; source-bound printer brace differences retained. No copy of normalized C is analyzed.'},'canonical_binding':load(e/'formal-readiness01/canonical-audit.json'),'interface_revision':load(e/'formal-readiness01/interfaces.json'),'selection_omission_audit':{'path':str(e/'selection-audit01/result.json'),'sha256':h(e/'selection-audit01/result.json')},'history':{'initial_domain_pilot':{'path':str(e/'DOMAIN_OBSTRUCTION01.json'),'sha256':h(e/'DOMAIN_OBSTRUCTION01.json'),'scope':'Initial original-domain diagnostics separate from final guarded candidate.'},'strict_native_failure':{'path':str(e/'native-prepared01/codegen-original-plain-10.log'),'sha256':h(e/'native-prepared01/codegen-original-plain-10.log'),'runtime_cases':0},'unexecuted_native_map02':{'path':str(e/'NATIVE_MAP02.json'),'sha256':h(e/'NATIVE_MAP02.json'),'runtime_cases':0},'native_preparation03':{'path':str(e/'native-prepared03/result.json'),'sha256':h(e/'native-prepared03/result.json'),'fresh_commands':20,'exact_reused_source_commands':160,'scope':'Changed-fixture diagnostics only; exact old invocation paths/current hashes retained, no fresh-execution claim for reused checks.'},'refinements':1},'native_preprocessing':load(e/'native-prepared03/preprocessing.json'),'captures':captures,'capture_closures':captures,'reports':reports,'assets':len(assets),'raw_files':len(raw),'assets_manifest_sha256':h(out/'assets-manifest.json'),'raw_manifest_sha256':h(out/'raw-manifest.json'),'replay_portability':{'scope':'Source packages provide explicit fresh preparation/consumer/validator arguments and a fresh180-command native preparation map independent of historical failed preparation. Historical map/publication gates retain worker chronology; no relocated execution is claimed merely from plan generation.'}}
 save(out/'result.json',result)
 text=(e/'final-report01/SCOPE.md').read_text()+f"\n\nEvidence: {e}\nResult SHA256: {h(out/'result.json')}\nAssets: {len(assets)}; raw files: {len(raw)}; closed stable captures: {len(captures)}. First contemporaneously captured31policy+15feature tests passed. Worker self-review only; reviewed/accepted/certified=false.\n"
 (out/'HANDOFF.md').write_text(text)
 save(out/'SEAL.json',{'result_sha256':h(out/'result.json'),'handoff_sha256':h(out/'HANDOFF.md'),'assets_manifest_sha256':h(out/'assets-manifest.json'),'raw_manifest_sha256':h(out/'raw-manifest.json'),'reviewed':False,'accepted':False,'certified':False})
 for filename,dest in [('HANDOFF.md','HANDOFF_ARP_ADD_STATIC_ENTRY.md'),('result.json','result-arp-add-static-entry.json')]:
  p=a.delivery/dest;assert not p.exists();p.write_bytes((out/filename).read_bytes());assert h(p)==h(out/filename)
 assert all(h(p)==d for p,d in assets.items())and all(h(e/p)==d for p,d in raw.items())and all(h(p)==d for p,d in anchors.items())
 save(out/'POSTSEAL.json',{'assets_verified':len(assets),'raw_verified':len(raw),'capture_manifests_verified':len(captures),'prior_anchors_verified':len(anchors),'seal_sha256':h(out/'SEAL.json'),'scope':'Current task source/artifact rehash and exact historical stable captures. No retrospective model validity/coverage or acceptance claim.'})
 print(json.dumps({'result_sha256':h(out/'result.json'),'handoff_sha256':h(out/'HANDOFF.md'),'seal_sha256':h(out/'SEAL.json'),'assets':len(assets),'raw':len(raw),'captures':len(captures)}))
if __name__=='__main__':main()
