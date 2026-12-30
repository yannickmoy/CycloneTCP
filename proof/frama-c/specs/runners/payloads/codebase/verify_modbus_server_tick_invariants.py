import pathlib,json,sys,argparse,subprocess,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser();p.add_argument('--candidate',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);a=p.parse_args();parent=a.candidate.resolve();w=a.out.resolve();w.mkdir();cmd=json.loads((parent/'independent/command.json').read_text());cmd[cmd.index('-wp-report-json')+1]=str(w/'report.json');cmd[cmd.index('-wp-session')+1]=str(w/'session');cmd+=['-wp-prop','@invariant','-wp-split'];extra={pathlib.Path(__file__)}|{pathlib.Path(k) for k in json.loads((parent/'inputs-before.json').read_text())};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 status={}
 try:v.command_run(cmd,w,timeout=120)
 except (RuntimeError,subprocess.TimeoutExpired) as e:status['error']=str(e)
 if (w/'report.json').exists():
  g=json.loads((w/'report.json').read_text());assert g;assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(w/'command.log').read_text())==[str(len(g))];status.update(passed=sum(x['passed'] for x in g),goals=len(g));print(status,flush=True)
 v.write_json(w/'result.json',status)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
