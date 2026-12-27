"""Replay the long-topic scope with the checked shift-to-division tactic enabled."""
import argparse,pathlib,json,sys,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--candidate',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--wall-timeout',type=int,default=600);args=p.parse_args();parent=args.candidate.resolve();d=args.out.resolve();d.mkdir();src=parent/'independent/command.json';cmd=json.loads(src.read_text());cmd[cmd.index('-wp-report-json')+1]=str(d/'report.json');cmd[cmd.index('-wp-session')+1]=str(d/'session');cmd[cmd.index('-wp-prover')+1]='tip,alt-ergo,z3,cvc5';cmd+=['-wp-strategy','CoreShift'];extra={pathlib.Path(k) for k in json.loads((parent/'inputs-before.json').read_text())}|{src,pathlib.Path(__file__)};before=v.inputs(extra);v.write_json(d/'inputs-before.json',before)
try:
 v.command_run(cmd,d,timeout=args.wall_timeout);g=json.loads((d/'report.json').read_text());assert g and len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(d/'command.log').read_text())==[str(len(g))];print(sum(x['passed'] for x in g),len(g),flush=True)
 for x in g:
  if not x['passed']:print(x['goal'],flush=True)
finally:
 after=v.inputs(extra);v.write_json(d/'inputs-after.json',after);assert before==after
