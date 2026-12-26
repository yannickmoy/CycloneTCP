"""Partitioned FTP passive-port callers, keeping full boundary and signed-running domains."""
import argparse,pathlib,json,sys,subprocess,csv,collections,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--proof-run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();proof=args.proof_run.resolve();w=args.out.resolve();w.mkdir();fn='ftpServerGetPassivePort';profile=run/'ftp__ftp_server_commands.c'
for mode in ['sequential','equal','inverted','below','above']:
 d=w/mode;d.mkdir();(d/'eva').mkdir();(d/'combined').mkdir();entry=d/'entry.c';body='FtpServerContext c;uint16_t result;\n'
 if mode=='sequential':body+='c.passivePortMin=0;c.passivePortMax=UINT16_MAX;c.passivePort=(uint16_t)Frama_C_interval(0,UINT16_MAX);uint16_t oldport=c.passivePort;\n'
 else:
  body+='NetContext ctx;ctx.running=Frama_C_interval(INT32_MIN,INT32_MAX);c.netContext=&ctx;\n'
  if mode=='equal':body+='c.passivePortMin=(uint16_t)Frama_C_interval(0,UINT16_MAX);c.passivePortMax=c.passivePortMin;c.passivePort=(uint16_t)Frama_C_interval(0,UINT16_MAX);\n'
  elif mode=='inverted':body+='c.passivePortMin=(uint16_t)Frama_C_interval(1,UINT16_MAX);c.passivePortMax=(uint16_t)Frama_C_interval(0,c.passivePortMin-1);c.passivePort=(uint16_t)Frama_C_interval(0,UINT16_MAX);\n'
  else:
   if mode=='below':body+='c.passivePortMin=(uint16_t)Frama_C_interval(1,UINT16_MAX-1);c.passivePortMax=(uint16_t)Frama_C_interval(c.passivePortMin+1,UINT16_MAX);c.passivePort=(uint16_t)Frama_C_interval(0,c.passivePortMin-1);\n'
   else:body+='c.passivePortMin=(uint16_t)Frama_C_interval(0,UINT16_MAX-2);c.passivePortMax=(uint16_t)Frama_C_interval(c.passivePortMin+1,UINT16_MAX-1);c.passivePort=(uint16_t)Frama_C_interval(c.passivePortMax+1,UINT16_MAX);\n'
   body+='ctx.entropy=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);unsigned i;\n'+r'/*@ loop invariant 0<=i<=36; loop invariant \initialized(ctx.randState.s+(0 .. i-1)); loop assigns i,ctx.randState.s[0 .. 35],Frama_C_entropy_source; loop variant 36-i; */'+'\nfor(i=0;i<36;i++)ctx.randState.s[i]=(uint8_t)Frama_C_interval(0,UINT8_MAX);\n'
  body+='uint16_t lo=c.passivePortMin,hi=c.passivePortMax;\n'
 body+='result=ftpServerGetPassivePort(&c);\n'
 if mode=='sequential':body+=r'/*@ assert selected: result==oldport && c.passivePort==(oldport<UINT16_MAX?oldport+1:0); */ /*@ assert unused_pointer: !\initialized(&c.netContext); */'+'\n'
 elif mode in ['equal','inverted']:body+=r'/*@ assert fallback: result==lo && c.passivePort==lo; */ /*@ assert unused_entropy: !\initialized(&ctx.entropy); */'+'\n'
 else:body+=r'/*@ assert bounded: lo<=result<=hi && \initialized(&c.passivePort) && \initialized(ctx.randState.s+(0 .. 35)); */'+'\n'
 body+=r'/*@ assert deliberately_false: \false; */'+'\n';entry.write_text('#include "'+str(proof/'view/ftp_server_misc.c')+'"\n#include <__fc_builtin.h>\n#include <stdint.h>\nvoid proofEvaGeneratedEntry(void) {\n'+body+'}\n')
 src=proof/'combined/command.json';a=json.load(src.open());a=[str(entry) if x==str(proof/'entry.c') else x for x in a];a=[x.replace(str(proof/'eva'),str(d/'eva')).replace(str(proof/'combined'),str(d/'combined')) for x in a];a.insert(a.index('-no-eva')+1,'-lib-entry');extra={src,proof/'entry.c',entry,pathlib.Path(__file__),run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h'}|set((proof/'view').glob('*.[ch]'))|set(proof.glob('strategy.c'));before=v.inputs(extra);v.write_json(d/'inputs-before.json',before);status={}
 try:v.command_run(a,d)
 except (RuntimeError,subprocess.TimeoutExpired) as e:status['error']=str(e)
 finally:
  after=v.inputs(extra);v.write_json(d/'inputs-after.json',after);status['inputs_unchanged']=before==after;v.write_json(d/'status.json',status);assert before==after
 if (d/'combined/report.json').exists():
  g=json.load((d/'combined/report.json').open());assert g;assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(d/'command.log').read_text())==[str(len(g))];rs=[x for x in csv.DictReader((d/'combined/properties.csv').open(),delimiter='\t') if x['function'] in [fn,'netGenerateRandBit','proofEvaGeneratedEntry']];v.write_json(d/'result.json',{'goals':g,'checks':rs});print(mode,sum(x['passed'] for x in g),len(g),collections.Counter(x['status'] for x in rs),flush=True)
  for x in g:
   if not x['passed']:print(x['goal'],flush=True)
