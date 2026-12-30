"""Matched two-context Eva loop-unrolling diagnostic; no function-domain or proof change."""
from pathlib import Path
import argparse,importlib.util,sys,json,subprocess,hashlib
p=argparse.ArgumentParser(add_help=False);p.add_argument('--driver',type=Path,required=True);p.add_argument('--option-out',type=Path,required=True);a,rest=p.parse_known_args();spec=importlib.util.spec_from_file_location('bound_final_replay',a.driver);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);original=m.schedule

def schedule(options):
 selected=[]
 for row in original(options):
  if row['name']=='parse':selected.append(row)
  elif row['name']in ['eva-oneStart','eva-oneStop']:
   old=row['name'];name=old.replace('eva-','eva-unroll4-');row=dict(row);row['name']=name;row['kind']='finite-eva-from-loop-unroll-comparison';row['argv']=[x.replace(str(options.out/old),str(options.out/name))for x in row['argv']];pos=row['argv'].index('-eva-no-skip-stdlib-specs');row['argv'][pos:pos]=['-eva-min-loop-unroll','4'];selected.append(row)
 assert len(selected)==3
 return selected
if '--plan-only'not in rest:
 assert not a.option_out.exists();a.option_out.mkdir();argv=['frama-c','-eva-help'];r=subprocess.run(argv,stdout=subprocess.PIPE,stderr=subprocess.STDOUT);(a.option_out/'help.log').write_bytes(r.stdout);(a.option_out/'status.json').write_text(json.dumps({'argv':argv,'cwd':str(Path.cwd()),'returncode':r.returncode,'log_sha256':hashlib.sha256(r.stdout).hexdigest()},indent=2)+'\n');assert r.returncode==0 and b'-eva-min-loop-unroll' in r.stdout
m.schedule=schedule;sys.argv=[str(a.driver),*rest];m.main()
