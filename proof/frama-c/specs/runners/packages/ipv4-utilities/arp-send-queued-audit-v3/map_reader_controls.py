from pathlib import Path
import argparse,json,hashlib,os
p=argparse.ArgumentParser();p.add_argument('--evidence',type=Path,required=True);p.add_argument('--out',type=Path,required=True);p.add_argument('--formal-tag',required=True);a=p.parse_args();e=a.evidence.resolve();here=Path(__file__).resolve().parent;root=e/'snapshot01/project/CycloneTCP';wrapper=here.parents[1]/'ntp-utilities/runtime-v5/capture.py';full=e/'reader-controls-full02';mapping=json.loads((e/('FORMAL_MAP'+a.formal_tag+'.json')).read_text());ctx=Path(mapping['inner_argv'][2]).parent/'contexts.c';formal=e/('formal'+a.formal_tag);inner=['python3','-B',str(here/'preflight.py'),'--formal',str(formal),'--contexts',str(ctx),'--nic-source',str(root/'core/nic.c'),'--out',str(e/'reader-controls02')];inputs=[here,wrapper.parent,ctx.parent,formal/'eva-falseInactive',formal/'eva-falseEmpty',formal/'eva-falsePending'];argv=['python3','-B',str(wrapper),'--root',str(root),'--out',str(full)]
for d in inputs:argv+=['--input-root',str(d)]
argv+=['--config',str(a.out.resolve()),'--why3-config',str(e/'baseline01/run/why3.conf'),'--',*inner];h=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest();pins={str(p):h(p)for d in inputs for p in d.rglob('*')if p.is_file()}
for name in ['eva-falseInactive','eva-falseEmpty','eva-falsePending']:
 s=json.loads((formal/name/'status.json').read_text());assert s['returncode']==0 and not s['timeout']
for p in here.glob('*.py'):compile(p.read_text(),str(p),'exec')
with a.out.open('x')as f:json.dump({'argv':argv,'inner_argv':inner,'pins':pins,'scope':'Synthetic reader tests and literal property checks against three completed immutable selected Eva stages only. Other formal stages are independently validated; no analyzer rerun, no synthetic target certificate.'},f,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
print(json.dumps({'map':str(a.out),'sha256':h(a.out),'pins':len(pins)}))
