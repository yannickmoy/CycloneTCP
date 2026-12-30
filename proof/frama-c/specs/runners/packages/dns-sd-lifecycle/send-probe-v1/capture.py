"""Capture a mapped private original-body Importer invocation and preserve failures."""
from pathlib import Path
import argparse,hashlib,json,os,shutil,subprocess,sys
SHARES=[Path(p) for p in ("/opt/frama-c/share/frama-c","/opt/frama-c/share/why3","/home/moy/.opam/default/share/why3")]
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,x):
 p.parent.mkdir(parents=True,exist_ok=True)
 with p.open("x") as f:json.dump(x,f,indent=2);f.write("\n");f.flush();os.fsync(f.fileno())
def main():
 p=argparse.ArgumentParser();p.add_argument("--map",type=Path,required=True);p.add_argument("--out",type=Path,required=True);a=p.parse_args();assert not a.out.exists();m=json.loads(a.map.read_text())
 os.environ["PATH"]=m["path_prefix"]+":"+os.environ["PATH"]
 def capture():
  paths={a.map.resolve(),Path(__file__).resolve()}
  for n in m["files"]:paths.add(Path(n).resolve())
  for name in m["roots"]:
   paths.update(q.resolve() for q in Path(name).rglob("*") if q.is_file() and "__pycache__" not in q.parts)
  for d in SHARES:paths.update(q.resolve() for q in d.rglob("*") if q.is_file())
  paths.update(q.resolve() for q in Path("/opt/frama-c/lib").rglob("*") if q.is_file() and (q.suffix in (".cmxs",".so") or q.name=="META"))
  for name in ("frama-c","why3","alt-ergo","z3","cvc5","gcc","python3"):
   binary=shutil.which(name);assert binary,name;paths.add(Path(binary).resolve())
  return {str(p):h(p) for p in sorted(paths)}
 a.out.mkdir(parents=True);before=capture();save(a.out/"inputs-before.json",before);save(a.out/"argv.json",{"argv":m["argv"],"cwd":str(Path.cwd()),"scope":m["scope"]})
 print(json.dumps({"inputs":len(before),"scope":m["scope"],"argv":m["argv"]}),flush=True)
 try:
  with (a.out/"command.log").open("xb") as f:r=subprocess.run(m["argv"],stdout=f,stderr=subprocess.STDOUT);f.flush();os.fsync(f.fileno())
  save(a.out/"status.json",{"returncode":r.returncode,"log_sha256":h(a.out/"command.log")})
 finally:
  after=capture();save(a.out/"inputs-after.json",after);save(a.out/"freeze.json",{"stable":before==after,"inputs":len(before),"share_files":sum(q.is_file() for d in SHARES for q in d.rglob("*"))})
  if before!=after:raise ValueError("Consumption inputs changed; preserve this attempt")
 if r.returncode:raise ValueError("Importer command failed; inspect preserved diagnostics")
if __name__=="__main__":main()
