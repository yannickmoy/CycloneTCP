"""Fixed Modbus client requests with original MBAP, endian, clock and diagnostic bodies."""
import argparse,pathlib,json,sys,shlex,re,subprocess,csv,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v;import inventory
variants={'read-coils':('ReadCoils',1,'quantity'),'read-inputs':('ReadDiscreteInputs',2,'quantity'),'read-holding':('ReadHoldingRegs',3,'quantity'),'read-register-inputs':('ReadInputRegs',4,'quantity'),'single-coil':('WriteSingleCoil',5,'value'),'single-reg':('WriteSingleReg',6,'value'),'mask-reg':('MaskWriteReg',22,'mask')}
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--kind',choices=variants,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();view=w/'view';(view/'modbus').mkdir(parents=True);(view/'common').mkdir();suffix,code,last=variants[args.kind];fn='modbusClientFormat'+suffix+'Req';typ='Modbus'+suffix+'Req';source='modbus/modbus_client_pdu.c';profile=run/'modbus__modbus_client_pdu.c';target=profile/fn;clock=r.parent/'Common/os_port_none.c';helpers=['swapInt16','modbusDumpRequestPdu','modbusClientGetRequestPdu','modbusClientFormatMbapHeader','osGetSystemTime'];inline=','.join(helpers);end=13 if last=='mask' else 11
value='(value != 0 ? 65280 : 0)' if args.kind=='single-coil' else '(uint16_t) '+last
params=['address',last] if last!='mask' else ['address','andMask','orMask']
spec='/*@\n'+r' requires \valid(context);'+'\n'+r' requires \initialized(&context->transactionId) && \initialized(&context->unitId);'+'\n'+r' requires \initialized(&systemTicks);'+'\n'+r' terminates \true; exits \false;'+'\n'
spec+=' assigns context->requestAdu[0 .. '+str(end)+r'] \from context->transactionId,context->unitId,'+','.join(['address','indirect:value'] if args.kind=='single-coil' else params)+',indirect:context;\n'
spec+=r' assigns context->transactionId \from context->transactionId,indirect:context;'+'\n'+r' assigns context->requestAduLen,context->requestAduPos,context->state \from indirect:context;'+'\n'+r' assigns context->timestamp \from systemTicks,indirect:context;'+'\n'+r' assigns \result \from indirect:context;'+'\n'+r' ensures result_ok: \result==NO_ERROR;'+'\n'+r' ensures context->transactionId==(uint16_t)(\old(context->transactionId)+1);'+'\n'
spec+=' ensures context->requestAduLen=='+str(end+1)+';\n ensures context->requestAduPos==0 && context->state==MODBUS_CLIENT_STATE_SENDING;\n'
spec+=r' ensures \initialized(&context->transactionId) && \initialized(&context->requestAduLen) && \initialized(&context->requestAduPos) && \initialized(&context->state) && \initialized(&context->timestamp);'+'\n'+r' ensures \initialized(context->requestAdu+(0 .. '+str(end)+'));\n'
spec+=' ensures context->requestAdu[0]==context->transactionId/256 && context->requestAdu[1]==context->transactionId%256;\n ensures context->requestAdu[2]==0 && context->requestAdu[3]==0 && context->requestAdu[4]==0 && context->requestAdu[5]=='+str(end-5)+' && context->requestAdu[6]==context->unitId;\n ensures context->requestAdu[7]=='+str(code)+';\n ensures context->requestAdu[8]==address/256 && context->requestAdu[9]==address%256;\n'
for offset,expr in ([(10,value)] if last!='mask' else [(10,'andMask'),(12,'orMask')]):spec+=' ensures context->requestAdu['+str(offset)+']==('+expr+')/256 && context->requestAdu['+str(offset+1)+']==('+expr+')%256;\n'
spec+='*/\n'
for rel in [source,source[:-1]+'h']:
 old=(r/rel).read_text(encoding='latin1');i=old.index('error_t '+fn+'(');a=old.rfind('/*@',0,i);z=old.index('*/',a)+2;assert not old[z:i].strip();s=old[:a]+spec+old[i:];assert v.verify.tokens(old)==v.verify.tokens(s)
 for h in ['modbus_client_pdu','modbus_client_misc','modbus_debug']:s=s.replace('#include "modbus/'+h+'.h"','#include "'+str(view/'modbus'/(h+'.h'))+'"')
 (view/rel).write_text(s,encoding='latin1')
for rel,functions in [('modbus/modbus_client_misc.h',helpers[2:4]),('modbus/modbus_debug.h',[helpers[1]]),('common/cpu_endian.h',[helpers[0]])]:
 old=(r/rel if rel.startswith('modbus/') else r.parent/'Common/cpu_endian.h').read_text();s=old
 for name in functions:
  m=re.search(r'\b(?:void\s*\*?|error_t|uint16_t)\s*'+name+r'\(',s);assert m;i=m.start();a=s.rfind('/*@',0,i);z=s.index('*/',a)+2;assert not s[z:i].strip();s=s[:a]+'/*@ */\n'+s[i:]
 assert v.verify.tokens(old)==v.verify.tokens(s);(view/rel).write_text(s)
profileh=view/'profile.h';profileh.write_text('#include "'+str(view/'common/cpu_endian.h')+'"\n#include "core/net.h"\n#include "modbus/modbus_client.h"\n#include "'+str(view/'modbus/modbus_client_misc.h')+'"\n#include "'+str(view/'modbus/modbus_client_pdu.h')+'"\n#include "'+str(view/'modbus/modbus_debug.h')+'"\n');helper=view/'helpers.c';bodies=[]
for name in helpers[:-1]:
 file=r.parent/'Common/cpu_endian.c' if name=='swapInt16' else r/('modbus/modbus_debug.c' if name=='modbusDumpRequestPdu' else 'modbus/modbus_client_misc.c');s=file.read_text();f=next(x for x in inventory.definitions(s) if x['name']==name);bodies.append(s[f['start']:f['end']])
helper.write_text('#define TRACE_LEVEL MODBUS_TRACE_LEVEL\n#include "'+str(profileh)+'"\n#include "debug.h"\n'+'\n'.join(bodies)+'\n');unit=w/'unit.c';unit.write_text('#include "'+str(helper)+'"\n#include "'+str(view/source)+'"\n#undef TRACE_LEVEL\n#include "'+str(clock)+'"\n')
an=shlex.split((profile/'native-command.txt').read_text());an.remove('-fsyntax-only');an[1:1]=['-E','-P'];old=subprocess.check_output(an);an[-1]=str(view/source);new=subprocess.check_output(an);assert old==new
an[-1]=str(unit);joined=subprocess.check_output(an,text=True,encoding='latin1');audit=[]
for name in helpers+[fn]:
 file=clock if name=='osGetSystemTime' else (r.parent/'Common/cpu_endian.c' if name=='swapInt16' else (r/source if name==fn else r/('modbus/modbus_debug.c' if name=='modbusDumpRequestPdu' else 'modbus/modbus_client_misc.c')));an[-1]=str(file);separate=subprocess.check_output(an,text=True,encoding='latin1');f1=next(x for x in inventory.definitions(joined) if x['name']==name);f2=next(x for x in inventory.definitions(separate) if x['name']==name);assert v.verify.tokens(joined[f1['start']:f1['end']])==v.verify.tokens(separate[f2['start']:f2['end']]);audit.append(name)
v.write_json(w/'source-audit.json',{'native_amalgamation_body_identity':audit,'trace_level':'MODBUS_TRACE_LEVEL, original debug macros','clock':'original no-RTOS body, not a constant model'})
body='systemTicks=Frama_C_unsigned_int_interval(0,UINT32_MAX);\n'
for j,tid in enumerate(['0','65535','Frama_C_unsigned_int_interval(0,65535)']):
 body+='{ModbusClientContext context;context.transactionId='+tid+';uint16_t oldId=context.transactionId;context.unitId=Frama_C_unsigned_int_interval(0,255);context.requestAdu[MODBUS_MAX_ADU_SIZE-1]=0xAA;context.responseAduLen=42;uint16_t address=Frama_C_unsigned_int_interval(0,65535);\n'
 if last=='quantity':body+='uint_t quantity=Frama_C_unsigned_int_interval(0,UINT32_MAX);\n'
 elif last=='mask':body+='uint16_t andMask=Frama_C_unsigned_int_interval(0,65535),orMask=Frama_C_unsigned_int_interval(0,65535);\n'
 elif args.kind=='single-coil':body+='bool_t value=Frama_C_interval(INT32_MIN,INT32_MAX);\n'
 else:body+='uint16_t value=Frama_C_unsigned_int_interval(0,65535);\n'
 body+='error_t error='+fn+'(&context,'+','.join(params)+');\n'
 terms=['error==NO_ERROR','context.transactionId==(uint16_t)(oldId+1)','context.requestAduLen=='+str(end+1)+' && context.requestAduPos==0 && context.state==MODBUS_CLIENT_STATE_SENDING','context.requestAdu[7]=='+str(code),'context.requestAdu[8]==address/256 && context.requestAdu[9]==address%256','context.responseAduLen==42 && context.requestAdu[MODBUS_MAX_ADU_SIZE-1]==0xAA',r'\initialized(context.requestAdu+(0 .. '+str(end)+'))',r'\initialized(&context.timestamp)',r'!\initialized(&context.socket) && !\initialized(&context.requestAdu['+str(end+1)+'])']
 for off,expr in ([(10,value)] if last!='mask' else [(10,'andMask'),(12,'orMask')]):terms+=['context.requestAdu['+str(off)+']==('+expr+')/256 && context.requestAdu['+str(off+1)+']==('+expr+')%256']
 body+=''.join('/*@ assert case_'+str(j)+'_'+str(k)+': '+t+'; */\n' for k,t in enumerate(terms))+'}\n'
body+=r'/*@ assert deliberately_false: \false; */'+'\n';entry=w/'entry.c';entry.write_text('#include "'+str(unit)+'"\n#include <__fc_builtin.h>\nvoid proofEvaGeneratedEntry(void){\n'+body+'}\n')
template=target if (target/'command.txt').exists() and (target/('eva/'+fn+'/command.txt')).exists() else profile/'modbusClientFormatReadCoilsReq';template_fn=template.name;wp_src=template/'command.txt';a=shlex.split(wp_src.read_text());a[a.index(source)]=str(unit);a=[x for x in a if not x.endswith('/interfaces/callee-contracts.c') and x!='-wp-split'];a[a.index('-wp-prover')+1]='alt-ergo,z3,cvc5';i=a.index('-wp-strategy');del a[i:i+2];a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(w/'independent/report.json');a[a.index('-wp-session')+1]=str(w/'independent/session')
if '-wp-no-pruning' in a:a[a.index('-wp-no-pruning')]='-wp-pruning'
a[a.index('-wp-no-init-const')]='-wp-init-const';a[a.index('-wp-fct')+1]=fn;a[a.index('-rte-initialized')+1]=fn;a+=['-wp-no-filter-init','-wp-print','-wp-model','Typed']
eva_src=template/('eva/'+template_fn+'/command.txt');ev=shlex.split(eva_src.read_text());ev=[str(entry) if x.endswith('/entry.c') else x for x in ev];ev=[x for x in ev if not x.endswith('/interfaces/callee-contracts.c')];ev[ev.index('-rte-select')+1]=fn;ev[ev.index('-rte-initialized')+1]=fn;ev[ev.index('-report-csv')+1]=str(w/'eva/properties.csv');ev[ev.index('-save')+1]=str(w/'eva/eva.sav');i=ev.index('-eva');ev[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns']
a[a.index('-then'):a.index('-then')]=['-inline-calls',inline,'-generated-spec-mode','safe'];ev[ev.index('-main'):ev.index('-main')]=['-inline-calls',inline,'-generated-spec-mode','safe']
a=[x+' -include '+str(profileh) if x.startswith('-cpp-extra-args=') else x for x in a];ev=[x+' -include '+str(profileh) if x.startswith('-cpp-extra-args=') else x for x in ev]
extra={unit,clock,wp_src,eva_src,entry,pathlib.Path(__file__),run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h',profile/'native-command.txt'}|set(view.rglob('*.[ch]'))|set(pathlib.Path('/opt/frama-c/share/frama-c/share/libc').rglob('*.h'));before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);status={}
try:
 c=['-no-eva','-lib-entry','-wp-why3-config',str(run/'why3.conf')]+a[a.index('-wp'):];c.remove('-wp-rte');c.remove('-wp-print');c[c.index('-wp-fct')+1]=fn+',proofEvaGeneratedEntry';c[c.index('-wp-report-json')+1]=str(w/'combined/report.json');c[c.index('-wp-session')+1]=str(w/'combined/session');c+=['-then','-report','-report-csv',str(w/'combined/properties.csv')]
 for mode,cmd in [('eva',ev),('independent',a),('combined',ev+['-then']+c)]:
  try:v.command_run(cmd,w/mode,timeout=180)
  except (RuntimeError,subprocess.TimeoutExpired) as e:status[mode]=str(e)
  if (w/mode/'properties.csv').exists():
   rows=[x for x in csv.DictReader((w/mode/'properties.csv').open(),delimiter='\t') if x['function'] in [fn,'proofEvaGeneratedEntry']];v.write_json(w/mode/'properties.json',rows);print(mode,collections.Counter(x['status'] for x in rows),flush=True)
  if (w/mode/'report.json').exists():
   g=json.load((w/mode/'report.json').open());assert g;assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(w/mode/'command.log').read_text())==[str(len(g))];print(mode,sum(x['passed'] for x in g),len(g),flush=True)
   for x in g:
    if not x['passed']:print(x['goal'],flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);status['inputs_unchanged']=before==after;v.write_json(w/'status.json',status);assert before==after
