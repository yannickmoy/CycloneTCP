"""Replay a multicast caller with a separate call site for each source count."""
import argparse,pathlib,json,sys,subprocess,re,csv,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--proof-run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();proof=args.proof_run.resolve();w=args.out.resolve();w.mkdir();entry=w/'entry.c';body=(proof/'entry.c').read_text();i=body.index('group.numSources=(uint_t)Frama_C_interval(0,4);');j=body.index(' match=socketFindMulticastGroupEntry',i);part=''
for n in range(5):part+='group.numSources='+str(n)+';found=socketFindMulticastSrcAddr(&group,&query);\n /*@ assert bounds_'+str(n)+': -1<=found<'+str(n)+'; */\n'
body=body[:i]+part+body[j:];entry.write_text(body);extra={pathlib.Path(__file__),entry,proof/'entry.c',proof/'combined/command.json',proof/'eva/command.json'}|set((proof/'view').rglob('*.[ch]'));before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);status={}
try:
 for mode in ['eva','combined']:
  d=w/mode;d.mkdir();(w/'eva').mkdir(exist_ok=True);a=json.load((proof/mode/'command.json').open());replacements={str(proof/'entry.c'):str(entry),str(proof/'eva/properties.csv'):str(w/'eva/properties.csv'),str(proof/'eva/eva.sav'):str(w/'eva/eva.sav'),str(proof/'combined/properties.csv'):str(w/'combined/properties.csv'),str(proof/'combined/report.json'):str(w/'combined/report.json'),str(proof/'combined/session'):str(w/'combined/session')};a=[replacements.get(x,x) for x in a]
  try:v.command_run(a,d)
  except (RuntimeError,subprocess.TimeoutExpired) as e:status[mode]=str(e)
  if (d/'properties.csv').exists():
   rs=[x for x in csv.DictReader((d/'properties.csv').open(),delimiter='\t') if x['function'] in ['socketFindMulticastGroupEntry','socketFindMulticastSrcAddr','ipCompAddr','proofEvaGeneratedEntry']];v.write_json(d/'properties.json',rs);print(mode,collections.Counter(x['status'] for x in rs),flush=True)
  if (d/'report.json').exists():
   g=json.load((d/'report.json').open());assert g;assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(d/'command.log').read_text())==[str(len(g))];print(mode,sum(x['passed'] for x in g),len(g),flush=True);print([x['goal'] for x in g if not x['passed']],flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);status['inputs_unchanged']=before==after;v.write_json(w/'status.json',status);assert before==after
