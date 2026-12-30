"""Re-read actual native logs against pinned recipe oracles and consumed-header inventory."""
from pathlib import Path
import argparse,hashlib,json,re,shlex

def h(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def read(p):return json.loads(Path(p).read_text())
def main():
 p=argparse.ArgumentParser();p.add_argument("--native",type=Path,required=True);p.add_argument("--headers",type=Path,required=True);p.add_argument("--out",type=Path,required=True);a=p.parse_args();assert not a.out.exists()
 n=a.native;plan=read(n/"plan.json");statuses=read(n/"results.json");observed=read(n/"observations.json");frozen=read(n/"inputs-before.json");headers=read(a.headers/"header-dependencies.json");current=read(n/"header-dependencies.json");controls={};positives={};bindings={}
 for x in plan:
  identity=x["identity"];path=n/identity/"command.log";text=path.read_text(errors="replace");status=statuses[identity]
  assert h(path)==status["log_sha256"] and "timeout" not in status
  category=x["category"]
  if "control" in category:
   assert status["returncode"]==-6
   asan=re.search(r"ERROR: AddressSanitizer: ([^\s]+)",text);access=re.search(r"(READ|WRITE) of size ([0-9]+)",text);assertion=re.search(r"Assertion [`'](.*?)' failed",text)
   actual={"empty":not text.strip(),"asan_category":asan[1] if asan else None,"access":list(access.groups()) if access else None,"ubsan":"runtime error:" in text,"assertion":assertion[1] if assertion else None}
   assert actual=={k:v for k,v in x["oracle"].items() if k!="kind"}
   for k,v in actual.items():assert observed[identity][k]==v
   source_lines=[]
   for raw,line in re.findall(r"(/[^\s():]+\.(?:c|h)):(\d+)",text):
    source=Path(raw)
    if str(source) in frozen:
     lineno=int(line);lines=source.read_text().splitlines();assert 0<lineno<=len(lines)
     source_lines.append({"path":str(source),"sha256":frozen[str(source)],"line":lineno,"text":lines[lineno-1]})
   controls[identity]={**actual,"argv":x["argv"],"raw_sha256":h(path),"captured_source_locations":source_lines,"raw_frames":re.findall(r"^\s*#[0-9]+.*$",text,re.M)[:8],"allocation_geometry":[line for line in text.splitlines() if "located " in line or "region [" in line],"scope":"Finite actual diagnostic; invalid-memory/alias controls do not establish caller ownership or an enforced contract exclusion."}
  else:
   assert status["returncode"]==0
   if category in ("compile","link"):assert not text.strip()
   if category.startswith("positive"):
    assert h(path)==x["oracle"]["stdout_sha256"]
    assert observed[identity]["stdout"]==text
    positives[identity]={"stdout":text,"raw_sha256":h(path),"argv":x["argv"]}
   if category=="headers":
    text=text.replace("\\\n"," ");deps=sorted({str((Path(x["cwd"])/v).resolve()) for v in shlex.split(text.split(":",1)[1])})
    assert deps==current[identity]==headers[identity.replace("headers-after","headers-before")]
    assert set(deps)<=frozen.keys()
    for dep in deps:assert h(dep)==frozen[dep]
   if category=="symbols":
    defined=re.findall(r"^[0-9a-fA-F]+ [Tt] (\w+)$",text,re.M)
    assert set(x["required_symbols"])<=set(defined)
    assert sorted(s for s in defined if s.startswith("__wrap_"))==x["wrapper_symbols"]
    bindings[identity]={"required_actual_symbols":x["required_symbols"],"defined_wrappers":x["wrapper_symbols"],"raw_sha256":h(path)}
 assert len(controls)==173 and len(positives)==46
 report={"controls":controls,"positive_programs":positives,"symbol_bindings":bindings,"native_plan_sha256":h(n/"plan.json"),"actual_m_commands":len(current),"reviewed":False,"accepted":False,"certified":False}
 a.out.write_text(json.dumps(report,indent=2)+"\n");print(json.dumps({"controls":len(controls),"positive_programs":len(positives),"sha256":h(a.out)}))
if __name__=="__main__":main()
