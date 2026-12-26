"""Partitioned caller diagnostics for TCP RTT dependency clauses, preserving the source contract."""
import argparse,pathlib,json,sys,subprocess,csv,collections,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--proof-run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();proof=args.proof_run.resolve();w=args.out.resolve();w.mkdir();fn='tcpComputeRto';profile=run/'core__net.c'
for mode in ['idle','pending','update','busy_positive','busy_negative']:
 d=w/mode;d.mkdir();(d/'eva').mkdir();(d/'combined').mkdir();entry=d/'entry.c';body='Socket s;bool_t result;\n'
 if mode=='idle':body+='s.rttBusy=0;\n'
 elif mode=='pending':body+='s.rttBusy=-17;s.sndUna=0;s.rttSeqNum=0;\n'
 else:
  body+='s.rttBusy=1;s.sndUna=1;s.rttSeqNum=0;\n'
  if mode.startswith('busy_'):body+='s.sndUna=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);s.rttSeqNum=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);\n'
  if mode=='busy_positive':body+='s.rttBusy=Frama_C_interval(1,INT32_MAX);\n'
  if mode=='busy_negative':body+='s.rttBusy=Frama_C_interval(INT32_MIN,-1);\n'
  for field in ['rttStartTime','srtt','rttvar']:body+=f's.{field}=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);\n'
  body+='systemTicks=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);\n'
 body+='result=tcpComputeRto(&s);\n'
 if mode in ['idle','pending']:body+=r'/*@ assert inactive: result==FALSE && !\initialized(&s.rto); */'+'\n'
 elif mode=='update':body+=r'/*@ assert active: result==TRUE && s.rttBusy==FALSE && TCP_MIN_RTO<=s.rto<=TCP_MAX_RTO; */'+'\n'
 else:body+=r'/*@ assert guarded: result==FALSE || (s.rttBusy==FALSE && TCP_MIN_RTO<=s.rto<=TCP_MAX_RTO); */'+'\n'
 body+=r'/*@ assert deliberately_false: result==17; */'+'\n';entry.write_text(f'#include "{proof/"view/tcp_misc.c"}"\n#include <__fc_builtin.h>\n#include <stdint.h>\nvoid proofEvaGeneratedEntry(void) {{\n'+body+'}\n')
 src=proof/'combined/command.json';a=json.load(src.open());a=[str(entry) if x==str(proof/'entry.c') else x for x in a];a=[x.replace(str(proof/'eva'),str(d/'eva')).replace(str(proof/'combined'),str(d/'combined')) for x in a];extra={src,proof/'entry.c',entry,pathlib.Path(__file__),run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h'}|set((proof/'view').glob('*.[ch]'));before=v.inputs(extra);v.write_json(d/'inputs-before.json',before);status={}
 try:v.command_run(a,d)
 except (RuntimeError,subprocess.TimeoutExpired) as e:status['error']=str(e)
 finally:
  after=v.inputs(extra);v.write_json(d/'inputs-after.json',after);status['inputs_unchanged']=before==after;v.write_json(d/'status.json',status);assert before==after
 if (d/'combined/report.json').exists():
  g=json.load((d/'combined/report.json').open());assert g;assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(d/'command.log').read_text())==[str(len(g))];rs=[x for x in csv.DictReader((d/'combined/properties.csv').open(),delimiter='\t') if x['function'] in [fn,'proofEvaGeneratedEntry']];v.write_json(d/'result.json',{'goals':g,'checks':rs});print(mode,sum(x['passed'] for x in g),len(g),collections.Counter(x['status'] for x in rs),flush=True)
  for x in rs:
   if x['property kind']=='from clause':print(x['status'],x['property'][:55],flush=True)
