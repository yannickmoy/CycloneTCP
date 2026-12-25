"""Ordinary independent portfolio replay after the primary strategy wall timeout."""
import argparse,pathlib,json,sys,shlex,re,subprocess
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();d=run/'netbios__nbns_common.c/nbnsEncodeName';src=d/'command.txt';a=shlex.split(src.read_text());a[a.index('-wp-prover')+1]='alt-ergo,z3,cvc5';a[a.index('-wp-timeout')+1]='1';a[a.index('-wp-script')+1]='init';i=a.index('-wp-strategy');del a[i:i+2];a[a.index('-wp-report-json')+1]=str(w/'report.json');a[a.index('-wp-session')+1]=str(w/'session');a+=['-wp-print'];extra={src,run/'run-inputs.json',run/'why3.conf',d.parent/'config/net_config.h'}|set((d/'interfaces').glob('*.c'));before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);status={}
try:v.command_run(a,w)
except (RuntimeError,subprocess.TimeoutExpired) as e:status['error']=str(e)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);status['inputs_unchanged']=before==after;v.write_json(w/'status.json',status);assert before==after
if status.get('error'):raise RuntimeError(status['error'])
g=json.load((w/'report.json').open());assert g;assert re.findall(r'\[wp\] (\d+) goals? scheduled',(w/'command.log').read_text())==[str(len(g))];assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);print(len(g),sum(x['passed'] for x in g));v.write_json(w/'result.json',{'goals':g})
if not all(x['passed'] for x in g):raise SystemExit(1)
