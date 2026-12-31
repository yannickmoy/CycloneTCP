"""One-shot local source-bound RemoveStatic publication; coordinator acceptance remains separate."""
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
 report=load(e/'final-report01/result.json');v=load(e/'validation01/result.json');n=load(e/'native-audit02/result.json');tests=load(e/'tests01/result.json');reader=load(e/'reader-controls01/result.json');assert len(v['stages'])==48 and n['commands']==120 and len(n['controls'])==20 and report['native_attribution_verified']==20
 assert [x['count']for x in tests['tests']]==[31,15] and reader['controls'] and all(x['actual']==x['expected']for x in reader['controls'])
 anchors=load(e/'PREDECESSOR_ANCHORS.json')['files'];assert all(h(f)==d for f,d in anchors.items())
 captures=[]
 for directory in sorted(e.iterdir()):
  if not directory.is_dir()or directory.name=='snapshot01'or not(directory/'inputs-before.json').exists():continue
  before=directory/'inputs-before.json';after=directory/'inputs-after.json';freeze=directory/'freeze.json';status=directory/'status.json';assert after.is_file()and freeze.is_file()and status.is_file(),('Unclosed capture',directory)
  b=load(before);f=load(freeze);assert b==load(after)and f.get('stable',f.get('unchanged'))is True
  captures.append({'path':str(directory),'count':len(b),'before_sha256':h(before),'after_sha256':h(after),'freeze_sha256':h(freeze),'status':load(status),'scope':'Exact historical stable capture, including explicit failed preparation. No retrospective input-scope extension or current rehash of every historical runtime file.'})
 required=['baseline-full01','preparation-full01','consumption-full01','assess-readiness-full01','assess-full01','preparation-full02','consumption-full02','final-readiness-full01','final-full01','native-preparation-full02','native-full02','validation-initial-full01','validation-full01','native-audit-full02','reader-controls-full01','tests-full01','selection-audit-full01','anchors-full01','final-report-full01']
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
 result={'identities':['ipv4/arp.c:arpRemoveStaticEntry:1'],'reviewed':False,'accepted':False,'certified':False,'status':'Guarded prefix-initialization/readonly nondeletion and conditional deletion-field refinement; full source-bound outcomes and model/helper/caller qualifications retained. No acceptance or general API certificate.','evidence':str(e),'source_packages':[str(x)for x in a.assets],'final_schedules':report['final_schedules'],'general_functions_proved_independent':[],'general_functions_proved_combined':[],'general_functions_proved_union':[],'general_functions_proved_intersection':[],'final_report':{'path':str(e/'final-report01/result.json'),'sha256':h(e/'final-report01/result.json')},'native':n,'tests':tests,'reader_controls':{'path':str(e/'reader-controls01/result.json'),'sha256':h(e/'reader-controls01/result.json'),'count':len(reader['controls'])},'original_source_inputs':original,'candidate_source_inputs':candidate,'source_inputs':original,'snapshot':{'ready':ready,'sha256':h(e/'snapshot01/READY.json')},'consumption':{'path':str(e/'consumption02/consumption.json'),'sha256':h(e/'consumption02/consumption.json'),'requirement_replacement':c['requirement_replacement'],'scope':'Original forest is byte-identical to snapshot; only three old C-only requires clauses are blanked in candidate C, then guarded replacements imported. All public H/helper/loop clauses and executable tokens unchanged. Reference/imported effective interfaces match exactly; source-bound printer brace differences retained. No copy of normalized C is analyzed.'},'canonical_binding':load(e/'final-readiness01/canonical-audit.json'),'interface_revision':load(e/'final-readiness01/interfaces.json'),'selection_omission_audit':{'path':str(e/'selection-audit01/result.json'),'sha256':h(e/'selection-audit01/result.json')},'history':{'initial_assessment':{'path':str(e/'validation-initial01/result.json'),'sha256':h(e/'validation-initial01/result.json'),'scope':'Initial30-stage result set, independent34/37, distinct from refined final source.'},'strict_native_failure':{'path':str(e/'native-prepared01/strict-original-plain-4.log'),'sha256':h(e/'native-prepared01/strict-original-plain-4.log'),'runtime_cases':0,'scope':'unistd declarations collided with actual noRTOS sleep/usleep macros before any native program ran.'},'native_preparation02':{'path':str(e/'native-prepared02/result.json'),'sha256':h(e/'native-prepared02/result.json'),'fresh_commands':72,'exact_reused_source_commands':12,'scope':'Fixture include-order-only correction; all fixture declarations/bodies/oracles unchanged. Historical12 successful source-only invocation paths/current hashes retained, not counted as fresh execution.'},'refinements':1},'native_preprocessing':load(e/'native-prepared02/preprocessing.json'),'captures':captures,'capture_closures':captures,'reports':reports,'assets':len(assets),'raw_files':len(raw),'assets_manifest_sha256':h(out/'assets-manifest.json'),'raw_manifest_sha256':h(out/'raw-manifest.json'),'replay_portability':{'scope':'Source packages provide explicit fresh preparation/consumer/validator arguments and a fresh84-command native preparation without --reuse-prefix; historical72-command continuation explicitly binds12 reused source checks. Historical map/publication gates retain worker chronology; no relocated execution is claimed merely from plan generation.'}}
 replacement=load(e/'prepared02/reference-addition.json')['primary_exact_diff'];parts=replacement.splitlines(True);assert parts[0].startswith('---') and parts[1].startswith('+++');patch='--- a/ipv4/arp.c\n+++ b/ipv4/arp.c\n'+''.join(parts[2:]);(out/'candidate.patch').write_text(patch);result['annotation_patch']={'path':str(out/'candidate.patch'),'sha256':h(out/'candidate.patch'),'scope':'Review-only annotated reference patch against captured source. Actual analysis consumes original bodies with exact old requires blanked plus external importer sidecar; no executable production change.'}
 result['concurrent_migration_qualification']='This frozen private snapshot predates the coordinator removal of embedded production function contracts. Runners intentionally bind the captured source/catalog and checked original clauses. A fresh replay against migrated main requires canonical sidecar/source rebinding; lexical body identity alone does not establish consumed-contract equivalence. No live main production/catalog input was used by these captures.'
 save(out/'result.json',result)
 text=(e/'final-report01/SCOPE.md').read_text()+f"\n\nEvidence: {e}\nResult SHA256: {h(out/'result.json')}\nAssets: {len(assets)}; raw files: {len(raw)}; closed stable captures: {len(captures)}. First contemporaneously captured31policy+15feature tests passed. Worker self-review only; reviewed/accepted/certified=false.\n"
 text+='\n\nMigration applicability: '+result['concurrent_migration_qualification']+'\n'
 (out/'HANDOFF.md').write_text(text)
 save(out/'SEAL.json',{'result_sha256':h(out/'result.json'),'handoff_sha256':h(out/'HANDOFF.md'),'assets_manifest_sha256':h(out/'assets-manifest.json'),'raw_manifest_sha256':h(out/'raw-manifest.json'),'candidate_patch_sha256':h(out/'candidate.patch'),'reviewed':False,'accepted':False,'certified':False})
 for filename,dest in [('HANDOFF.md','HANDOFF_ARP_REMOVE_STATIC_ENTRY.md'),('result.json','result-arp-remove-static-entry.json')]:
  p=a.delivery/dest;assert not p.exists();p.write_bytes((out/filename).read_bytes());assert h(p)==h(out/filename)
 assert all(h(p)==d for p,d in assets.items())and all(h(e/p)==d for p,d in raw.items())and all(h(p)==d for p,d in anchors.items())
 save(out/'POSTSEAL.json',{'assets_verified':len(assets),'raw_verified':len(raw),'capture_manifests_verified':len(captures),'prior_anchors_verified':len(anchors),'seal_sha256':h(out/'SEAL.json'),'scope':'Current task source/artifact rehash and exact historical stable captures. No retrospective model validity/coverage or acceptance claim.'})
 print(json.dumps({'result_sha256':h(out/'result.json'),'handoff_sha256':h(out/'HANDOFF.md'),'seal_sha256':h(out/'SEAL.json'),'assets':len(assets),'raw':len(raw),'captures':len(captures)}))
if __name__=='__main__':main()
