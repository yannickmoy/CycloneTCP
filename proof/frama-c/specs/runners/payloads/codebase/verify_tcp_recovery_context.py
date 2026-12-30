"""Target-only recovery caller replay after the full caller's flexible-array translation failure."""
import argparse,pathlib,json,sys,re,csv,collections,subprocess,shutil
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--proof-run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();proof=args.proof_run.resolve();w=args.out.resolve();w.mkdir();fn=json.load((proof/'independent/report.json').open())[0]['function'];entry=w/'entry.c';shutil.copyfile(proof/'entry.c',entry);a=json.load((proof/'combined/command.json').open());a=[str(entry) if x==str(proof/'entry.c') else x for x in a];a=[x.replace(str(proof/'eva'),str(w/'eva')).replace(str(proof/'combined'),str(w/'combined')) for x in a];a[a.index('-wp-fct')+1]=fn;(w/'eva').mkdir();(w/'combined').mkdir();extra={pathlib.Path(__file__),entry,proof/'combined/command.json',proof/'independent/report.json'}|set((proof/'view').glob('*.[ch]'));before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 status={}
 try:v.command_run(a,w)
 except (RuntimeError,subprocess.TimeoutExpired) as e:status['failure']=str(e)
 if (w/'combined/report.json').exists():
  g=json.load((w/'combined/report.json').open());assert g;assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(w/'command.log').read_text())==[str(len(g))];rs=[x for x in csv.DictReader((w/'combined/properties.csv').open(),delimiter='\t') if x['function'] in [fn,'tcpRetransmitSegment','proofEvaGeneratedEntry']];status.update(goals=g,checks=rs);print(fn,sum(x['passed'] for x in g),len(g),collections.Counter(x['status'] for x in rs),flush=True)
 v.write_json(w/'result.json',status)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
