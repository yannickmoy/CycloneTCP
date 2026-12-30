"""One-shot local fix record, retaining exact inputs changed by other lanes after closure."""
from pathlib import Path
import hashlib,json,difflib,subprocess,shutil,os,datetime
D=Path(__file__).resolve().parent;R=D.parents[1];SNAP=Path.cwd();H=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest();assert not (D/'completed.json').exists();before=json.loads((D/'before.json').read_text());patch='';sources={}
for f,d in before.items():
 assert H(D/'before'/f)==d;patch+=''.join(difflib.unified_diff((D/'before'/f).read_text().splitlines(True),(R/f).read_text().splitlines(True),fromfile='a/'+f,tofile='b/'+f));sources[f]={'before_sha256':d,'after_sha256':H(R/f)}
assert (D/'changes.patch').read_text()==patch
archives={H(p):str(p) for p in (D/'historical-dependencies').rglob('*') if p.is_file()};captures={}
for name in ['run-1','trace-off-run','trace-off-run2','policy-tests']:
 b=json.loads((D/name/'inputs-before.json').read_text());a=json.loads((D/name/'inputs-after.json').read_text());assert a==b;historical={}
 for p,d in b.items():
  if H(p)!=d:
   if d not in archives:
    source=SNAP/Path(p).relative_to(R);assert source.is_file() and H(source)==d,(p,d);target=D/'historical-dependencies'/Path(p).relative_to(R);target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(source.read_bytes());archives[d]=str(target)
   historical[p]={'captured_sha256':d,'exact_archive':archives[d],'current_sha256':H(p)}
 captures[name]={'count':len(b),'unchanged':True,'manifest_sha256':H(D/name/'inputs-before.json'),'post_closure_changes':historical}
compiler=Path(shutil.which('gcc')).resolve();tools={'compiler_path':str(compiler),'compiler_sha256':H(compiler),'version':subprocess.check_output([str(compiler),'--version'],text=True),'recording_scope':'Post-run tool identity observation; not a retroactive tool/runtime freeze.'};(D/'tool-observation.json').write_text(json.dumps(tools,indent=2)+'\n')
record={'applied_ids':['MQTT-SN-PINGREQ-LOG-EXTENT','COAP-OBSERVER-TOKEN-EXTENT'],'status':'applied-with-actual-body-ASan-UBSan-regressions','reviewed':False,'accepted':False,'certified':False,'source_changes':sources,'patch_sha256':H(D/'changes.patch'),'native_result_sha256':H(D/'run-1/result.json'),'trace_off_result_sha256':H(D/'trace-off-run2/result.json'),'captures':captures,'policy_tests':31,'feature_tests':15,'normal_caller_boundary':'CoAP parser already bounds received tokens to8; oversized/nonzeroNULL tests are defensive direct-call cases. PINGREQ exact3 nonterminated bytes fit supplied payload length.','zero_and_unused_arguments':'No free observer preserves ignored token/resource/local-endpoint fields; zeroNULL token copy omitted; trace-off PINGREQ ignores pointer/length.','no_formal_proof_transfer':True,'timestamp_utc':datetime.datetime.now(datetime.timezone.utc).isoformat()};(D/'record.json').write_text(json.dumps(record,indent=2)+'\n')
manifest={'files':{str(p.relative_to(D)):H(p) for p in D.rglob('*') if p.is_file()},'production':{str(R/f):H(R/f) for f in before},'reviewed':False,'accepted':False,'certified':False};(D/'completed.json').write_text(json.dumps(manifest,indent=2)+'\n')
for p in D.rglob('*'):
 if p.is_file():
  with p.open('rb') as f:os.fsync(f.fileno())
W=SNAP.parent/'tmp/mld-create-group';pause={'status':'paused-at-coordinator-request-after-existing-primary-closure','primary_summary':json.loads((SNAP/'proof/frama-c/codebase/out-mld-create-group-primary1/summary.json').read_text()),'closure':json.loads((SNAP.parent/'tmp/mld-create-group-stage/primary1-closure.json').read_text()),'evidence_started':False,'native_started':False,'refinements':0,'reason':'User directed prioritized implementation repairs, then stop. No local Create proof certificate or final handoff claimed.'};(W/'paused.json').write_text(json.dumps(pause,indent=2)+'\n')
with (SNAP.parent/'AUTONOMOUS_PROGRESS.md').open('a') as f:
 f.write('\n## MQTT-SN / CoAP repairs complete; lane stopped\nDirect implementation repairs registered at '+str(D)+'. Actual before/fixed ASan+UBSan tests, no-slot/zeroNULL/normal-token and trace-off cases pass after repair;31+15tests pass. MLD Create initial primary capture closed unchanged with34,314inputs: Stop4/4, Create185-announced timeout/noJSON, original Find18/29, StateChange timeout/noJSON. No MLD evidence/native phase or later target started. Lane stopped as requested.\n');f.flush();os.fsync(f.fileno())
os.sync();print('patch',H(D/'changes.patch'));print('record',H(D/'record.json'));print('completed',len(manifest['files']),H(D/'completed.json'));print('captures',[(k,v['count']) for k,v in captures.items()])
