"""Fresh independent replay without the broad SMT strategy; retain every selected goal."""
import argparse,pathlib,json,shlex,sys,subprocess,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir()
for fn in ['lldpGetFirstTlv','lldpGetNextTlv']:
 d=w/fn;d.mkdir();src=run/'lldp__lldp_tlv.c'/fn/'command.txt';a=shlex.split(src.read_text());assert '-load' not in a;assert '-inline-calls' not in a;a[a.index('-wp-prover')+1]='alt-ergo,z3,cvc5';a[a.index('-wp-timeout')+1]='1';i=a.index('-wp-strategy');del a[i:i+2];a[a.index('-wp-report-json')+1]=str(d/'report.json');a[a.index('-wp-session')+1]=str(d/'session');extra={src,run/'run-inputs.json',run/'why3.conf',run/'lldp__lldp_tlv.c/config/net_config.h',pathlib.Path(__file__)};before=v.inputs(extra);v.write_json(d/'inputs-before.json',before);status={}
 try:v.command_run(a,d)
 except (RuntimeError,subprocess.TimeoutExpired) as e:status['error']=str(e)
 finally:
  after=v.inputs(extra);v.write_json(d/'inputs-after.json',after);assert before==after;status['inputs_unchanged']=True;v.write_json(d/'status.json',status)
 if (d/'report.json').exists():
  g=json.load((d/'report.json').open());assert g;assert re.findall(r'\[wp\] (\d+) goals? scheduled',(d/'command.log').read_text())==[str(len(g))];assert len({x['goal'] for x in g})==len(g);assert all(x['function']==fn for x in g);assert any('_assert_rte' in x['goal'] for x in g);v.write_json(d/'result.json',{'goals':g,'inputs_unchanged':True,'accepted':all(x['passed'] for x in g) and not status.get('error')});print(fn,len(g),sum(x['passed'] for x in g),flush=True)
 else:print(fn,status,flush=True)
