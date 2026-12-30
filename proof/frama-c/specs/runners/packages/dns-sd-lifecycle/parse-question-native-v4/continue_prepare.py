"""Continue preparation, reusing only exact completed nonfixture command records."""
from pathlib import Path
import argparse,hashlib,importlib.util,json,shutil,sys
p=argparse.ArgumentParser();p.add_argument('--reuse',type=Path,required=True);p.add_argument('--driver',type=Path,required=True);a,rest=p.parse_known_args();spec=importlib.util.spec_from_file_location('native_bound',a.driver);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);run=m.command
prior=json.loads((a.reuse/'schedule.json').read_text());available={}
for row in prior:
 log=a.reuse/(row['name']+'.log');status=log.with_suffix('.status.json');argv=log.with_suffix('.argv.json')
 if row.get('unit')=='fixture' or row.get('key','').endswith('-22') or not status.exists():continue
 st=json.loads(status.read_text());assert not st['timeout'] and m.h(log)==st['log_sha256'];expected=1 if row['role']=='strict-original' and row.get('unit')in m.WARN else 0;assert st['returncode']==expected
 actual=json.loads(argv.read_text());assert actual['argv']==row['argv'] and actual['cwd']==row['cwd'];key=(tuple(row['argv']),row['cwd']);assert key not in available;available[key]=(log,st)
used=[]
def command(argv,cwd,out,env=None):
 key=(tuple(argv),str(cwd))
 if key not in available:return run(argv,cwd,out,env)
 old,st=available.pop(key)
 for suffix in ['.log','.argv.json','.status.json']:
  source=old if suffix=='.log' else old.with_suffix(suffix);destination=out if suffix=='.log' else out.with_suffix(suffix);assert not destination.exists();shutil.copyfile(source,destination)
 used.append({'source':str(old),'destination':str(out),'log_sha256':m.h(old),'argv_sha256':m.h(old.with_suffix('.argv.json')),'status_sha256':m.h(old.with_suffix('.status.json'))});m.save(out.with_suffix('.reuse.json'),used[-1]);return st
m.command=command;sys.argv=[str(a.driver),*rest];m.main();assert not available;out=Path(rest[rest.index('--out')+1]);m.save(out/'reuse.json',{'prior':str(a.reuse),'reused':used,'scope':'Exact historical nonfixture command records copied as reuse, not claimed executed in continuation. Failed fixture strict and its old dependency discovery are not reused.'});print(json.dumps({'reused':len(used),'new_commands':len(json.loads((out/'schedule.json').read_text()))-len(used)}))
