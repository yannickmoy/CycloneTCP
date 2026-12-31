"""Pin immutable sources and all closed external evidence for one-shot publication."""
from pathlib import Path
import argparse,hashlib,json,os
p=argparse.ArgumentParser();p.add_argument('--evidence',type=Path,required=True);p.add_argument('--delivery',type=Path,required=True);p.add_argument('--assets',type=Path,action='append',required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();e=a.evidence.resolve();here=Path(__file__).resolve().parent
assert not(e/'publication01').exists();argv=['python3','-B',str(here/'publish.py'),'--evidence',str(e),'--out',str(e/'publication01'),'--delivery',str(a.delivery.resolve())]
for d in a.assets:assert d.is_dir();argv+=['--assets',str(d.resolve())]
h=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest();pins={str(p):h(p)for d in [e,here,*a.assets]for p in d.rglob('*')if p.is_file()}
for phase in ['formal-full01','native-full03','validation-full01','native-audit-full03','reader-controls-full01','tests-full01','final-report-full01']:
 d=e/phase;assert json.loads((d/'freeze.json').read_text())['unchanged'] and json.loads((d/'status.json').read_text())['exit']==0
for q in here.glob('*.py'):compile(q.read_text(),str(q),'exec')
with a.out.open('x')as f:json.dump({'argv':argv,'pins':pins,'scope':'One-shot local publication of closed evidence; output and launcher receipt must be outside previously captured inputs. No proof/native/test execution or acceptance promotion.'},f,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
print(json.dumps({'map':str(a.out),'sha256':h(a.out),'pins':len(pins)}))
