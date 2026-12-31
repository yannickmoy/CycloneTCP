"""One read-only superseding seal after a finalizer stdout-log self-capture error."""
from pathlib import Path
import argparse,json,hashlib,os,datetime
p=argparse.ArgumentParser();p.add_argument('--evidence',type=Path,required=True);a=p.parse_args();e=a.evidence.resolve();sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
old=e/'completion-manifest.json';d=json.loads(old.read_text());mismatch=[{'path':p,'expected':h,'actual':sha(p)} for p,h in d['files'].items() if sha(p)!=h]
assert mismatch==[{'path':str(e/'finalization.log'),'expected':hashlib.sha256(b'').hexdigest(),'actual':sha(e/'finalization.log')}],mismatch
assert json.loads((e/'finalization-status.json').read_text())=={'exit':0};receipt=json.loads((e/'seal-verification.json').read_text());assert json.loads((e/'finalization.log').read_text())==receipt
for p,t in d['symlinks'].items():assert os.readlink(p)==t,p
assert not(e/'completion-manifest-2.json').exists()
record={'reviewed':False,'accepted':False,'certified':False,'previous_manifest_sha256':sha(old),'previous_receipt_sha256':sha(e/'seal-verification.json'),'exact_mismatch':mismatch,'cause':'Finalization stdout was redirected inside the evidence directory. The old manifest hashed that log while empty; its final receipt was printed only after the old self-rehash. The closed stdout bytes are the prior receipt, exactly.','scope':'All other13455 original file entries and4794 symlinks verified unchanged. Original result/handoff, semantic inputs and all proof/native/test/reader/audit outputs unchanged. No analysis or finalizer retry; original manifest/receipt/log retained.','remedy':'New explicit superseding manifest binds closed log and old receipt/manifest/status plus this qualification. This resealer stdout is outside the evidence directory.'}
(e/'SEAL_SUPPLEMENT.json').write_text(json.dumps(record,indent=2)+'\n');(e/'SEAL_SUPPLEMENT.md').write_text('# Seal qualification\n\nThe first manifest captured `finalization.log` while empty; the finalizer printed its receipt to that log after its own rehash. Only that output file differs. All other original entries and links are unchanged.\n\nUse `completion-manifest-2.json` and `seal-verification-2.json`. The original manifest, receipt and log remain intact. No proof, native, test or finalizer rerun occurred; result and handoff bytes remain unchanged.\n')
files={p:sha(p) for p in d['files']};extras=[old,e/'seal-verification.json',e/'finalization-status.json',e/'SEAL_SUPPLEMENT.json',e/'SEAL_SUPPLEMENT.md',e/'reseal-plan.json',Path(__file__).resolve()]
for p in extras:files[str(p)]=sha(p)
n=d|{'schema':'superseding-immutable-local-submission-v1','created_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'files':dict(sorted(files.items())),'supersedes':str(old),'supersedes_sha256':sha(old),'superseding_qualification':record}
out=e/'completion-manifest-2.json';out.write_text(json.dumps(n,indent=2)+'\n');os.sync()
for p,h in files.items():assert sha(p)==h,p
for p,t in n['symlinks'].items():assert os.readlink(p)==t,p
r={'files':len(files),'symlinks':len(n['symlinks']),'manifest_sha256':sha(out),'handoff_sha256':sha(e/'HANDOFF.md'),'result_sha256':sha(e/'result.json'),'all_entries_rehashed':True,'previous_manifest_preserved':True,'superseding_qualification_sha256':sha(e/'SEAL_SUPPLEMENT.json')};(e/'seal-verification-2.json').write_text(json.dumps(r,indent=2)+'\n');os.sync();print(json.dumps(r,indent=2))
