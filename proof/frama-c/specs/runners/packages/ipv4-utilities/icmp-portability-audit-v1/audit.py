"""Compare actual source bindings without treating alias enumeration order as semantics."""
from pathlib import Path
import argparse,hashlib,json
p=argparse.ArgumentParser();p.add_argument('--original',type=Path,required=True);p.add_argument('--fresh',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();assert not a.out.exists();h=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
raw=[json.loads(p.read_text())for p in[a.original,a.fresh]];differences=[]
for x in raw:
 body=x['body_audit'];assert h(body['path'])==body['sha256'];body.pop('path')
 for group,identities in x['logical_dependency_groups'].items():
  for identity,bindings in identities.items():
   assert all(set(b)=={'path','resolved','sha256'}for b in bindings)
   for b in bindings:assert h(b['path'])==b['sha256']and str(Path(b['path']).resolve())==b['resolved']
   identities[identity]=sorted(bindings,key=lambda b:(b['path'],b['resolved'],b['sha256']))
assert raw[0]==raw[1]
a.out.mkdir();(a.out/'result.json').write_text(json.dumps({'original':str(a.original),'original_sha256':h(a.original),'fresh':str(a.fresh),'fresh_sha256':h(a.fresh),'equal_after_declared_normalization':True,'normalization':['Omit only fresh body-audit output path, retaining and checking identical body-audit content hash.','Sort each alias-binding list by all three fields, preserving multiplicity and every actual lexical/resolved path/hash.'],'scope':'Read-only portability comparison. Earlier uncaptured exploratory dictionary comparison failed because alias lists from source sets changed enumeration order; no compiler/proof rerun or source/input change. No historical capture inferred.'},indent=2)+'\n')
print('PASS: identical source/interface/body/dependency bindings modulo declared output path and alias enumeration order')
