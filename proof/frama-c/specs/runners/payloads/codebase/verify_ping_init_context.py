"""Extend ping initialization callers with an output/default-storage alias, retaining all original callers."""
import argparse,pathlib,json,sys,csv,collections,re,subprocess
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--proof-run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();proof=args.proof_run.resolve();w=args.out.resolve();w.mkdir();original_entry=proof/'entry.c';entry=w/'entry.c';s=original_entry.read_text();needle=' /*@ assert deliberately_false: output.timeout==17; */';insert=r''' union {NetContext net;PingContext ping;} reuse;
 netDefaultContext=&reuse.net;pingInit(&reuse.ping);
 /*@ assert overlapping_default: reuse.ping.netContext==&reuse.net && reuse.ping.timeout==PING_DEFAULT_TIMEOUT; */
 /*@ assert alias_reset: reuse.ping.interface==\null && reuse.ping.socket==\null && reuse.ping.identifier==0 && reuse.ping.timestamp==0; */
''';assert s.count(needle)==1;entry.write_text(s.replace(needle,insert+needle));esrc=proof/'eva/command.json';ev=json.load(esrc.open());ev=[str(entry) if x==str(original_entry) else x for x in ev];ev[ev.index('-report-csv')+1]=str(w/'eva/properties.csv');ev[ev.index('-save')+1]=str(w/'eva/eva.sav');wsrc=proof/'independent/command.json';a=json.load(wsrc.open());c=['-no-eva']+a[a.index('-wp'):];c.remove('-wp-rte');c.remove('-wp-print');c[c.index('-wp-fct')+1]='pingInit,proofEvaGeneratedEntry';c[c.index('-wp-report-json')+1]=str(w/'combined/report.json');c[c.index('-wp-session')+1]=str(w/'combined/session');c+=['-then','-report','-report-csv',str(w/'combined/properties.csv')];extra={esrc,wsrc,original_entry,entry,proof/'unit.c',pathlib.Path(__file__),run/'why3.conf',run/'run-inputs.json',run/'core__net.c/config/net_config.h'}|set((proof/'view').glob('*.[ch]'));before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);status={}
try:
 for mode,a in [('eva',ev),('combined',ev+['-then']+c)]:
  try:v.command_run(a,w/mode)
  except (RuntimeError,subprocess.TimeoutExpired) as e:status[mode]=str(e)
  if (w/mode/'properties.csv').exists():
   rs=[x for x in csv.DictReader((w/mode/'properties.csv').open(),delimiter='\t') if x['function'] in ['pingInit','netGetDefaultContext','proofEvaGeneratedEntry']];v.write_json(w/mode/'result.json',{'checks':rs});print(mode,collections.Counter(x['status'] for x in rs),flush=True)
  if (w/mode/'report.json').exists():
   g=json.load((w/mode/'report.json').open());assert g;assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(w/mode/'command.log').read_text())==[str(len(g))];print('WP',sum(x['passed'] for x in g),len(g),flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);status['inputs_unchanged']=before==after;v.write_json(w/'status.json',status);assert before==after
