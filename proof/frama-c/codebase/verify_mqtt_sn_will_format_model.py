"""Fresh independent and combined replays with one explicit memory-model change."""
import argparse,pathlib,json,sys,re,subprocess,csv,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--candidate',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--model',choices=['Typed+raw','Region'],required=True);args=p.parse_args();parent=args.candidate.resolve();w=args.out.resolve();w.mkdir();extra={pathlib.Path(k) for k in json.loads((parent/'inputs-before.json').read_text())}|{pathlib.Path(__file__)};jobs=[]
for mode in ['independent','combined']:
 src=parent/mode/'command.json';cmd=json.loads(src.read_text());cmd[cmd.index('-wp-model')+1]=args.model;cmd[cmd.index('-wp-report-json')+1]=str(w/mode/'report.json');cmd[cmd.index('-wp-session')+1]=str(w/mode/'session')
 if mode=='combined':
  for flag in ['-report-csv','-save']:
   for i,x in enumerate(cmd):
    if x==flag:cmd[i+1]=cmd[i+1].replace(str(parent),str(w))
  (w/'eva').mkdir()
 jobs.append((mode,cmd));extra.add(src)
before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);status={'model':args.model,'target_and_callers_unchanged':True}
try:
 for mode,cmd in jobs:
  try:v.command_run(cmd,w/mode,timeout=180)
  except (RuntimeError,subprocess.TimeoutExpired) as e:status[mode]=str(e)
  if (w/mode/'properties.csv').exists():
   rows=list(csv.DictReader((w/mode/'properties.csv').open(),delimiter='\t'));rows=[x for x in rows if x['function'] in ['mqttSnFormatHeader','mqttSnFormatWillMsg','mqttSnFormatWillMsgUpd','proofEvaGeneratedEntry']];v.write_json(w/mode/'properties.json',rows)
  if (w/mode/'report.json').exists():
   g=json.loads((w/mode/'report.json').read_text());assert g;assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(w/mode/'command.log').read_text())==[str(len(g))];print(mode,sum(x['passed'] for x in g),len(g),flush=True)
   for x in g:
    if not x['passed']:print(x['goal'],flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);status['inputs_unchanged']=before==after;v.write_json(w/'status.json',status);assert before==after
