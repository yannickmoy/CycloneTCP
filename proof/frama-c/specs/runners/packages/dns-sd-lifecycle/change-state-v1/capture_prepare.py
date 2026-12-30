"""Capture source/catalog/profile preparation; no analyzer or native test execution."""
from pathlib import Path
import argparse,hashlib,importlib.util,json,os,shutil,subprocess,sys
HERE=Path(__file__).resolve().parent
SHARES=[Path(p) for p in ("/opt/frama-c/share/frama-c","/opt/frama-c/share/why3","/home/moy/.opam/default/share/why3")]
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,x):
 p.parent.mkdir(parents=True,exist_ok=True)
 with p.open("x") as f:json.dump(x,f,indent=2);f.write("\n");f.flush();os.fsync(f.fileno())
def main():
 p=argparse.ArgumentParser();p.add_argument("--root",type=Path,required=True);p.add_argument("--catalog",type=Path,required=True);p.add_argument("--interfaces",type=Path,required=True);p.add_argument("--implementation",type=Path,required=True);p.add_argument("--prepared",type=Path,required=True);p.add_argument("--out",type=Path,required=True);a=p.parse_args()
 assert not a.out.exists() and not a.prepared.exists()
 for q in (a.out,a.prepared):assert "specs" not in q.resolve().parts
 spec=importlib.util.spec_from_file_location("adapter_inventory",HERE/"lane_importer.py");module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
 command=[sys.executable,"-B",str(HERE/"lane_importer.py"),"prepare","--root",str(a.root.resolve()),"--canonical-catalog",str(a.catalog.resolve()),"--interfaces",str(a.interfaces.resolve()),"--implementation",str(a.implementation.resolve()),"--out",str(a.prepared.resolve())]
 def capture():
  paths=set()
  for repository in module.REPOSITORIES:
   root=a.root.resolve().parent/repository
   if root.is_dir():paths.update(module.source_files(root))
  for root in (HERE,a.catalog.resolve().parent,a.interfaces.resolve().parent):paths.update(q for q in root.rglob("*") if q.is_file() and "__pycache__" not in q.parts)
  for root in SHARES:paths.update(q for q in root.rglob("*") if q.is_file())
  for q in Path("/opt/frama-c/lib").rglob("*"):
   if q.is_file() and (q.suffix in (".cmxs",".so") or q.name=="META"):paths.add(q)
  paths.add(a.implementation.resolve());paths.add(Path(sys.executable).resolve())
  return {str(q.resolve()):h(q) for q in sorted(paths)}
 a.out.mkdir(parents=True);before=capture();save(a.out/"inputs-before.json",before);save(a.out/"argv.json",{"argv":command,"cwd":str(Path.cwd()),"scope":"Preparation only; no analyzer/native execution"})
 print(json.dumps({"inputs":len(before),"argv":command}),flush=True)
 try:
  with (a.out/"command.log").open("xb") as f:r=subprocess.run(command,stdout=f,stderr=subprocess.STDOUT);f.flush();os.fsync(f.fileno())
  save(a.out/"status.json",{"returncode":r.returncode,"log_sha256":h(a.out/"command.log")})
 finally:
  after=capture();save(a.out/"inputs-after.json",after);save(a.out/"freeze.json",{"stable":before==after,"inputs":len(before),"share_files":sum(q.is_file() for d in SHARES for q in d.rglob("*"))})
  if before!=after:raise ValueError("Preparation inputs changed; preserve this attempt")
 if r.returncode:raise ValueError("Preparation failed; inspect preserved diagnostics")
if __name__=="__main__":main()
