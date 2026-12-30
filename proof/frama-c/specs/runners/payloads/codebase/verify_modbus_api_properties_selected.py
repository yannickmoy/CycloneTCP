"""Focused independent properties for API rejection; excluded assigns remain unproved."""
import argparse,json,pathlib,sys,subprocess,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--candidate',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--selection',default='-@assigns');args=p.parse_args();parent=args.candidate.resolve();d=args.out.resolve();d.mkdir();cmd=json.loads((parent/'independent/command.json').read_text());cmd[cmd.index('-wp-report-json')+1]=str(d/'report.json');cmd[cmd.index('-wp-session')+1]=str(d/'session');cmd+=['-wp-prop='+args.selection];extra={pathlib.Path(__file__)}|{pathlib.Path(k) for k in json.loads((parent/'inputs-before.json').read_text())};before=v.inputs(extra);v.write_json(d/'inputs-before.json',before)
try:
 row={'selection':args.selection,'qualification':'Filtered obligations only; full run/assigns failure is retained, no full-function certificate.'}
 try:v.command_run(cmd,d,timeout=120)
 except (RuntimeError,subprocess.TimeoutExpired) as e:row['error']=str(e)
 if (d/'report.json').exists():
  g=json.load(open(d/'report.json'));assert g and len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(d/'command.log').read_text())==[str(len(g))];row.update(passed=sum(x['passed'] for x in g),goals=len(g));print(row,flush=True)
 v.write_json(d/'result.json',row)
finally:
 after=v.inputs(extra);v.write_json(d/'inputs-after.json',after);assert before==after
