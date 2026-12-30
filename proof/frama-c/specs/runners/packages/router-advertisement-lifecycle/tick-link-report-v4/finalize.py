"""One-shot local unreviewed delivery. No queue/catalog/integration updates."""
import argparse,pathlib,json,hashlib,os
p=argparse.ArgumentParser();p.add_argument('--evidence',type=pathlib.Path,required=True);p.add_argument('--reader',type=pathlib.Path,required=True);p.add_argument('--audit',type=pathlib.Path,required=True);a=p.parse_args();e=a.evidence.resolve();rp=pathlib.Path(__file__).resolve().parent.parent;cp=rp.parents[2]/'contracts/packages/router-advertisement-lifecycle';sha=lambda p:hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()
assert not (e/'completion-manifest.json').exists()
for name in ['tests1','reader1','audit1']:
 d=e/(name+'-full');assert json.loads((d/'freeze.json').read_text())['unchanged'];assert json.loads((d/'status.json').read_text())['exit']==0
for name in ['reader1-raw','audit1-raw']:
 d=e/name;assert json.loads((d/'freeze.json').read_text())['unchanged'];assert json.loads((d/'status.json').read_text())['exit']==0
read=json.loads(a.reader.read_text());audit=json.loads(a.audit.read_text());tests=json.loads((e/'tests1/tests-status.json').read_text());assert len(tests)==3 and all(x['exit']==0 for x in tests)
results=[]
for phase in ['assess1','final1','final2','final3','callers1']:
 for row in read['phases'][phase]:results.append({'phase':phase,'function_or_context':row['name'],'classification':row['wp']['classification'],'valid':row['wp']['passed'],'total':row['wp']['total'],'open':row['wp']['open'],'selected_properties':{k:v['selected_statuses'] for k,v in row['reports'].items()},'selected_From':{k:v['selected_from'] for k,v in row['reports'].items()}})
limitations=[
 'Tick theorem is NULL or link down or not running or non-preferred link-local state only. It excludes legitimate preferred, not-expired inputs as well as sends. No general Tick/API closure.',
 'Link admits partial fields and conditional separation; it retains eight output-initialization and one cached-interface pointer-value obligation in the original/final schedules when present. Exact raw final schedule determines the count.',
 'Clock uses real volatile systemTicks and actual no-RTOS body. Its interface has only return dependencies; no initialized-result bridge or prestate clock-value guarantee. Getter helper is independently scheduled.',
 'Eva and Eva-to-WP are finite fixture contexts. Independent modular WP and actual ordinary caller schedules are separate. No sum of goals across modes is an API certificate; empty clock JSON is not a certificate.',
 'Modular proofLink uses the candidate Link interface despite the primary open obligations. Its successful caller schedule is conditional, not independent closure of Link.',
 'Actual preferred expiry/send, callbacks, network effects and random-delay paths remain outside Tick candidate. Native reaches an abort-only send boundary, never a successful substitute.',
 'Typed union/Hoare/pointer/initialization and unsupported checks remain in logs and seven-field properties. From statuses are retained individually, not inferred from other successful goals.',
 'Initial/final1/control/caller captures omitted actual WP/Eva/From dynamic binaries because advertised Frama-C lib path is nonexistent. Outer pinned importer and all shares/source/SDK/tool executables. final2 captures real Frama-C plugin roots but omits separate Why3/Qed libraries. final3 captures the complete installation, Opam libraries and resolved ELF dependencies; older capture coverage is not repaired retroactively.',
 'No-variadic-translation is explicit in every candidate analysis; chosen actual call chain has no variadic call. Unrelated whole-TU variadic code is retained. Optional SOCKET_DEFAULT_MSG binding attempt rejected strict anonymous-member projection and is unused.',
 'Native original/candidate extracted definitions retain full original prefixes once per translation unit, with exact full preprocessing tokens and body hashes; finite UBSan/GCC observations are not arbitrary pointer/provenance, asynchronous-clock or universal execution proofs.',
 'Lane-private catalog includes explicit historical private-baseline differences from canonical main plus candidate overrides; it is not shared canonical reuse. Templates are pending root integration and consumer invalidation; all review/acceptance/certification flags remain false.'
]
result={'schema_version':1,'reviewed':False,'accepted':False,'certified':False,'targets':['ipv6/ndp_router_adv_misc.c:ndpRouterAdvTick:1','ipv6/ndp_router_adv_misc.c:ndpRouterAdvLinkChangeEvent:1'],'source_mode':'Original profile-resolved C with ACSL Importer, not --generated','source_audit':str(a.audit),'source_audit_sha256':sha(a.audit),'raw_reader':str(a.reader),'raw_reader_sha256':sha(a.reader),'results':results,'controls':read['controls'],'native':{'restricted_primary_calls_per_view':47,'outside_candidate_not_expired_calls_per_view':1,'helpers_per_view':9,'abort_controls_per_view':7,'actual_selected_definitions':4,'raw':str(e/'native1')},'limitations':limitations,'tests':tests,'implementation_fixes':[],'successors':['slaacStart','slaacDeinit'],'publication_manifest':str(cp/'publications/tick-link-20261230.json'),'final_provenance_capture':str(e/'final3-full'),'earlier_provenance_qualified':True,'refinements':'No primary-domain refinement; setup syntax/importer corrections and final explicit-plugin capture replay retained separately.'}
(e/'result-repaired-router-adv-tick-link.json').write_text(json.dumps(result,indent=2)+'\n')
lines=['# Router Advertisement Tick / LinkChangeEvent — local unreviewed handoff','', 'Original-body ACSL Importer investigation on frozen private sources. reviewed=false, accepted=false, certified=false.','', '| Phase | Selection | Valid / scheduled | Classification |','|---|---|---:|---|']
for x in results:lines.append('| '+x['phase']+' | '+x['function_or_context']+' | '+str(x['valid'])+' / '+str(x['total'])+' | '+x['classification']+' |')
lines+=['','## Scope and limitations','']+['- '+x for x in limitations]
lines+=['','## Replays and provenance','', 'Raw commands, actual statuses, full property rows and exact goal keys remain in the external phase directories. Baseline is diagnostic only. The reader validates successful nonempty schedules and named false goals; missing/empty reports and ineffective controls remain explicit.', '', 'Native observations: 47 restricted primary calls, one broader preferred-not-expired call, nine helper calls, and seven abort controls per original/candidate view. Four selected definitions is a selection/linkage count, not universal execution coverage.', '', 'Tests: policy 31, features 15, and seven adapter boundary tests; contemporaneous full source/share/header/plugin capture. See tests1 logs for actual counts.', '', 'Source candidates and runners: '+str(cp)+' and '+str(rp)+'. Candidate publication/consumer mapping is pending root integration; no central registry or production source changed.', '', 'Final tools: tick-link-report-v4; corrected capture: tick-link-provenance-v2. Exact final replay: run_final_capture.py --evidence <task> after historical fixed phases; controls/callers/native run through tick-link-final-plan-v2/run_final.py. Both enforce fresh output paths. For a new task, prepare a source-bound catalog from the chosen canonical revision before replay.', '', 'No confirmed new implementation repair. Next reserved targets: slaacStart and slaacDeinit.']
(e/'HANDOFF_REPAIRED_ROUTER_ADV_TICK_LINK.md').write_text('\n'.join(lines)+'\n');os.sync()
# Immutable data are external; source files are separately linked into the seal.
paths=set()
for f in e.rglob('*'):
 if f.is_file() and '__pycache__' not in f.parts and f.name not in {'completion-manifest.json','seal-wrapper.log','seal-wrapper-status.json','seal-verification.json'}:paths.add(f)
for parent in [rp,cp]:
 for directory in parent.iterdir():
  if directory.is_dir() and (directory.name.startswith('tick-link-') or directory.name.startswith('original-body-adapter-')):
   paths.update(f for f in directory.rglob('*') if f.is_file() and '__pycache__' not in f.parts)
paths.add(cp/'publications/tick-link-20261230.json')
manifest={str(f):sha(f) for f in sorted(paths)};(e/'completion-manifest.json').write_text(json.dumps({'reviewed':False,'accepted':False,'certified':False,'files':manifest,'count':len(manifest),'external_evidence':True,'closing_stdout_excluded':True},indent=2)+'\n');os.sync()
for f,h in manifest.items():assert sha(f)==h,f
print(json.dumps({'sealed_files':len(manifest),'manifest_sha256':sha(e/'completion-manifest.json'),'handoff_sha256':sha(e/'HANDOFF_REPAIRED_ROUTER_ADV_TICK_LINK.md'),'result_sha256':sha(e/'result-repaired-router-adv-tick-link.json')},indent=2))
