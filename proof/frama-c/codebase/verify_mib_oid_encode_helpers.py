"""Replay the shared actual OID helper; retain unresolved obligations and exact profile coverage."""
import argparse,pathlib,json,sys,shlex,subprocess,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();d=w/'shared';d.mkdir();commands=[];extra={run/'run-inputs.json',run/'why3.conf',pathlib.Path(__file__)}
for t in json.load((b/'mib-oid-encode-contexts.json').open()):
 profile=run/t['file'].replace('/','__');target=profile/t['fn'];src=target/'command.txt';a=shlex.split(src.read_text());extra|={src,profile/'config/net_config.h'}|set((target/'interfaces').glob('*.c'))
 for flag in ['-wp-fct','-rte-initialized']:a[a.index(flag)+1]='oidEncodeSubIdentifier'
 a[a.index('-wp-report-json')+1]=str(d/'report.json');a[a.index('-wp-session')+1]=str(d/'session');a[a.index('-wp-prover')+1]='tip,alt-ergo,z3,cvc5';a[a.index('-wp-strategy')+1]='OidArithmeticSMT';a[a.index('-wp-script')+1]='init';a+=['-wp-no-simplify-land-mask'];a[a.index('-wp-timeout')+1]='2';commands.append({'function':t['fn'],'source':str(src),'sha256':v.digest(src),'command':a})
assert all(x['command']==commands[0]['command'] for x in commands),'Shared helper profiles differ; require separate replay'
v.write_json(w/'coverage.json',commands);before=v.inputs(extra);v.write_json(d/'inputs-before.json',before);status={}
try:v.command_run(commands[0]['command'],d)
except (RuntimeError,subprocess.TimeoutExpired) as e:status['error']=str(e)
finally:
 after=v.inputs(extra);v.write_json(d/'inputs-after.json',after);status['inputs_unchanged']=before==after;v.write_json(d/'status.json',status)
assert before==after
if status.get('error'):raise RuntimeError(status['error'])
g=json.load((d/'report.json').open());assert g;assert re.findall(r'\[wp\] (\d+) goals? scheduled',(d/'command.log').read_text())==[str(len(g))];assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert all(x['function']=='oidEncodeSubIdentifier' for x in g);assert any('_assert_rte' in x['goal'] for x in g);v.write_json(d/'result.json',{'goals':g,'profile_coverage':[x['function'] for x in commands]});print('oidEncodeSubIdentifier',len(g),sum(x['passed'] for x in g),flush=True)
if not all(x['passed'] for x in g):raise SystemExit(1)
