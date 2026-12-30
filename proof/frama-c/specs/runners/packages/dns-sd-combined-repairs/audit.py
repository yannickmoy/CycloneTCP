"""Read-only combined formatter native schedule/source audit; outputs external."""
from pathlib import Path
import argparse,collections,hashlib,importlib.util,json,re,sys
sys.dont_write_bytecode=True

def h(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def read(p):return json.loads(Path(p).read_text())
def save(p,x):
 if p.exists():raise ValueError("Fresh audit output required")
 p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(x,indent=2)+"\n")
def source_identity(comp):
 originals={str(p.relative_to(comp/"sources/original")):h(p) for p in (comp/"sources/original").rglob("*") if p.is_file()}
 candidates={str(p.relative_to(comp/"sources/aggregate")):h(p) for p in (comp/"sources/aggregate").rglob("*") if p.is_file()}
 assert originals.keys()==candidates.keys()
 changed=[p for p in originals if originals[p]!=candidates[p]]
 assert changed==["CycloneTCP/dns_sd/dns_sd_responder_misc.c"],changed
 return {"files_per_variant":len(originals),"changed":changed,"original_sha256":originals[changed[0]],"aggregate_sha256":candidates[changed[0]]}
def schedule(root):
 plan=read(root/"plan.json");actual=read(root/"executed.json");results=read(root/"results.json")
 assert plan==actual and len(plan)==len(results)==len({x["identity"] for x in plan})
 freeze=read(root/"freeze.json");assert freeze["stable"]
 before=read(root/"inputs-before.json");after=read(root/"inputs-after.json");assert before==after
 counts=collections.Counter();proof={}
 for x in plan:
  identity=x["identity"];status=results[identity];base=root/identity
  assert read(base/"argv.json")=={"argv":x["argv"],"cwd":x["cwd"]}
  assert read(base/"status.json")==status and h(base/"command.log")==status["log_sha256"]
  assert "timeout" not in status
  assert status["returncode"]==(-6 if "control" in x["category"] else 0)
  counts[x["category"]]+=1
 return {"commands":len(plan),"categories":dict(counts),"inputs":len(before),"shares":freeze["share_files"],"plan_sha256":h(root/"plan.json"),"freeze_sha256":h(root/"freeze.json")}
def preprocess(comp,check,composer):
 spec=importlib.util.spec_from_file_location("composer",composer);module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
 pairs={}
 for item in read(check/"plan.json"):
  if item["category"]!="preprocess":continue
  key=item["identity"].replace("original-plain","PAIR-plain").replace("repaired-plain","PAIR-plain").replace("original-sanitized","PAIR-sanitized").replace("repaired-sanitized","PAIR-sanitized")
  pairs.setdefault(key,{})[item["variant"]]=item
 result={}
 for key,items in pairs.items():
  assert set(items)=={"original","aggregate"}
  texts={};hashes={}
  for variant,item in items.items():
   p=check/item["identity"]/"command.log";hashes[variant]=h(p)
   texts[variant]=p.read_text().replace(str(comp/"sources"/variant),"<SOURCE_VARIANT>")
  before=texts["original"];after=texts["aggregate"]
  source=items["original"]["argv"][-1]
  if source.endswith("/dns_sd/dns_sd_responder_misc.c"):
   replacements=[]
   for name in module.REPAIRS.values():
    a,b=module.function(before,name);c,d=module.function(after,name);replacements.append((a,b,after[c:d]))
   projected=before
   for a,b,text in sorted(replacements,reverse=True):projected=projected[:a]+text+projected[b:]
   assert projected==after,key
   classification="exact five formatter function replacements after source-path normalization"
  else:
   assert before==after,key
   classification="identical after source-path normalization"
  result[key]={"classification":classification,"raw_sha256":hashes,"source":source}
 return {"pairs":result,"count":len(result),"normalization":"Only exact captured original/aggregate source-root path prefixes; path-valued source location strings remain a stated observational difference."}
def main():
 p=argparse.ArgumentParser();p.add_argument("--composition",type=Path,required=True);p.add_argument("--headers",type=Path,required=True);p.add_argument("--check",type=Path,required=True);p.add_argument("--native",type=Path);p.add_argument("--composer",type=Path,required=True);p.add_argument("--out",type=Path,required=True);a=p.parse_args()
 result={"source_identity":source_identity(a.composition),"headers":schedule(a.headers),"check":schedule(a.check),"preprocessing":preprocess(a.composition,a.check,a.composer),"reviewed":False,"accepted":False,"certified":False}
 if a.native:
  result["native"]=schedule(a.native);result["observations"]=read(a.native/"observations.json")
  result["finite_scope"]="Actual original/aggregate bodies and retained fixtures, current captured compiler/ABI/libc, no formal proof or general lifetime/alias/network delivery closure. Direct/reached abort-only Goodbye wrapper in malformed registration contexts only. All other retained callees execute their actual bodies."
 save(a.out,result);print(json.dumps({"audit_sha256":h(a.out),"native_commands":result.get("native",{}).get("commands"),"preprocessing_pairs":result["preprocessing"]["count"]}))
if __name__=="__main__":main()
