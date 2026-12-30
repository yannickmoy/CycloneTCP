"""Resolve and hash selected actual GCC tools/runtime libraries without running fixtures."""
from pathlib import Path
import hashlib,json,os,re,shutil,subprocess

def resolve(directory):
 directory.mkdir(parents=True,exist_ok=False)
 gcc=Path(shutil.which("gcc")).resolve();gcc_digest=hashlib.sha256(gcc.read_bytes()).hexdigest()
 paths={gcc};records=[]
 options=["-print-prog-name="+n for n in ("cc1","as","collect2","ld")]
 options += ["-print-file-name="+n for n in ("libc.so.6","libm.so.6","libasan.so","libubsan.so","libgcc_s.so.1","libstdc++.so.6")]
 for option in options:
  argv=[str(gcc),option];r=subprocess.run(argv,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,check=False,timeout=15)
  text=r.stdout.decode();assert r.returncode==0 and len(text.splitlines())==1
  value=text.strip();p=Path(value) if Path(value).is_absolute() else Path(shutil.which(value) or "/nonexistent")
  assert p.is_file(),(option,value);paths.add(p.resolve());records.append({"argv":argv,"returncode":r.returncode,"stdout":text,"resolved":str(p.resolve())})
 # The shared dependencies of tools are read via ldd; this does not execute test programs.
 ldd=Path(shutil.which("ldd")).resolve();paths.add(ldd)
 for binary in sorted(paths.copy()):
  if binary==ldd:continue
  argv=[str(ldd),str(binary)];r=subprocess.run(argv,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,check=False,timeout=15);text=r.stdout.decode()
  assert r.returncode==0,(argv,r.returncode,text)
  record={"argv":argv,"returncode":r.returncode,"stdout":text};records.append(record)
  for name in re.findall(r"(?:=> )?(/[^\s]+)",text):
   p=Path(name);assert p.is_file(),name;paths.add(p.resolve())
 assert hashlib.sha256(gcc.read_bytes()).hexdigest()==gcc_digest
 (directory/"queries.json").write_text(json.dumps(records,indent=2)+"\n")
 (directory/"selected-paths.json").write_text(json.dumps(sorted(map(str,paths)),indent=2)+"\n")
 return paths
