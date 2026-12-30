"""Target-only and exhaustive four-bit-offset rejection callers for TCP option insertion."""
import argparse,pathlib,json,sys,re,csv,collections,subprocess
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--proof-run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();proof=args.proof_run.resolve();w=args.out.resolve();w.mkdir();fn='tcpAddOption'
for mode in ['target-only','partitioned']:
 d=w/mode;d.mkdir();(d/'eva').mkdir();(d/'combined').mkdir();entry=d/'entry.c';s=(proof/'entry.c').read_text()
 if mode=='partitioned':
  s=s[:s.index('void proofEvaGeneratedEntry')]+'''void proofEvaGeneratedEntry(void) {
 error_t e=tcpAddOption(NULL,255,NULL,(uint8_t)Frama_C_interval(254,255));
 /*@ assert length_rejected: e==ERROR_FAILURE; */
'''
  for offset in range(16):
   minimum=59-4*offset
   s+=' { TcpHeader header;header.dataOffset='+str(offset)+';\n e=tcpAddOption(&header,(uint8_t)Frama_C_interval(0,255),NULL,(uint8_t)Frama_C_interval('+str(max(0,minimum))+',253));\n /*@ assert rejected_'+str(offset)+': e==ERROR_FAILURE; */\n /*@ assert unchanged_'+str(offset)+': header.dataOffset=='+str(offset)+r'; */'+'\n /*@ assert unread_'+str(offset)+r': !\initialized(&header.seqNum); */'+'\n }\n'
  s+=r' /*@ assert deliberately_false: \false; */'+'\n}\n'
 entry.write_text(s);src=proof/'combined/command.json';a=json.load(src.open());a=[str(entry) if x==str(proof/'entry.c') else x.replace(str(proof/'eva'),str(d/'eva')).replace(str(proof/'combined'),str(d/'combined')) for x in a];a[a.index('-wp-fct')+1]=fn;extra={pathlib.Path(__file__),entry,src,proof/'entry.c'}|set((proof/'view').glob('*.[ch]'));before=v.inputs(extra);v.write_json(d/'inputs-before.json',before);status={}
 try:
  try:v.command_run(a,d)
  except (RuntimeError,subprocess.TimeoutExpired) as e:status['failure']=str(e)
  if (d/'combined/report.json').exists():
   g=json.load((d/'combined/report.json').open());assert g;assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(d/'command.log').read_text())==[str(len(g))];rs=[x for x in csv.DictReader((d/'combined/properties.csv').open(),delimiter='\t') if x['function'] in [fn,'proofEvaGeneratedEntry']];v.write_json(d/'result.json',{'goals':g,'checks':rs});print(mode,sum(x['passed'] for x in g),len(g),collections.Counter(x['status'] for x in rs),flush=True)
 finally:
  after=v.inputs(extra);v.write_json(d/'inputs-after.json',after);status['inputs_unchanged']=before==after;v.write_json(d/'status.json',status);assert before==after
