"""Prepare fresh explicit-path read-only validation/test/seal maps; does not execute them."""
from pathlib import Path
import argparse,hashlib,json,os
HERE=Path(__file__).resolve().parent
R=HERE.parent
B=R.parents[2]
C=B/'contracts/packages/dns-sd-lifecycle'
def h(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def save(p,x):
 with p.open('x')as f:json.dump(x,f,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
def package_pins(paths):return {str(p):h(p)for root in paths for p in root.rglob('*')if p.is_file()}
def main():
 p=argparse.ArgumentParser();p.add_argument('mode',choices=['validation','tests','seal']);p.add_argument('--root',type=Path,required=True);p.add_argument('--evidence',type=Path,required=True);p.add_argument('--delivery',type=Path);p.add_argument('--out',type=Path,required=True);a=p.parse_args();root=a.root.resolve();E=a.evidence.resolve();assert not a.out.exists();P0=R/'register-unregister-v1';L=R/'start-stop-audit-v1';wrapper=P0/'full_runtime_capture02.py'
 packages=[P0,R/'register-unregister-preparation-v1',R/'register-unregister-formal-v1',R/'register-unregister-native-v1',R/'register-unregister-audit-v1',R/'register-unregister-audit-v2',R/'register-unregister-loop-v2',R/'register-unregister-identity-v2',HERE,C/'register-unregister-v1',C/'register-unregister-loop-v2',L]
 pins=package_pins(packages)
 if a.mode=='validation':
  old=json.loads((E/'VALIDATION_INITIAL_MAP01.json').read_text())
  substitutions={str(R/'register-unregister-audit-v1'):str(R/'register-unregister-audit-v2'),str(R/'register-unregister-formal-v1'):str(R/'register-unregister-loop-v2'),str(E/'validation-initial-full01'):str(E/'validation-final-full02'),str(E/'validation-initial01'):str(E/'validation-final02'),str(E/'formal-full01'):str(E/'formal-full02'),str(E/'formal01'):str(E/'formal02'),str(E/'canonical-full01'):str(E/'canonical-full02'),str(E/'prepared01'):str(E/'prepared02'),str(E/'VALIDATION_INITIAL_MAP01.json'):str(a.out.resolve()),str(E/'FORMAL_MAP01.json'):str(E/'FORMAL_MAP02.json')}
  def change(s):
   for x,y in substitutions.items():s=s.replace(x,y)
   return s
  argv=[change(x)for x in old['argv']];pos=argv.index('--');argv[pos:pos]=['--input-root',str(C/'register-unregister-loop-v2'),'--input-root',str(HERE)]
  assert Path(argv[argv.index('--root')+1])==root
  inner=argv[argv.index('--')+1:]
  for n in ['formal02/statuses.json','FORMAL_MAP02.json','canonical-audit02.json','FUNCTION_BODY_DELTA02.json']:pins[str(E/n)]=h(E/n)
  scope='Read-only final64-stage validator; no proof/native rerun. Real solver variance retained; exact full goal/CSV/argv and negative-control scope.'
 elif a.mode=='tests':
  inner=['python3','-B',str(HERE/'publish.py'),'tests','--root',str(root),'--evidence',str(E),'--out',str(E/'tests01')]
  argv=['python3','-B',str(wrapper),'--root',str(root),'--out',str(E/'tests-full01')]
  for path in [root.parent,HERE,P0,L]:argv+=['--input-root',str(path)]
  argv+=['--config',str(a.out.resolve()),'--',*inner];scope='First current-task31policy+15feature tests under contemporaneous source/runtime capture.'
 else:
  assert a.delivery
  anchors=HERE/'PRIOR_ANCHORS.json';assert all(h(n)==v for n,v in json.loads(anchors.read_text()).items())
  inner=['python3','-B',str(HERE/'publish.py'),'seal','--root',str(root),'--evidence',str(E),'--out',str(E/'publication01'),'--scope',str(HERE/'FINAL_SCOPE.md'),'--delivery',str(a.delivery.resolve()),'--pins',str(anchors)]
  for path in packages:inner+=['--assets',str(path)]
  argv=inner;scope='One-shot publication after closed validation/tests. All source/raw/prior anchors rehashed before and after; no mutable active capture or analysis.'
  for n in ['validation-initial01/result.json','validation-final02/result.json','native-audit02/result.json','native-identity03/result.json','tests01/result.json','NATIVE_GEOMETRY_DELTA_AUDIT02.json']:pins[str(E/n)]=h(E/n)
 save(a.out,{'argv':argv,'inner_argv':inner,'pins':pins,'scope':scope,'reviewed':False,'accepted':False,'certified':False});print(h(a.out),len(pins))
if __name__=='__main__':main()
