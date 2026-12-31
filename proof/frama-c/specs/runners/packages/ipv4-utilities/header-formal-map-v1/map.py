"""Pin unchanged prepared formal-v3 schedule; exact generated count is26, not draft prose27."""
from pathlib import Path
import argparse,hashlib,json,os,subprocess
p=argparse.ArgumentParser();p.add_argument('--evidence',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();e=a.evidence.resolve();here=Path(__file__).resolve().parent;driver=here.parent/'header-formal-v3';root=e/'snapshot01/project/CycloneTCP';wrapper=here.parents[1]/'ntp-utilities/runtime-v5/capture.py';comparison=here.parents[1]/'ntp-utilities/structural-dump-consumption-v1';why3=e/'baseline01/run/why3.conf';prior=e/'formal-readiness01';candidate=here.parents[3]/'contracts/packages/ipv4-utilities/header-v2';full=e/'formal-full01'
assert json.loads((e/'formal-readiness-full03/freeze.json').read_text())['unchanged']
assert json.loads((e/'formal-readiness-full03/status.json').read_text())['exit']==0
inner=['python3','-B',str(driver/'replay_formal.py'),'--comparison-tools',str(comparison),'--canonical-audit',str(prior/'canonical-audit.json'),'--interface-metadata',str(prior/'interfaces.json'),'--consumption',str(e/'prepared01/consumption.json'),'--why3',str(why3),'--out',str(e/'formal01')]
r=subprocess.run(inner+['--plan-only'],cwd=root,text=True,capture_output=True,check=True);planned=json.loads(r.stdout)
assert len(planned)==26 and len({x['name']for x in planned})==26
from collections import Counter
counts=dict(Counter(x['kind']for x in planned));assert sum('wp'in x['kind']for x in planned)==12
inputs=[here,driver,wrapper.parent,candidate,comparison,e/'prepared01',e/'baseline01',prior,e/'formal-readiness03']
argv=['python3','-B',str(wrapper),'--root',str(root),'--out',str(full)]
for x in inputs:argv+=['--input-root',str(x)]
argv+=['--config',str(a.out.resolve()),'--why3-config',str(why3),'--',*inner]
h=lambda x:hashlib.sha256(Path(x).read_bytes()).hexdigest()
pins={str(x):h(x)for d in inputs for x in d.rglob('*')if x.is_file()}
for x in [e/'FORMAL_READINESS_MAP01.json',e/'FORMAL_READINESS_MAP02.json',e/'FORMAL_READINESS_MAP03.json',root/'proof/frama-c/specs/contracts/catalog.json']:pins[str(x)]=h(x)
with a.out.open('x')as f:json.dump({'argv':argv,'inner_argv':inner,'pins':pins,'planned':planned,'counts':counts,'scope':'Fixed unchanged prepared-v3 schedule:1 parse,13 actual-body finite Eva/From including2 original missing-input controls,12 WP including helpers/combined/actual ordinary callers/false/original. Initial SOURCE_SCOPE27 was an arithmetic typo; generated schedule is authoritative. No prior proof run or body/contract refinement.'},f,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
print(json.dumps({'map':str(a.out),'sha256':h(a.out),'pins':len(pins),'counts':counts}))
