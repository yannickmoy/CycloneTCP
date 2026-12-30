"""Copy an immutable recipe package, localizing only exact profile include paths."""
from pathlib import Path
import argparse,hashlib,json,re,shutil

def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def main():
 p=argparse.ArgumentParser();p.add_argument("--assets",type=Path,required=True);p.add_argument("--worker",type=Path,required=True);p.add_argument("--out",type=Path,required=True);a=p.parse_args()
 assert not a.out.exists();old= json.loads((a.assets/"SOURCE_MANIFEST.json").read_text())
 for n,z in old.items():assert h(a.assets/n)==z
 shutil.copytree(a.assets,a.out)
 root=a.worker/"CycloneTCP/proof/frama-c";base=root/"codebase/config/net_config.h";captured={};changes={}
 def copy(source):
  source=source.resolve();rel=source.relative_to(root.resolve());target=a.out/"baseline-config"/rel
  if source in captured:return
  assert source.suffix in (".c",".h")
  data=source.read_bytes();captured[source]={"sha256":h(source),"copy":str(target.relative_to(a.out))}
  target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(data)
  for token in re.findall(r'^\s*#\s*include\s+"([^"\n]+)"',data.decode(),re.M):
   dependency=(source.parent/token).resolve();assert dependency.is_file(),dependency
   assert not Path(token).is_absolute(),"Nested absolute includes require separate mapping"
   copy(dependency)
 copy(base)
 for profile in (a.out/"profiles").glob("*/net_config.h"):
  oldtext=profile.read_text();line='#include "'+str(base)+'"'
  assert oldtext.splitlines()[0]==line and oldtext.count(str(base))==1
  newtext=oldtext.replace(line,'#include "../../baseline-config/codebase/config/net_config.h"',1)
  profile.write_text(newtext);assert "/home/moy/" not in newtext
  changes[str(profile.relative_to(a.out))]={"before_sha256":hashlib.sha256(oldtext.encode()).hexdigest(),"after_sha256":h(profile),"substitution":{"from":line,"to":newtext.splitlines()[0]}}
 for source,entry in captured.items():assert h(source)==entry["sha256"]
 manifest={"previous_assets_manifest_sha256":h(a.assets/"SOURCE_MANIFEST.json"),"config_inputs":{str(k):v for k,v in captured.items()},"profile_include_changes":changes,"scope":"Only profile include relocation to exact byte copies of the actual four-header config closure; fixture, recipes and production bodies unchanged."}
 (a.out/"PROFILE_LOCALIZATION.json").write_text(json.dumps(manifest,indent=2)+"\n")
 (a.out/"SOURCE_MANIFEST.json").write_text(json.dumps({str(q.relative_to(a.out)):h(q) for q in sorted(a.out.rglob("*")) if q.is_file() and q.name!="SOURCE_MANIFEST.json"},indent=2)+"\n")
 print(json.dumps({"profiles":len(changes),"copied_config_headers":len(captured),"manifest_sha256":h(a.out/"SOURCE_MANIFEST.json")}))
if __name__=="__main__":main()
