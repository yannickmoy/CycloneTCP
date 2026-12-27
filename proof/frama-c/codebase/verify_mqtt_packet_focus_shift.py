"""Frozen selected-goal diagnostic for packet input; not a complete-function certificate."""
import argparse,pathlib,json,sys,re,subprocess
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--candidate',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--properties',required=True);args=p.parse_args();parent=args.candidate.resolve();w=args.out.resolve();w.mkdir();src=parent/'independent/command.json';cmd=json.loads(src.read_text());cmd[cmd.index('-wp-report-json')+1]=str(w/'report.json');cmd[cmd.index('-wp-session')+1]=str(w/'session');cmd+=['-wp-prop',args.properties,'-wp-strategy','CoreShift'];cmd[cmd.index('-wp-prover')+1]='tip,alt-ergo,z3,cvc5';extra={pathlib.Path(k) for k in json.loads((parent/'inputs-before.json').read_text())}|{src,pathlib.Path(__file__)};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);status={'diagnostic_only':True,'strategy':'CoreShift','properties':args.properties}
try:
 try:v.command_run(cmd,w,timeout=180)
 except (RuntimeError,subprocess.TimeoutExpired) as e:status['error']=str(e)
 if (w/'report.json').exists():
  g=json.loads((w/'report.json').read_text());assert g;assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(w/'command.log').read_text())==[str(len(g))];status.update(proved=sum(x['passed'] for x in g),scheduled=len(g));print(status['proved'],status['scheduled'],flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);status['inputs_unchanged']=before==after;v.write_json(w/'status.json',status);assert before==after
