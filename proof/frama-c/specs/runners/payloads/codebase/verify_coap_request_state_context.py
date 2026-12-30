"""Expose caller-local initialization before the full-range nonterminal transition."""
import argparse,pathlib,json,sys,csv,collections,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--proof-run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();proof=args.proof_run.resolve();w=args.out.resolve();w.mkdir();entry=w/'entry.c';s=(proof/'entry.c').read_text();old='/*@ assert other_range: 10<=next && next<=UINT32_MAX; */';assert old in s;s=s.replace(old,old+r'\n /*@ assert other_unwritten_before: !\initialized(&another.param); */'.replace(r'\n','\n'));entry.write_text(s);extra={entry,pathlib.Path(__file__),proof/'entry.c',proof/'eva/command.json',proof/'combined/command.json'}|set((proof/'view').rglob('*.[ch]'));before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 for mode in ['eva','combined']:
  a=json.load((proof/mode/'command.json').open());a=[str(entry) if x==str(proof/'entry.c') else x for x in a]
  for i in range(len(a)-1):
   if a[i] in ['-report-csv','-save','-wp-report-json','-wp-session']:a[i+1]=a[i+1].replace(str(proof),str(w))
  (w/'eva').mkdir(exist_ok=True);v.command_run(a,w/mode)
  xs=[x for x in csv.DictReader((w/mode/'properties.csv').open(),delimiter='\t') if x['function'] in ['coapClientChangeRequestState','osSetEvent','osAcquireMutex','osReleaseMutex','proofEvaGeneratedEntry']];v.write_json(w/mode/'properties.json',xs);print(mode,collections.Counter(x['status'] for x in xs),flush=True)
  if mode=='combined':
   g=json.load((w/mode/'report.json').open());assert g;assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(w/mode/'command.log').read_text())==[str(len(g))];print(sum(x['passed'] for x in g),len(g),[x['goal'] for x in g if not x['passed']],flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
