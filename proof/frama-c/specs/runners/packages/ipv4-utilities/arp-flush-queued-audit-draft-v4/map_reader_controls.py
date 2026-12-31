from pathlib import Path
import argparse,json,hashlib,os
p=argparse.ArgumentParser();p.add_argument('--evidence',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();e=a.evidence.resolve();here=Path(__file__).resolve().parent;root=e/'snapshot01/project/CycloneTCP';wrapper=here.parents[1]/'ntp-utilities/runtime-v5/capture.py';full=e/'reader-diagnostic-full01';ctx=here.parent/'arp-flush-queued-formal-v2/contexts.c';inner=['python3','-B',str(here/'preflight.py'),'--formal',str(e/'formal01'),'--contexts',str(ctx),'--out',str(e/'reader-diagnostic01')];inputs=[here,wrapper.parent,ctx.parent,e/'formal01/eva-falseQuiet',e/'formal01/eva-falseEmpty'];argv=['python3','-B',str(wrapper),'--root',str(root),'--out',str(full)]
for d in inputs:argv+=['--input-root',str(d)]
argv+=['--config',str(a.out.resolve()),'--why3-config',str(e/'baseline01/run/why3.conf'),'--',*inner];h=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest();pins={str(p):h(p)for d in inputs for p in d.rglob('*')if p.is_file()}
for name in ['eva-falseQuiet','eva-falseEmpty']:
 s=json.loads((e/'formal01'/name/'status.json').read_text());assert s['returncode']==0 and not s['timeout']
for p in here.glob('*.py'):compile(p.read_text(),str(p),'exec')
with a.out.open('x')as f:json.dump({'argv':argv,'inner_argv':inner,'pins':pins,'scope':'Synthetic reader tests and literal property checks against two completed immutable initial Eva stages only. Active formal schedule outputs are not frozen or treated complete; no analyzer rerun, no synthetic target certificate.'},f,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
print(json.dumps({'map':str(a.out),'sha256':h(a.out),'pins':len(pins)}))
