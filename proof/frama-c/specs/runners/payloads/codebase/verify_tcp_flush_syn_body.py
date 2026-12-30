"""Check actual heap-release bodies for the scoped SYN flush, preserving allocation-model limitations."""
import argparse,pathlib,json,sys,re,csv,collections,subprocess
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--proof-run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();proof=args.proof_run.resolve();w=args.out.resolve();w.mkdir();fn='tcpFlushSynQueue';view=w/'view';view.mkdir()
for file in ['net_mem.c','net_mem.h']:
 old=(r/'core'/file).read_text();i=old.index('void memPoolFree(');start=old.rfind('/*@',0,i);end=old.index('*/',start)+2;assert not old[end:i].strip();s=old[:start]+old[end:];assert v.verify.tokens(old)==v.verify.tokens(s)
 if file.endswith('.c'):s=s.replace('#include "core/net_mem.h"',f'#include "{view/"net_mem.h"}"')
 (view/file).write_text(s)
base=json.load((proof/'independent/command.json').open());original_eva=json.load((proof/'eva/command.json').open())
extra={pathlib.Path(__file__),proof/'entry.c',proof/'independent/command.json',proof/'eva/command.json'}|set(view.glob('*.[ch]'))|set((proof/'view').glob('*.[ch]'));before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);status={}
def redirected(a):return [str(view/'net_mem.c') if x==str(r/'core/net_mem.c') else x+' -include '+str(view/'net_mem.h') if x.startswith('-cpp-extra-args=') else x for x in a]
try:
 a=list(base)
 for flag in ['-wp-fct','-rte-initialized']:a[a.index(flag)+1]='memPoolFree'
 a[a.index('-then'):a.index('-then')]=['-inline-calls','osFreeMem'];a[a.index('-wp-report-json')+1]=str(w/'helper/report.json');a[a.index('-wp-session')+1]=str(w/'helper/session')
 caller=redirected(base);caller[caller.index('-then'):caller.index('-then')]=['-inline-calls','memPoolFree,osFreeMem'];caller[caller.index('-wp-report-json')+1]=str(w/'independent/report.json');caller[caller.index('-wp-session')+1]=str(w/'independent/session')
 ev=redirected(original_eva);ev[ev.index('-main'):ev.index('-main')]=['-inline-calls','memPoolFree,osFreeMem'];ev[ev.index('-report-csv')+1]=str(w/'eva/properties.csv');ev[ev.index('-save')+1]=str(w/'eva/eva.sav')
 c=['-no-eva','-lib-entry']+caller[caller.index('-wp'):];c.remove('-wp-rte');c.remove('-wp-print');c[c.index('-wp-fct')+1]=fn+',proofEvaGeneratedEntry';c[c.index('-wp-report-json')+1]=str(w/'combined/report.json');c[c.index('-wp-session')+1]=str(w/'combined/session');c+=['-then','-report','-report-csv',str(w/'combined/properties.csv')]
 for mode,cmd in [('eva',ev),('helper',a),('independent',caller),('combined',ev+['-then']+c)]:
  try:v.command_run(cmd,w/mode)
  except (RuntimeError,subprocess.TimeoutExpired) as e:status[mode]=str(e)
  if (w/mode/'properties.csv').exists():
   rs=[x for x in csv.DictReader((w/mode/'properties.csv').open(),delimiter='\t') if x['function'] in [fn,'memPoolFree','osFreeMem','proofEvaGeneratedEntry']];v.write_json(w/mode/'properties.json',rs);print(mode,collections.Counter(x['status'] for x in rs),flush=True)
  if (w/mode/'report.json').exists():
   g=json.load((w/mode/'report.json').open());assert g;assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(w/mode/'command.log').read_text())==[str(len(g))];print(mode,sum(x['passed'] for x in g),len(g),flush=True)
   for x in g:
    if not x['passed']:print(x['goal'],flush=True)
 parse=caller[:caller.index('-then')]+['-print','-ocode',str(w/'parsed.c')];v.command_run(parse,w,'parse')
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);status['inputs_unchanged']=before==after;v.write_json(w/'status.json',status);assert before==after
