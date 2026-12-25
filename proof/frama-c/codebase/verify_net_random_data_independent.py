import argparse,pathlib,json,shlex,sys,subprocess
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser();p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();w=args.out.resolve();w.mkdir();src=args.run.resolve()/'core__net_misc.c/netGenerateRandData/command.txt';a=shlex.split(src.read_text());a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(w/'report.json');a[a.index('-wp-session')+1]=str(w/'session');extra={src,pathlib.Path(__file__)};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);status={}
try:v.command_run(a,w)
except (RuntimeError,subprocess.TimeoutExpired) as exc:status['error']=str(exc)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);status['inputs_unchanged']=before==after;v.write_json(w/'status.json',status)
assert before==after
if (w/'report.json').exists():
 g=json.load((w/'report.json').open());v.write_json(w/'result.json',{'goals':g});print(len(g),sum(x['passed'] for x in g),[x['goal'] for x in g if not x['passed']],flush=True)
print(status,flush=True)
