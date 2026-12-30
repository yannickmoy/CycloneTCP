"""One final exact-command rerun with corrected installed-plugin provenance."""
import argparse,pathlib,json,subprocess,hashlib,os
p=argparse.ArgumentParser();p.add_argument('--evidence',type=pathlib.Path,required=True);a=p.parse_args();e=a.evidence.resolve();here=pathlib.Path(__file__).resolve().parent;rp=here.parent
for phase in ['final1','controls1','callers1','native1','final2']:
 d=e/(phase+'-full');assert json.loads((d/'freeze.json').read_text())['unchanged'];assert json.loads((d/'status.json').read_text())['exit']==0
old=json.loads((e/'final1-plan.json').read_text());cmd=old['argv'];cmd=[str(here/'full_share_freeze_outputs.py') if x==str(rp/'tick-link-proof-v3/full_share_freeze_outputs.py') else str(e/'final3-full') if x==str(e/'final1-full') else str(e/'final3') if x==str(e/'final1') else x for x in cmd]
assert not (e/'final3').exists() and not (e/'final3-full').exists()
i=cmd.index('--');cmd[i:i]=['--input-root',str(here)]
plan={'argv':cmd,'previous_argv':old['argv'],'reason':'Complete Frama-C installation, Opam libraries and resolved ELF dependencies captured; unchanged source/contracts/limits/final analysis flags','contract_refinement':False,'old_evidence_retained':True}
(e/'final3-plan.json').write_text(json.dumps(plan,indent=2)+'\n')
with (e/'final3-wrapper.log').open('x') as f:rc=subprocess.run(cmd,cwd=pathlib.Path.cwd(),stdout=f,stderr=subprocess.STDOUT).returncode
(e/'final3-wrapper-status.json').write_text(json.dumps({'exit':rc})+'\n');os.sync();assert rc==0
f=json.loads((e/'final3-full/freeze.json').read_text());assert f['unchanged']
pins=json.loads((e/'final3-full/inputs-before.json').read_text());assert any(x.endswith('/core/wp.cmxs') for x in pins);assert any(x.endswith('/core/eva.cmxs') for x in pins);assert any(x.endswith('/core/from.cmxs') for x in pins)
assert any(x.endswith('/why3/why3.cmxs') for x in pins);assert any(x.endswith('/qed/qed.cmxs') for x in pins)
print('Final complete-runtime capture closed',f['count'])
