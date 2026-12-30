"""Pin read-only final audit maps; no analyzer or native execution."""
from pathlib import Path
import argparse,hashlib,json

def h(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def save(p,x):
 with p.open('x')as f:json.dump(x,f,indent=2);f.write('\n')
def main():
 p=argparse.ArgumentParser();p.add_argument('--evidence',type=Path,required=True);p.add_argument('--root',type=Path,required=True);p.add_argument('--packages',type=Path,required=True);a=p.parse_args();E=a.evidence.resolve();R=a.root.resolve();P=a.packages.resolve();A=P/'parse-ns-records-audit-v2';B=P/'parse-ns-records-v1';L=P/'start-stop-audit-v1';M=Path(__file__).resolve().parent
 def build(name,out,inner,roots,configs):
  roots=[A,B,L,M,*roots,R.parent];cmd=['python3','-B',str(B/'full_runtime_capture02.py'),'--root',str(R),'--out',str(E/out)]
  for d in roots:cmd+=['--input-root',str(d)]
  for q in [E/name,*configs]:cmd+=['--config',str(q)]
  cmd+=['--',*inner];pins={str(q):h(q)for d in [A,B,L,M]for q in d.rglob('*')if q.is_file()}
  for q in configs:pins[str(q)]=h(q)
  save(E/name,{'argv':cmd,'inner_argv':inner,'pins':pins,'scope':'Read-only exact completed phase evidence; no proof/native rerun or acceptance promotion.'})
 inner=['python3','-B',str(A/'validate.py'),'--formal',str(E/'formal01'),'--map',str(E/'FORMAL_MAP02.json'),'--out',str(E/'validation01'),'--freeze',str(E/'formal-full01')]
 build('VALIDATION_MAP01.json','validation-full01',inner,[P/'parse-ns-records-formal-v4',E/'formal01',E/'formal-prepared04',E/'formal-full01',E/'prepared01',E/'prepared02',E/'prepared03'],[E/'FORMAL_MAP02.json',E/'FORMAL_PLAN02.json'])
 inner=['python3','-B',str(A/'native_audit.py'),'--native',str(E/'native01'),'--prepare',str(E/'native-prepared01'),'--map',str(E/'NATIVE_MAP02.json'),'--freeze',str(E/'native-full01'),'--out',str(E/'native-audit01')]
 build('NATIVE_AUDIT_MAP01.json','native-audit-full01',inner,[P/'parse-ns-records-native-v1',E/'native01',E/'native-prepared01',E/'native-full01',E/'prepared01'],[E/'NATIVE_MAP02.json',E/'NATIVE_PLAN01.json'])
 print(json.dumps({n:h(E/n)for n in ['VALIDATION_MAP01.json','NATIVE_AUDIT_MAP01.json']}))
if __name__=='__main__':main()
