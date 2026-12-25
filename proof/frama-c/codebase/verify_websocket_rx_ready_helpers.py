"""Verify actual SDK TLS buffer-readiness helper body in the WebSocket profile."""
import argparse,pathlib,json,sys,shlex,subprocess
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'web_socket__web_socket.c';target=profile/'webSocketIsRxReady';src=target/'command.txt';a=shlex.split(src.read_text());names=['tlsIsRxReady'];assert any(pathlib.Path(x).resolve()==(r.parent/'CycloneSSL/tls/tls.c').resolve() for x in a if x.endswith('.c'))
for flag in ['-wp-fct','-rte-initialized']:a[a.index(flag)+1]=','.join(names)
a[a.index('-wp-report-json')+1]=str(out/'report.json');a[a.index('-wp-session')+1]=str(out/'session');a+=['-then','-print','-ocode',str(out/'parsed.c')];extra={src,run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h',pathlib.Path(__file__).resolve()}|set((target/'interfaces').glob('*.c'));before=v.inputs(extra);v.write_json(out/'inputs-before.json',before);status={}
try:v.command_run(a,out)
except (RuntimeError,subprocess.TimeoutExpired) as exc:status['error']=str(exc)
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);status['inputs_unchanged']=before==after;v.write_json(out/'status.json',status)
assert before==after and not status.get('error');g=json.load((out/'report.json').open());assert g and all(x['passed'] for x in g) and {x['function'] for x in g}==set(names);print(len(g),'actual SDK buffer-readiness helper goals pass.')
