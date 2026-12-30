"""Check full-width and inactive TCP established-count callers against actual bodies."""
import argparse,pathlib,json,sys,subprocess,csv,collections,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--proof-run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();proof=args.proof_run.resolve();run=args.run.resolve();w=args.out.resolve();w.mkdir()
for fn in ['tcpMibGetTcpCurrEstab','mib2GetTcpCurrEstab']:
 for mode in ['general','inactive','stream']:
  d=w/(fn+'-'+mode);d.mkdir();(d/'eva').mkdir();entry=d/'entry.c';body='NetContext ctx;MibVariant value;netDefaultContext=&ctx;unsigned i;\n'
  if mode=='general':
   body+='\n'.join('ctx.socketTable['+str(k)+'].type=(uint_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);ctx.socketTable['+str(k)+'].state=(TcpState)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);ctx.socketTable['+str(k)+'].localIpAddr.length=(size_t)Frama_C_unsigned_long_long_interval(0,UINT64_MAX);ctx.socketTable['+str(k)+'].remoteIpAddr.length=(size_t)Frama_C_unsigned_long_long_interval(0,UINT64_MAX);' for k in range(16))+'\n'
  elif mode=='inactive':body+='\n'.join('ctx.socketTable['+str(k)+'].type=SOCKET_TYPE_UNUSED;' for k in range(16))+'\n'
  else:body+='\n'.join('ctx.socketTable['+str(k)+'].type=SOCKET_TYPE_STREAM;ctx.socketTable['+str(k)+'].state=(TcpState)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);ctx.socketTable['+str(k)+'].localIpAddr.length=4;ctx.socketTable['+str(k)+'].remoteIpAddr.length=4;' for k in range(16))+'\n'
  body+='error_t error='+fn+'(NULL,NULL,SIZE_MAX,&value,NULL);\n'+r'/*@ assert success: error==NO_ERROR; */'+'\n'+r'/*@ assert bounded: value.gauge32<=SOCKET_MAX_COUNT; */'+'\n'+r'/*@ assert initialized: \initialized(&value.gauge32); */'+'\n'
  if mode=='inactive':body+=r'/*@ assert zero: value.gauge32==0; */'+'\n'+r'/*@ assert unused: !\initialized(&ctx.socketTable[0].state); */'+'\n'
  body+=r'/*@ assert deliberately_false: \false; */'+'\n';entry.write_text('#include "'+str(proof/fn/'unit.c')+'"\n#include <__fc_builtin.h>\n#include <stdint.h>\n_Static_assert(SOCKET_MAX_COUNT==16,"Pinned caller enumeration");\nvoid proofEvaGeneratedEntry(void) {\n'+body+'}\n')
  src=proof/fn/'eva/command.json';ev=json.load(src.open());ev=[str(entry) if x==str(proof/fn/'entry.c') else x.replace(str(proof/fn/'eva'),str(d/'eva')) for x in ev];a=json.load((proof/fn/'command.json').open());c=['-no-eva']+a[a.index('-wp'):];c.remove('-wp-rte');c.remove('-wp-print');c[c.index('-wp-fct')+1]=fn+',proofEvaGeneratedEntry';c[c.index('-wp-report-json')+1]=str(d/'report.json');c[c.index('-wp-session')+1]=str(d/'session');c+=['-then','-report','-report-csv',str(d/'properties.csv')];a=ev+['-then']+c;extra={src,proof/fn/'command.json',proof/fn/'unit.c',entry,pathlib.Path(__file__),proof/'config/net_config.h',run/'run-inputs.json',run/'why3.conf'}|set((proof/fn/'view').glob('*.[ch]'));before=v.inputs(extra);v.write_json(d/'inputs-before.json',before);status={}
  try:v.command_run(a,d)
  except (RuntimeError,subprocess.TimeoutExpired) as e:status['error']=str(e)
  finally:
   after=v.inputs(extra);v.write_json(d/'inputs-after.json',after);status['inputs_unchanged']=before==after;v.write_json(d/'status.json',status);assert before==after
  if (d/'report.json').exists():
   g=json.load((d/'report.json').open());assert g;assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(d/'command.log').read_text())==[str(len(g))];rs=[x for x in csv.DictReader((d/'properties.csv').open(),delimiter='\t') if x['function'] in [fn,'proofEvaGeneratedEntry']];v.write_json(d/'result.json',{'goals':g,'checks':rs});print(fn,mode,sum(x['passed'] for x in g),len(g),collections.Counter(x['status'] for x in rs),flush=True)
   for x in g:
    if not x['passed']:print(x['goal'],flush=True)
  else:print(fn,mode,status,flush=True)
