"""Replay all identifier caller lengths with enough Eva loop unrolling for 23 bytes."""
import argparse,pathlib,json,sys,csv,collections,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--candidate',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();parent=args.candidate.resolve();d=args.out.resolve();d.mkdir();extra={pathlib.Path(__file__),parent/'entry.c',parent/'eva/command.json',parent/'combined/command.json',pathlib.Path('/opt/frama-c/share/frama-c/share/libc/string.c')}|set((parent/'view').rglob('*.[ch]'))|set(pathlib.Path('/opt/frama-c/share/frama-c/share/libc').rglob('*.h'));before=v.inputs(extra);v.write_json(d/'inputs-before.json',before)
try:
 for mode in ['eva','combined']:
  a=json.loads((parent/mode/'command.json').read_text());a=[x.replace(str(parent/'eva'),str(d/'eva')).replace(str(parent/'combined'),str(d/'combined')) for x in a];i=a.index('-then',a.index('-eva'));a[i:i]=['-eva-min-loop-unroll','24','-eva-slevel','100'];v.command_run(a,d/mode,timeout=180);rows=[x for x in csv.DictReader((d/mode/'properties.csv').open(),delimiter='\t') if x['function'] in ['mqttClientSetIdentifier','proofEvaGeneratedEntry']];v.write_json(d/mode/'properties.json',rows);print(mode,collections.Counter(x['status'] for x in rows),flush=True);print('From',[(x['status'],x['property']) for x in rows if x['property kind']=='from clause'],flush=True)
  if mode=='combined':
   g=json.loads((d/mode/'report.json').read_text());assert g;assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(d/mode/'command.log').read_text())==[str(len(g))];print('Goals',sum(x['passed'] for x in g),len(g),flush=True)
finally:
 after=v.inputs(extra);v.write_json(d/'inputs-after.json',after);assert before==after
