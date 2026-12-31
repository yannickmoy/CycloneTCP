"""Preserve one installed SQLite transition; derive only unstarted controls."""
from pathlib import Path
import json,hashlib,argparse,os,datetime
p=argparse.ArgumentParser();p.add_argument('--evidence',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();e=a.evidence.resolve();a.out.mkdir();h=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
review=json.loads((e/'initial-review-map.json').read_text())
for path,digest in review['pins'].items():assert h(path)==digest,path
library='/usr/lib/x86_64-linux-gnu/libsqlite3.so.0.8.6';old='80f2dcdb46bca270633ca0438ba5d6a18fea3baa67246c3d7a1cedafd95f6d96';new='1ceb943b6f9845f7709a1dd84140cee822a2f4ca019ad3cd8a9c98b73aefc12d'
b=json.loads((e/'controls1-full/inputs-before.json').read_text());f=json.loads((e/'controls1-full/inputs-after.json').read_text());assert set(b)==set(f);assert {k for k in b if b[k]!=f[k]}=={library};assert b[library]==old and f[library]==new==h(library)
assert json.loads((e/'controls1-full/status.json').read_text())['exit']==1
assert json.loads((e/'controls1-supervisor/status.json').read_text())['exit']==1
stages=json.loads((e/'controls1/stages.json').read_text());assert len(stages)==7
for row in stages[:6]:
 assert row['wrapper_exit']==0
 d=e/'controls1'/row['name'];assert json.loads((d/'reuse-inputs-before.json').read_text())==json.loads((d/'reuse-inputs-after.json').read_text());assert (d/'reuse-run.json').is_file()
row=stages[6];assert row['name']=='negativeOutputSeparation' and row['wrapper_exit']==1
d=e/'controls1'/row['name'];a1=json.loads((d/'reuse-inputs-before.json').read_text());a2=json.loads((d/'reuse-inputs-after.json').read_text());assert {k for k in a1 if a1[k]!=a2.get(k)}=={library};assert a1[library]==old and a2[library]==new
assert not (d/'reuse-run.json').exists();assert json.loads((d/'analysis.status.json').read_text())=={'returncode':0}
for name in ['native1','final1']:
 assert json.loads((e/(name+'-full/freeze.json')).read_text())['unchanged']
 assert json.loads((e/(name+'-full/status.json')).read_text())['exit']==0
 assert json.loads((e/(name+'-full/inputs-before.json')).read_text())[library]==old
plans=json.loads((e/'plans2/schedule.json').read_text());remaining=plans['phases']['controls'][7:];assert len(remaining)==11
pd=a.out/'plans';pd.mkdir()
for row in remaining:
 assert not (e/'controls1'/row['name']).exists()
 (pd/row['analysis']).write_bytes((e/'plans2'/row['analysis']).read_bytes())
(pd/'schedule.json').write_text(json.dumps({'phases':{'controls-continuation':remaining},'qualification':'Eleven never-started controls only. First six have equal inner receipts under the old runtime; seventh completed analyzer but changed input invalidates its freeze/receipt and it is not retried. Fresh setup under current runtime required.'},indent=2)+'\n')
record={'observed_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'library':library,'old_sha256':old,'new_sha256':new,'original_control_outer_unchanged':False,'completed_inner_control_count':6,'changed_input_control':'negativeOutputSeparation','changed_input_control_replayed':False,'unstarted_controls':remaining,'prior_final_native_runtime':old,'future_runtime':new,'qualification':'Installed package byte transition. Source/contracts/models unchanged; no old runtime interval repaired or acceptance transferred. Local dpkg observation preserved separately.','reviewed':False,'accepted':False,'certified':False}
(a.out/'transition.json').write_text(json.dumps(record,indent=2)+'\n');os.sync();print('Verified exact runtime transition and11 unstarted controls')
