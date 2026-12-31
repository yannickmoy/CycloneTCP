"""One-shot local unreviewed submission; no proof acceptance or source promotion."""
from pathlib import Path
import argparse,json,os,datetime
from raw_reader import sha
p=argparse.ArgumentParser();p.add_argument('--evidence',type=Path,required=True);a=p.parse_args();e=a.evidence.resolve();root=Path.cwd();rp=Path(__file__).resolve().parent.parent;cp=rp.parents[2]/'contracts/packages/router-advertisement-lifecycle';candidate=cp/'icmpv6-generic-error-continuous-v1'
for name in ['tests1','reader1','nativecheck1','audit1']:
 assert json.loads((e/(name+'-full/freeze.json')).read_text())['unchanged'];assert json.loads((e/(name+'-wrapper-status.json')).read_text())=={'exit':0}
 if name!='tests1':assert json.loads((e/(name+'-raw/freeze.json')).read_text())['unchanged']
assert not(e/'completion-manifest.json').exists()
reports=json.loads((e/'reader1/reports.json').read_text());audit=json.loads((e/'audit1/audit.json').read_text());native=json.loads((e/'nativecheck1/native.json').read_text());identity='ipv6/icmpv6.c:icmpv6DumpErrorMessage:1'
def ref(path):return {'path':str(path),'sha256':sha(path)}
scope=[
'Actual IPv6 enabled DEBUG trace5 body. Only reached type/code/checksum/parameter fields require readable initialized storage. Flexible-array payload and padding remain unused; readonly inputs admitted. No blanket object initialization, writability or separation.',
'Candidate attempts termination/no-exit and retains unbounded logger effects. No output-format or input-preservation postcondition. Actual noRTOS suspend/resume and endian16/32 bodies are independently selected and their obligations remain separate.',
'Actual-body Eva/From and modular WP consume captured models. Neither code nor specification for fprintf is available: generated default assigns and fixed-argument-only variadic From remain explicit assumptions/limitations.',
'Native real stdio/noRTOS/endian: nine positive primary calls and one reached false-post abort per view, asymmetric fields, readonly object and real /dev/full error observation. Finite captured GCC/Linux/UBSan observations only.',
'Actual icmpv6SendErrorMessage is separately scheduled: logical length-minus-offset precedes the 40-byte check and actual At; extension-header parser failure does not itself return. Address/anycast checks precede allocation; header writes precede actual concat, source rereads, source selection, checksum, logging, send and free. No replacement successful provider.'
]
limitations=[
'Contextual completion remains conditional on unresolved generated stdio/model assumptions. No physical I/O termination, arbitrary-alias logger preservation or whole output dependency theorem. Supporting helpers do not increase selected-primary count.',
'Full seven-column CSV/From rows and warnings are retained. Variadic From models only fixed arguments. WP unsupported alignment and invalid function-pointer guards, packed/union and initialized-memory limitations remain explicit; no initialization bridge or changed installed model.',
'Public target header is unchanged/unannotated; effective imported C-definition contract is checked. Original noRTOS header is unannotated while private C-definition candidates are independently checked. Disabled trace profiles permit unused-input cases outside this DEBUG domain.',
'Ordinary SendError caller outcomes and exact model diagnostics are recorded separately in CALLER_MODEL_QUALIFICATION.json; no allocation, lifetime, concat, callback, source-selection, checksum or network-send closure is inferred.',
'Baseline outer capture changed only two private Git indexes; exact source/profile qualification and current source hashes are retained. Baseline wall timeout/partial diagnostic results are not certificates.',
'An initial ad-hoc read-only source audit decoded unchanged legacy non-UTF8 comments and failed before writing its map. Its diagnostic was visible in tool history but not contemporaneously saved as a raw file; initial-review1-failure.json records that provenance limitation. The corrected durable reader checks unchanged bytes directly and changed text strictly.',
'Native source extraction and strict builds establish selected-body/source/CPP identity, not universal execution coverage, portable effective-type/alias behavior or ordinary network reachability. No ordinary SendError caller was executed natively.',
'Empty/missing schedules, earlier-alarm or Unknown controls never count as completed proof/control evidence. Finite reached false controls do not establish consistency for every allowed input.',
'No Bytes acceptance, production repair or canonical promotion. Future consumers must match source/profile/contracts and retain all open logger/helper/model cuts.'
]
caller_data=json.loads((e/'CALLER_MODEL_QUALIFICATION.json').read_text())
limitations.append('Actual ordinary caller outcome: status='+json.dumps(caller_data['analysis_status'])+', WP='+json.dumps(caller_data['wp_summary'])+'. Why3 unbound-variable diagnostic lines='+str(caller_data['diagnostic_line_counts'].get('unbound variable in of_term',0))+'. Translation failures, missing exports and solver timeouts are distinct, with exact raw hashes retained.')
result={'schema':'continuous-functional-investigation-v1','reviewed':False,'accepted':False,'certified':False,'worker_self_reviewed':True,'primary_identities':[identity],'selected_primary_count':1,'fully_closed_primary_count':0,'unresolved_primary_identities':[identity],'source_root':str(root),'source_snapshot':ref(root.parent/'SOURCE_SNAPSHOT.json'),'final_interfaces':ref(candidate/'interfaces.json'),'reports':ref(e/'reader1/reports.json'),'source_audit':ref(e/'audit1/audit.json'),'native':native,'caller_model_qualification':{'reference':ref(e/'CALLER_MODEL_QUALIFICATION.json'),'data':json.loads((e/'CALLER_MODEL_QUALIFICATION.json').read_text())},'summary':reports['summary'],'controls':reports['control_summary'],'final_primary_modes':reports['final_primary_modes'],'refinements_used':0,'source_versions_vs_main':audit['current_main_source_differences'],'confirmed_implementation_fixes':[],'scope':scope,'limitations':limitations,'replay':{'formal':str(rp/'icmpv6-generic-error-execution-continuous-v1/execute.py'),'native':str(rp/'icmpv6-generic-error-native-execution-continuous-v1/execute.py'),'read_only':str(Path(__file__).parent/'execute_post.py')},'raw_stage_identity_policy':'Exact argv/cwd, nonempty successful schedule, unique(goal,behavior) and full4field identity, passed iff Valid, raw7column CSV and continuations/duplicates; solver variance is not acceptance.'}
(e/'result.json').write_text(json.dumps(result,indent=2)+'\n')
lines=['# ICMPv6 generic Error dump investigation','','Local self-reviewed investigation; **reviewed=false, accepted=false, certified=false**. One selected primary, zero fully closed general APIs. Supporting helpers are separate.','','| Primary | Mode | Valid/total | Classification |','|---|---|---|---|']
for fn,modes in reports['final_primary_modes'].items():
 for mode,row in modes.items():lines.append(f"| {fn} | {mode} | {row['passed']}/{row['total']} | {row['classification']} |")
lines+=['','## Scope','']+['- '+v for v in scope]+['','## Qualifications','']+['- '+v for v in limitations]+['',f"Controls: {reports['control_summary']['effective']} effective, {reports['control_summary']['ineffective']} ineffective; exact first alarm and own target-exit evidence retained.",'','Captured policy31, feature15 and reader tests passed. No implementation repair proposed.','','Prepared successors: IPv6 address formatter/header dump, then Hop-by-Hop/Fragment formatting.']
(e/'HANDOFF.md').write_text('\n'.join(lines)+'\n')
pub={'reviewed':False,'accepted':False,'certified':False,'interfaces':ref(candidate/'interfaces.json'),'contracts':{x.stem:sha(x) for x in candidate.glob('*.acsl.in')},'effective_binding':ref(e/'preflight1/result.json'),'canonical_action':'Pending coordinator review; lane candidate is not integrated canonical reuse.','consumers':['icmpv6DumpErrorMessage','constructed helper/field/readonly/control fixtures'],'affected_ordinary_consumers':['icmpv6SendErrorMessage'],'ordinary_consumers_revalidated':False};(e/'publication-consumption.json').write_text(json.dumps(pub,indent=2)+'\n')
paths=set();links={}
roots=[e]+list(rp.glob('icmpv6-generic-error-*'))+[candidate,rp/'icmpv6-dump-error-tail-preparation-continuous-v3',rp/'original-body-adapter-continuous-v3',rp/'original-body-reuse-continuous-v6',rp/'continuous-runtime-v3',rp/'continuous-source-v4']
for directory in roots:
 for f in directory.rglob('*'):
  if f.is_symlink():links[str(f)]=os.readlink(f)
  if f.is_file() and '__pycache__' not in f.parts:paths.add(f)
paths.add(root.parent/'SOURCE_SNAPSHOT.json');files={str(f):sha(f) for f in sorted(paths)}
manifest={'schema':'immutable-local-submission-v1','reviewed':False,'accepted':False,'certified':False,'created_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'files':files,'symlinks':links,'result_sha256':sha(e/'result.json'),'handoff_sha256':sha(e/'HANDOFF.md'),'qualifications':'Source/model/runtime hashes are captured; installed runtime bytes are not claimed archived copies. Source snapshots and raw evidence retained externally.'}
(e/'completion-manifest.json').write_text(json.dumps(manifest,indent=2)+'\n');os.sync()
for path,digest in files.items():assert sha(path)==digest,path
for path,target in links.items():assert os.readlink(path)==target,path
receipt={'files':len(files),'symlinks':len(links),'manifest_sha256':sha(e/'completion-manifest.json'),'handoff_sha256':sha(e/'HANDOFF.md'),'result_sha256':sha(e/'result.json'),'all_entries_rehashed':True};(e/'seal-verification.json').write_text(json.dumps(receipt,indent=2)+'\n');os.sync();print(json.dumps(receipt,indent=2))
