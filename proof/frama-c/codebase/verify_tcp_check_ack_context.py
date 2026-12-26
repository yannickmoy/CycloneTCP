"""Target-only ACK caller replay and keepalive partitions at an explicit zero SND.UNA anchor."""
import argparse,pathlib,json,sys,re,csv,collections,subprocess
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--proof-run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();proof=args.proof_run.resolve();w=args.out.resolve();w.mkdir();fn='tcpCheckAck'
for mode in ['target-only','disabled','negative','positive']:
 d=w/mode;d.mkdir();(d/'eva').mkdir();(d/'combined').mkdir();entry=d/'entry.c';s=(proof/'entry.c').read_text()
 if mode!='target-only':
  old='socket.keepAliveEnabled=Frama_C_interval(INT32_MIN,INT32_MAX);socket.sndUna=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);';new='socket.keepAliveEnabled='+('0' if mode=='disabled' else 'Frama_C_interval(INT32_MIN,-1)' if mode=='negative' else 'Frama_C_interval(1,INT32_MAX)')+';socket.sndUna=0;';assert old in s;s=s.replace(old,new)
 entry.write_text(s);src=proof/'combined/command.json';a=json.load(src.open());a=[str(entry) if x==str(proof/'entry.c') else x.replace(str(proof/'eva'),str(d/'eva')).replace(str(proof/'combined'),str(d/'combined')) for x in a];a[a.index('-wp-fct')+1]=fn;extra={pathlib.Path(__file__),entry,src,proof/'entry.c'}|set((proof/'view').glob('*.[ch]'));before=v.inputs(extra);v.write_json(d/'inputs-before.json',before);status={}
 try:
  try:v.command_run(a,d)
  except (RuntimeError,subprocess.TimeoutExpired) as e:status['failure']=str(e)
  if (d/'combined/report.json').exists():
   g=json.load((d/'combined/report.json').open());assert g;assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(d/'command.log').read_text())==[str(len(g))];rs=[x for x in csv.DictReader((d/'combined/properties.csv').open(),delimiter='\t') if x['function'] in [fn,'proofEvaGeneratedEntry']];v.write_json(d/'result.json',{'goals':g,'checks':rs});print(mode,sum(x['passed'] for x in g),len(g),collections.Counter(x['status'] for x in rs),flush=True)
 finally:
  after=v.inputs(extra);v.write_json(d/'inputs-after.json',after);status['inputs_unchanged']=before==after;v.write_json(d/'status.json',status);assert before==after
