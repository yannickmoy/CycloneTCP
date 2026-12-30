"""One expected-value correction for the intended ReadFile alias behavior."""
from pathlib import Path
import argparse,json,hashlib,shutil,difflib,sys
p=argparse.ArgumentParser();p.add_argument('--assets',required=True,type=Path);p.add_argument('--out',required=True,type=Path);z=p.parse_args();A=z.assets.resolve();O=z.out.resolve();assert not O.exists();H=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();shutil.copytree(A,O);f=O/'callers.c';s=f.read_text();needle='error_t e=tftpClientReadFile(&c,d,2,&c.inDataPos,0);/*@ assert e==NO_ERROR && c.inDataPos==4; */';replacement=needle.replace('inDataPos==4','inDataPos==2');assert s.count(needle)==1;t=s.replace(needle,replacement);f.write_text(t);(O/'alias-caller.diff').write_text(''.join(difflib.unified_diff(s.splitlines(True),t.splitlines(True),fromfile=str(A/'callers.c'),tofile=str(f))));changes=[]
for src in A.rglob('*'):
 if src.is_file():
  rel=src.relative_to(A);dst=O/rel
  if H(src)!=H(dst):changes.append(str(rel))
assert changes==['callers.c'];(O/'alias-revision.json').write_text(json.dumps({'argv':[sys.executable,*sys.argv],'old':{'path':str(A/'callers.c'),'sha256':H(A/'callers.c')},'new':{'path':str(f),'sha256':H(f)},'changes':changes,'exact_change':'proofReadAlias expected inDataPos 4 -> 2, matching repaired local count behavior.','target_helper_contracts_and_bodies_unchanged':True,'import_reuse':'Fresh combined io-import is source/interface-identical; only independently supplied caller fixture changed.','reviewed':False,'accepted':False,'certified':False},indent=2)+'\n')
