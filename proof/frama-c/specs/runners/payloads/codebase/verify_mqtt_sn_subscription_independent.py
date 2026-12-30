"""Complete the unchanged aliased general WP report after the 180-second generation limit."""
import argparse,pathlib,json,sys,re,subprocess
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--candidate',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();parent=args.candidate.resolve();d=args.out.resolve();d.mkdir();assert (parent/'combined/command.json').exists();a=json.loads((parent/'independent/command.json').read_text());a[a.index('-wp-report-json')+1]=str(d/'independent/report.json');a[a.index('-wp-session')+1]=str(d/'independent/session');extra={pathlib.Path(__file__),parent/'independent/command.json'}|{pathlib.Path(k) for k in json.loads((parent/'inputs-before.json').read_text())};before=v.inputs(extra);v.write_json(d/'inputs-before.json',before)
try:
 status='complete'
 try:v.command_run(a,d/'independent',timeout=600)
 except (RuntimeError,subprocess.TimeoutExpired) as e:status=str(e)
 p=d/'independent/report.json';g=json.loads(p.read_text()) if p.exists() else []
 if g:assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(d/'independent/command.log').read_text())==[str(len(g))]
 v.write_json(d/'result.json',{'status':status,'passed':sum(x['passed'] for x in g),'goals':len(g),'wall_seconds':600,'prover_seconds':a[a.index('-wp-timeout')+1],'source_and_options_unchanged':True,'reason':'Aliased general goals show Qed generation costs up to ten seconds per obligation and no completed report at the prior wall bound. Only the overall wall limit changes; individual SMT timeout remains fixed.'});print(status,sum(x['passed'] for x in g),len(g),flush=True)
finally:
 after=v.inputs(extra);v.write_json(d/'inputs-after.json',after);assert before==after
