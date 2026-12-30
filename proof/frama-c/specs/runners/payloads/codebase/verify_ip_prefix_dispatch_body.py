"""Expand both actual prefix comparators to isolate modular return initialization."""
import argparse,pathlib,json,sys,shlex,subprocess,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();d=run/'core__ip.c/ipCompPrefix';src=d/'command.txt';a=shlex.split(src.read_text());a[a.index('-wp-report-json')+1]=str(out/'report.json');a[a.index('-wp-session')+1]=str(out/'session');a[a.index('-wp-strategy')+1]='Memory';i=a.index('-wp');a[i:i]=['-inline-calls','ipv4CompPrefix,ipv6CompPrefix','-inline-stmt-contracts'];a[a.index('-rte-initialized')+1]='ipCompPrefix,ipv4CompPrefix,ipv6CompPrefix';a+=['-then','-print','-ocode',str(out/'parsed.c')];extra={src,run/'run-inputs.json',run/'why3.conf',d.parent/'config/net_config.h',pathlib.Path(__file__)}|set((d/'interfaces').glob('*.c'));before=v.inputs(extra);v.write_json(out/'inputs-before.json',before);status={}
try:v.command_run(a,out)
except (RuntimeError,subprocess.TimeoutExpired) as exc:status['error']=str(exc)
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);status['inputs_unchanged']=before==after;v.write_json(out/'status.json',status)
assert before==after
if (out/'report.json').exists():
 g=json.load((out/'report.json').open());v.write_json(out/'result.json',{'goals':g,'scope':'Actual IPv4/IPv6 comparator bodies expanded; actual swapInt32 separately checked. Existing external memcmp specification. Typed union warnings remain.'});print('Expanded goals',len(g),'passed',sum(x['passed'] for x in g),'failed',[x['goal'] for x in g if not x['passed']],flush=True)
 if not g or not all(x['passed'] for x in g):raise SystemExit(1)
if status.get('error'):raise SystemExit(1)
