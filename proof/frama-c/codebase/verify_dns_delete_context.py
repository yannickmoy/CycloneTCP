"""Replay annotated DNS callers with actual helper RTE checks and a deliberately false final assertion."""
import argparse,pathlib,json,sys,shlex,csv,collections,re,subprocess
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();target=run/'dns__dns_cache.c/dnsDeleteEntry';profile=target.parent;original=r/'proof/frama-c/codebase/contexts/dns_delete_dnsDeleteEntry.c';entry=w/'entry.c';s=original.read_text();i=s.rfind('}');entry.write_text(s[:i]+' /*@ assert deliberately_false: e.refCount==17; */\n'+s[i:]);esrc=target/'eva/dnsDeleteEntry/command.txt';ev=shlex.split(esrc.read_text());ev=[str(entry) if x.endswith('/entry.c') else x for x in ev]
for flag in ['-rte-select','-rte-initialized']:ev[ev.index(flag)+1]='dnsDeleteEntry,udpUnregisterRxCallback'
ev[ev.index('-report-csv')+1]=str(w/'eva/properties.csv');ev[ev.index('-save')+1]=str(w/'eva/eva.sav');i=ev.index('-eva');ev[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns'];wsrc=target/'command.txt';a=shlex.split(wsrc.read_text());c=['-no-eva']+a[a.index('-wp'):];c.remove('-wp-rte');c[c.index('-wp-prover')+1]='alt-ergo,z3,cvc5';i=c.index('-wp-strategy');del c[i:i+2];c[c.index('-wp-script')+1]='init';c[c.index('-wp-fct')+1]='dnsDeleteEntry,udpUnregisterRxCallback,proofEvaGeneratedEntry';c[c.index('-wp-report-json')+1]=str(w/'combined/report.json');c[c.index('-wp-session')+1]=str(w/'combined/session');c+=['-then','-report','-report-csv',str(w/'combined/properties.csv')];extra={esrc,wsrc,original,entry,pathlib.Path(__file__),target/'interfaces/callee-contracts.c',run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);status={}
try:
 for mode,a in [('eva',ev),('combined',ev+['-then']+c)]:
  try:v.command_run(a,w/mode)
  except (RuntimeError,subprocess.TimeoutExpired) as e:status[mode]=str(e)
  if (w/mode/'properties.csv').exists():
   rs=[x for x in csv.DictReader((w/mode/'properties.csv').open(),delimiter='\t') if x['function'] in ['dnsDeleteEntry','udpUnregisterRxCallback','proofEvaGeneratedEntry']];v.write_json(w/mode/'result.json',{'checks':rs});print(mode,collections.Counter(x['status'] for x in rs),flush=True)
  if (w/mode/'report.json').exists():
   g=json.load((w/mode/'report.json').open());assert g;assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(w/mode/'command.log').read_text())==[str(len(g))];print('WP',sum(x['passed'] for x in g),len(g),flush=True)
   for x in g:
    if not x['passed']:print(x['goal'],flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);status['inputs_unchanged']=before==after;v.write_json(w/'status.json',status);assert before==after
