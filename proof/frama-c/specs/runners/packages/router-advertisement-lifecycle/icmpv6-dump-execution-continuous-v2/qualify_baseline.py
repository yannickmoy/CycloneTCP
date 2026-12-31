"""Read-only diagnostic baseline audit; only private Git index refreshes qualified."""
from pathlib import Path
import argparse,json,hashlib,os
p=argparse.ArgumentParser();p.add_argument('--root',type=Path,required=True);p.add_argument('--evidence',type=Path,required=True);a=p.parse_args();r=a.root.resolve();e=a.evidence.resolve();h=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
b=json.loads((e/'baseline1-full/inputs-before.json').read_text());z=json.loads((e/'baseline1-full/inputs-after.json').read_text());assert set(b)==set(z)
delta={p:{'before':b[p],'after':z[p]} for p in b if b[p]!=z[p]};allowed={str(r/'.git/index'),str(r.parent/'Common/.git/index')};assert set(delta)<=allowed,delta
snapshot=json.loads((r.parent/'SOURCE_SNAPSHOT.json').read_text())
for p,row in snapshot['files'].items():assert h(r.parent/p)==row['sha256'],p
baseline=e/'baseline1/run';files=[baseline/'why3.conf']+list((baseline/'ipv6__icmpv6.c').rglob('command.txt'))+list((baseline/'ipv6__icmpv6.c').glob('native-command.txt'))+list((baseline/'ipv6__icmpv6.c').glob('profile.json'))+list((baseline/'ipv6__icmpv6.c/config').glob('*.h'));assert len(files)>5
x={'raw_freeze_unchanged':not delta,'changed_inputs':delta,'all_other_outer_inputs_equal':True,'all_source_snapshot_files_currently_equal':True,'source_count':len(snapshot['files']),'profile_pins':{str(p):h(p) for p in files},'before_manifest_sha256':h(e/'baseline1-full/inputs-before.json'),'after_manifest_sha256':h(e/'baseline1-full/inputs-after.json'),'qualification':'Diagnostic baseline only. Any exact private Git index refresh is preserved; no proof certificate or fully unchanged raw freeze claim.','reviewed':False,'accepted':False,'certified':False}
with (e/'baseline1-profile-qualification.json').open('x') as f:json.dump(x,f,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
print('Diagnostic source/profile audit',len(delta),'qualified Git index changes')
