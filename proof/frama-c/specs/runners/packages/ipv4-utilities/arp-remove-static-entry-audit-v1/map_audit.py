"""Pin explicit initial/final readers, synthetic reader tests or native audit."""
from pathlib import Path
import argparse,hashlib,json,os
p=argparse.ArgumentParser();p.add_argument('--evidence',type=Path,required=True);p.add_argument('--phase',choices=['initial','final','reader','native'],required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();e=a.evidence.resolve();here=Path(__file__).resolve().parent;wrapper=here.parents[1]/'ntp-utilities/runtime-v5/capture.py';root=e/'snapshot01/project/CycloneTCP';why3=e/'baseline01/run/why3.conf';inputs=[here,wrapper.parent,e/'baseline01'];extra=[]
def closed(directory):
 assert json.loads((directory/'status.json').read_text())['exit']==0 and json.loads((directory/'freeze.json').read_text())['unchanged']
if a.phase in ['initial','final']:
 initial=a.phase=='initial';formal=e/('assess01'if initial else'final01');capture=e/('assess-full01'if initial else'final-full01');mapping=e/('ASSESS_MAP01.json'if initial else'FINAL_MAP01.json');closed(capture);data=json.loads(mapping.read_text());av=data['inner_argv'];get=lambda name:Path(av[av.index(name)+1]);consumption=get('--consumption');view=Path(json.loads(consumption.read_text())['view']);driver=Path(av[2]);ready=get('--metadata').parent
 output=e/('validation-initial01'if initial else'validation01');full=e/('validation-initial-full01'if initial else'validation-full01')
 inner=['python3','-B',str(here/'validate.py'),'--formal',str(formal),'--map',str(mapping),'--freeze',str(capture),'--out',str(output)]
 inputs += [formal,capture,view,consumption.parent,driver.parent,ready];extra.append(mapping)
elif a.phase=='reader':
 closed(e/'validation-full01');driver=here/'preflight.py';formal=e/'final01';contexts=here.parent/'arp-remove-static-entry-final-v1/contexts.c';output=e/'reader-controls01';full=e/'reader-controls-full01'
 inner=['python3','-B',str(driver),'--out',str(output),'--formal',str(formal),'--contexts',str(contexts),'--nic-source',str(root/'core/nic.c')];inputs += [formal,e/'validation01'];extra += [contexts]
else:
 mapping=e/'NATIVE_MAP02.json';capture=e/'native-full02';closed(capture);data=json.loads(mapping.read_text());av=data['inner_argv'];get=lambda name:Path(av[av.index(name)+1]);package=here.parent/'arp-remove-static-entry-native-audit-v1';output=e/'native-audit02';full=e/'native-audit-full02'
 inner=['python3','-B',str(package/'native_audit.py'),'--map',str(mapping),'--native',str(e/'native02'),'--capture',str(capture),'--out',str(output)];inputs += [package,e/'native02',capture,get('--headers').parent,get('--fixture').parent,Path(av[2]).parent,e/'prepared02'];extra += [mapping]
assert not output.exists() and not full.exists()
argv=['python3','-B',str(wrapper),'--root',str(root),'--out',str(full)]
for d in inputs:argv += ['--input-root',str(d)]
for f in extra:argv += ['--config',str(f)]
argv += ['--config',str(a.out.resolve()),'--why3-config',str(why3),'--',*inner]
h=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest();pins={str(p):h(p)for d in inputs for p in d.rglob('*')if p.is_file()};pins.update({str(f):h(f)for f in extra})
for q in here.glob('*.py'):compile(q.read_text(),str(q),'exec')
with a.out.open('x')as f:json.dump({'argv':argv,'inner_argv':inner,'pins':pins,'phase':a.phase,'scope':'Read-only exact source/argv/goal/TSV/From/native audit or synthetic reader tests. No analyzer, target program, proof promotion or historical current-input inference.'},f,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
print(json.dumps({'map':str(a.out),'sha256':h(a.out),'pins':len(pins)}))
