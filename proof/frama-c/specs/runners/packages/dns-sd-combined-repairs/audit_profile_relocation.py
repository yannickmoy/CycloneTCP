"""Verify source-bound profile relocation preserves every emitted native translation unit."""
from pathlib import Path
import argparse,hashlib,json

def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):return json.loads(p.read_text())
def main():
 p=argparse.ArgumentParser();p.add_argument("--before",type=Path,required=True);p.add_argument("--after",type=Path,required=True);p.add_argument("--before-assets",type=Path,required=True);p.add_argument("--after-assets",type=Path,required=True);p.add_argument("--out",type=Path,required=True);a=p.parse_args();assert not a.out.exists()
 mapping=read(a.after_assets/"PROFILE_LOCALIZATION.json")
 for name,x in mapping["profile_include_changes"].items():
  old=(a.before_assets/name).read_text();new=(a.after_assets/name).read_text()
  assert h(a.before_assets/name)==x["before_sha256"] and h(a.after_assets/name)==x["after_sha256"]
  assert old.count(x["substitution"]["from"])==1 and old.replace(x["substitution"]["from"],x["substitution"]["to"])==new
 for source,x in mapping["config_inputs"].items():assert h(Path(source))==h(a.after_assets/x["copy"])==x["sha256"]
 for path in (a.before_assets/"fixtures").rglob("*"):
  if path.is_file():assert h(path)==h(a.after_assets/path.relative_to(a.before_assets))
 assert h(a.before_assets/"recipes.json")==h(a.after_assets/"recipes.json")
 plan=read(a.before/"plan.json");afterplan=read(a.after/"plan.json");assert len(plan)==len(afterplan)
 pairs={}
 for x,y in zip(plan,afterplan):
  assert x["identity"]==y["identity"] and x["category"]==y["category"]
  if x["category"]!="preprocess":continue
  left=a.before/x["identity"]/"command.log";right=a.after/y["identity"]/"command.log"
  assert left.read_text().replace(str(a.before_assets),"<ASSETS>")==right.read_text().replace(str(a.after_assets),"<ASSETS>"),x["identity"]
  pairs[x["identity"]]={"before_sha256":h(left),"after_sha256":h(right)}
 assert len(pairs)==324
 a.out.write_text(json.dumps({"preprocessed_units":pairs,"count":len(pairs),"normalization":"Only exact assets directory prefixes in source-location strings; config bytes and all other preprocessed tokens unchanged.","profile_localization_sha256":h(a.after_assets/"PROFILE_LOCALIZATION.json")},indent=2)+"\n")
 print(json.dumps({"units":len(pairs),"sha256":h(a.out)}))
if __name__=="__main__":main()
