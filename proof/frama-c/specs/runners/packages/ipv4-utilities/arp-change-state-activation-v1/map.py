"""Pin a fresh reserved successor claim after its predecessor has been sealed."""
from pathlib import Path
import argparse,json,hashlib,os
p=argparse.ArgumentParser();p.add_argument('--main',type=Path,required=True);p.add_argument('--evidence',type=Path,required=True);p.add_argument('--predecessor',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();here=Path(__file__).resolve().parent;e=a.evidence.resolve();main=a.main.resolve();prior=a.predecessor.resolve();h=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
assert (prior/'POSTSEAL.json').is_file()and(e/'snapshot01/READY.json').is_file()
argv=['python3','-B',str(here/'activate.py'),'--main',str(main),'--evidence',str(e),'--predecessor',str(prior)]
files=[*here.glob('*'),*prior.glob('*'),e/'snapshot01/READY.json',e/'snapshot01/inputs-before.json',e/'snapshot01/inputs-after.json']
code=main/'proof/frama-c/codebase';files += [code/'continuous-dispatch-20261230.json',code/'eva-first-investigation-queue.json',code/'investigations/index.json',*list((code/'continuous-dispatch-state').glob('*.json'))]
pins={str(p):h(p)for p in files if p.is_file()}
for p in here.glob('*.py'):compile(p.read_text(),str(p),'exec')
with a.out.open('x')as f:json.dump({'argv':argv,'pins':pins,'scope':'Fresh reserved dedup/source claim only. Mutates own lane state after predecessor byte verification; no analyzer execution or central registry/queue mutation.'},f,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
print(json.dumps({'map':str(a.out),'sha256':h(a.out),'pins':len(pins)}))
