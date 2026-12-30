"""Capture the read-only evidence audit and publication sequence separately from native execution."""
from pathlib import Path
import argparse,hashlib,json,os,subprocess,sys

def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,x):
 p.parent.mkdir(parents=True,exist_ok=True)
 with p.open("w") as f:json.dump(x,f,indent=2);f.write("\n");f.flush();os.fsync(f.fileno())
def main():
 p=argparse.ArgumentParser();p.add_argument("--map",type=Path,required=True);p.add_argument("--out",type=Path,required=True);a=p.parse_args();assert not a.out.exists();m=json.loads(a.map.read_text())
 for n,z in m["pins"].items():assert h(Path(n))==z,n
 excluded=[Path(x).resolve() for x in m["outputs"]]+[a.out.resolve()]
 def capture():
  paths=set(map(Path,m["explicit_inputs"]))
  for root in m["input_roots"]:
   for q in Path(root).rglob("*"):
    if q.is_file() and not any(q.resolve()==x or x in q.resolve().parents for x in excluded):paths.add(q.resolve())
  paths.add(a.map.resolve())
  return {str(p):h(p) for p in sorted(paths)}
 a.out.mkdir(parents=True);before=capture();save(a.out/"inputs-before.json",before);results=[]
 try:
  for index,argv in enumerate(m["commands"]):
   log=a.out/(str(index)+".log");save(a.out/(str(index)+"-argv.json"),{"argv":argv,"cwd":str(Path.cwd())})
   with log.open("wb") as f:r=subprocess.run(argv,stdout=f,stderr=subprocess.STDOUT,check=False);f.flush();os.fsync(f.fileno())
   results.append({"argv":argv,"returncode":r.returncode,"log_sha256":h(log)});save(a.out/"results.json",results)
   print(json.dumps({"step":index,"returncode":r.returncode}),flush=True)
   if r.returncode:raise ValueError("Read-only audit/publication failed; preserve this attempt")
 finally:
  after=capture();save(a.out/"inputs-after.json",after);save(a.out/"freeze.json",{"stable":before==after,"inputs":len(before)})
  if before!=after:raise ValueError("Finalization input changed")
 save(a.out/"complete.json",{"steps":len(results),"success":True,"map_sha256":h(a.map),"reviewed":False,"accepted":False,"certified":False})
if __name__=="__main__":main()
