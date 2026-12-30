"""Recheck actual IPv4/IPv6 comparator and endian bodies in the dispatcher profile."""
import argparse,pathlib,json,sys,shlex,subprocess,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();d=run/'core__ip.c/ipCompPrefix';src=d/'command.txt';a=shlex.split(src.read_text());extra={src,run/'run-inputs.json',run/'why3.conf',d.parent/'config/net_config.h'}|set((d/'interfaces').glob('*.c'));before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
if '-inline-calls' in a:
 i=a.index('-inline-calls');del a[i:i+2];a.remove('-inline-stmt-contracts')
for flag in ['-wp-fct','-rte-initialized']:a[a.index(flag)+1]='ipv4CompPrefix,ipv6CompPrefix,swapInt32'
for flag,name in [('-wp-report-json','report.json'),('-wp-session','session')]:a[a.index(flag)+1]=str(out/name)
a+=['-then','-print','-ocode',str(out/'parsed.c')];status={}
try:v.command_run(a,out)
except (RuntimeError,subprocess.TimeoutExpired) as exc:status['error']=str(exc)
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);status['inputs_unchanged']=before==after;v.write_json(out/'status.json',status)
assert before==after
if (out/'report.json').exists():
 g=json.load((out/'report.json').open());v.write_json(out/'result.json',{'goals':g,'scope':'Actual IPv4/IPv6 comparator and swapInt32 bodies, Typed. Existing external memcmp specification remains an assumption. No-direct-RTE swapInt32 exception: unsigned masks and fixed in-range shifts only.'});print('Callee goals',len(g),'passed',sum(x['passed'] for x in g),dict(collections.Counter(x['function'] for x in g)),flush=True)
 if not g or not all(x['passed'] for x in g):raise SystemExit(1)
if status.get('error'):raise SystemExit(1)
