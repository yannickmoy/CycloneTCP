"""Fresh independent replay of an unchanged Connect candidate with an explicit wall budget."""
import argparse,pathlib,json,sys,re,subprocess
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--candidate',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--wall-timeout',type=int,default=600);args=p.parse_args();parent=args.candidate.resolve();w=args.out.resolve();w.mkdir();src=parent/'independent/command.json';cmd=json.loads(src.read_text());cmd[cmd.index('-wp-report-json')+1]=str(w/'report.json');cmd[cmd.index('-wp-session')+1]=str(w/'session');keys={pathlib.Path(k) for k in json.loads((parent/'inputs-before.json').read_text())};extra=keys|{src,pathlib.Path(__file__)};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);status={'target_view_unchanged':True,'wall_timeout':args.wall_timeout,'candidate':str(parent)}
try:
 try:v.command_run(cmd,w,timeout=args.wall_timeout)
 except (RuntimeError,subprocess.TimeoutExpired) as e:status['error']=str(e)
 if (w/'report.json').exists():
  g=json.loads((w/'report.json').read_text());assert g;assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(w/'command.log').read_text())==[str(len(g))];status['proved']=sum(x['passed'] for x in g);status['scheduled']=len(g);print(status['proved'],status['scheduled'],flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);status['inputs_unchanged']=before==after;v.write_json(w/'status.json',status);assert before==after
