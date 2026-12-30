"""Matched property partitions for the unchanged server-init independent proof."""
import argparse,pathlib,json,sys,re,concurrent.futures,subprocess
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--parent',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);a=p.parse_args();parent=a.parent.resolve();w=a.out.resolve();w.mkdir();base=json.loads((parent/'independent/command.json').read_text());extra={pathlib.Path(__file__),parent/'independent/command.json'}|{pathlib.Path(k) for k in json.loads((parent/'inputs-before.json').read_text())};jobs=[]
for name,selector in [('assertions','@assert'),('posts','@ensures'),('frames','@assigns'),('callee-requirements','@requires')]:
 cmd=base.copy();dst=w/name;cmd[cmd.index('-wp-report-json')+1]=str(dst/'report.json');cmd[cmd.index('-wp-session')+1]=str(dst/'session')
 if selector:cmd+=['-wp-prop',selector]
 else:cmd[cmd.index('-wp-prover')+1]='none'
 # Preserve every source/model/initialization option; audit permitted differences only.
 def normalized(c):
  c=c.copy()
  for opt in ['-wp-report-json','-wp-session','-wp-prover']:
   i=c.index(opt);del c[i:i+2]
  if '-wp-prop' in c:i=c.index('-wp-prop');del c[i:i+2]
  return c
 assert normalized(cmd)==normalized(base)
 jobs.append((name,dst,cmd))
before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 def execute(job):
  name,dst,cmd=job;status={}
  try:v.command_run(cmd,dst,timeout=180)
  except (RuntimeError,subprocess.TimeoutExpired) as e:status['error']=str(e)
  pp=dst/'report.json'
  if pp.exists():
   g=json.loads(pp.read_text());assert g and len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(dst/'command.log').read_text())==[str(len(g))];status.update(passed=sum(x['passed'] for x in g),goals=len(g))
  print(name,status,flush=True);return name,status
 with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:statuses=dict(pool.map(execute,jobs))
 v.write_json(w/'status.json',statuses)
 assert all('error' not in x for x in statuses.values())
 v.write_json(w/'result.json',{'category_statuses':statuses,'complete_property_coverage':False,'next_step':'Run verify_modbus_server_init_partition_reference.py against these categories and the same parent to validate complete schedule coverage.'})

finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
