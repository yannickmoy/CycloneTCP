"""Variable-length Modbus client requests with original MBAP, endian, clock and diagnostic bodies."""
import argparse,pathlib,json,sys,shlex,re,subprocess,csv,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v;import inventory

variants={'coils':('WriteMultipleCoils',15,1976,6),'regs':('WriteMultipleRegs',16,123,6),'readwrite':('ReadWriteMultipleRegs',23,121,10)}
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--kind',choices=variants,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();view=w/'view';(view/'modbus').mkdir(parents=True);(view/'common').mkdir();suffix,code,capacity,header=variants[args.kind];fn='modbusClientFormat'+suffix+'Req';typ='Modbus'+suffix+'Req';source='modbus/modbus_client_pdu.c';profile=run/'modbus__modbus_client_pdu.c';target=profile/fn;clock=r.parent/'Common/os_port_none.c';helpers=['swapInt16','modbusDumpRequestPdu','modbusClientGetRequestPdu','modbusClientFormatMbapHeader','osGetSystemTime'];inline=','.join(helpers)
q='writeQuantity' if args.kind=='readwrite' else 'quantity';values='writeValue' if args.kind=='readwrite' else 'value';count='(('+q+'+7)/8)' if args.kind=='coils' else '('+q+'*2)';last='('+str(6+header)+'+'+count+')';start=7+header;wordfield='writeRegValue' if args.kind=='readwrite' else 'regValue';size=count if args.kind=='coils' else q;params=['readAddress','readQuantity','writeAddress','writeQuantity','writeValue'] if args.kind=='readwrite' else ['address','quantity','value']
spec='/*@\n requires '+q+'<='+str(capacity)+';\n'+r' requires \valid(context);'+'\n'+r' requires \initialized(&context->transactionId) && \initialized(&context->unitId);'+'\n'+r' requires \initialized(&systemTicks);'+'\n'
spec+=' requires '+q+r'>0 ==> \valid_read('+values+'+(0 .. '+size+r'-1)) && \initialized('+values+'+(0 .. '+size+'-1));\n'
spec+=' requires '+q+r'>0 ==> \separated('+values+'+(0 .. '+size+'-1),context->requestAdu+(0 .. '+last+'));\n'
if args.kind=='coils':spec+=r' requires quantity==0 ==> \valid_read(value) || \valid_read(value-1);'+'\n'
spec+=r' terminates \true; exits \false;'+'\n'
spec+=' assigns context->requestAdu[0 .. '+last+r'] \from context->transactionId,context->unitId,'+','.join(params[:-1])+','+values+'[0 .. '+size+'-1],indirect:'+q+',indirect:'+values+',indirect:context;\n'
spec+=r' assigns context->transactionId \from context->transactionId,indirect:context;'+'\n'+r' assigns context->requestAduPos,context->state \from indirect:context;'+'\n'+r' assigns context->requestAduLen \from '+q+',indirect:context;\n'+r' assigns context->timestamp \from systemTicks,indirect:context;'+'\n'+r' assigns \result \from indirect:context;'+'\n'+r' ensures result_ok: \result==NO_ERROR;'+'\n'+r' ensures context->transactionId==(uint16_t)(\old(context->transactionId)+1);'+'\n'
spec+=' ensures context->requestAduLen=='+last+'+1 && context->requestAduLen<=MODBUS_MAX_ADU_SIZE;\n ensures context->requestAduPos==0 && context->state==MODBUS_CLIENT_STATE_SENDING;\n'
spec+=r' ensures \initialized(&context->transactionId) && \initialized(&context->requestAduLen) && \initialized(&context->requestAduPos) && \initialized(&context->state) && \initialized(&context->timestamp);'+'\n'+r' ensures \initialized(context->requestAdu+(0 .. '+last+'));\n'
spec+=' ensures context->requestAdu[0]==context->transactionId/256 && context->requestAdu[1]==context->transactionId%256;\n ensures context->requestAdu[2]==0 && context->requestAdu[3]==0 && context->requestAdu[4]==0 && context->requestAdu[5]=='+str(header+1)+'+'+count+' && context->requestAdu[6]==context->unitId;\n ensures context->requestAdu[7]=='+str(code)+' && context->requestAdu['+str(start-1)+']=='+count+';\n'
for offset,expr in ([(8,'address'),(10,'quantity')] if args.kind!='readwrite' else [(8,'readAddress'),(10,'readQuantity'),(12,'writeAddress'),(14,'writeQuantity')]):spec+=' ensures context->requestAdu['+str(offset)+']==('+expr+')/256 && context->requestAdu['+str(offset+1)+']==('+expr+')%256;\n'
if args.kind=='coils':
 spec+=r' ensures \forall integer k; 0<=k<'+count+' ==> context->requestAdu['+str(start)+r'+k]==(k=='+count+r'-1 && quantity%8!=0 ? (\old(value[k]) & ((1<<(quantity%8))-1)) : \old(value[k]));'+'\n'
else:spec+=r' ensures \forall integer k; 0<=k<'+q+' ==> context->requestAdu['+str(start)+r'+2*k]==\old('+values+'[k])/256 && context->requestAdu['+str(start+1)+r'+2*k]==\old('+values+'[k])%256;\n'
spec+='*/\n'
for rel in [source,source[:-1]+'h']:
 old=(r/rel).read_text(encoding='latin1');i=old.index('error_t '+fn+'(');a=old.rfind('/*@',0,i);z=old.index('*/',a)+2;assert not old[z:i].strip();s=old[:a]+spec+old[i:]
 if rel.endswith('.c') and args.kind!='coils':
  f=next(x for x in inventory.definitions(s) if x['name']==fn);body=s[f['body_start']:f['end']];mark='   for(i = 0; i < '+q+'; i++)';assert body.count(mark)==1
  annotation='   /*@ loop invariant 0<=i<='+q+';\n'+r'       loop invariant \forall integer k; 0<=k<i ==> \initialized(&request->'+wordfield+'[k]);\n'+r'       loop invariant \forall integer k; 0<=k<i ==> request->'+wordfield+'[k]==((uint16_t) SWAPINT16('+values+'[k]));\n       loop assigns i,request->'+wordfield+'[0 .. '+q+'-1];\n       loop variant '+q+'-i; */\n';body=body.replace(mark,annotation+mark);s=s[:f['body_start']]+body+s[f['end']:]
 assert v.verify.tokens(old)==v.verify.tokens(s)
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
counts=([0,1,7,8,9,16,1968,1975,1976] if args.kind=='coils' else [0,1,2,7,capacity-1,capacity])
for j,n in enumerate(counts):
 bytes_=(n+7)//8 if args.kind=='coils' else n*2;end=start+bytes_-1
 body+='{ModbusClientContext context;context.transactionId='+('65535' if j%2 else '17')+';context.unitId=Frama_C_unsigned_int_interval(0,255);context.responseAduLen=42;'
 if end<259:body+='context.requestAdu['+str(end+1)+']=0xAA;'
 if args.kind=='coils':body+='static const uint8_t values[247]={0xA5,0x5A,0xFF};const uint8_t *value='+('values+247' if n==0 else 'values')+';'
 else:body+='static const uint16_t values['+str(capacity)+']={0xABCD,0x1234,0xFFFF};const uint16_t *'+values+'='+('NULL' if n==0 else 'values')+';'
 if args.kind=='readwrite':body+='uint16_t readAddress=Frama_C_unsigned_int_interval(0,65535),readQuantity=Frama_C_unsigned_int_interval(0,65535),writeAddress=Frama_C_unsigned_int_interval(0,65535),writeQuantity='+str(n)+';'
 else:body+='uint16_t address=Frama_C_unsigned_int_interval(0,65535);uint_t quantity='+str(n)+';'
 body+='error_t error='+fn+'(&context,'+','.join(params)+');\n'
 terms=['error==NO_ERROR','context.transactionId=='+('0' if j%2 else '18'),'context.requestAduLen=='+str(end+1)+' && context.requestAduPos==0 && context.state==MODBUS_CLIENT_STATE_SENDING','context.requestAdu[7]=='+str(code)+' && context.requestAdu['+str(start-1)+']=='+str(bytes_),'context.responseAduLen==42',r'\initialized(context.requestAdu+(0 .. '+str(end)+'))',r'\initialized(&context.timestamp)',r'!\initialized(&context.socket)']
 if end<259:terms+=['context.requestAdu['+str(end+1)+']==0xAA']
 if n:
  if args.kind=='coils':terms+=['context.requestAdu['+str(start)+']=='+str(0xA5 & ((1<<n)-1) if n<8 else 0xA5)]
  else:terms+=['context.requestAdu['+str(start)+']==0xAB && context.requestAdu['+str(start+1)+']==0xCD']
 body+=''.join('/*@ assert case_'+str(j)+'_'+str(k)+': '+t+'; */\n' for k,t in enumerate(terms))+'}\n'
body+=r'/*@ assert deliberately_false: \false; */'+'\n';entry=w/'entry.c';entry.write_text('#include "'+str(unit)+'"\n#include <__fc_builtin.h>\nvoid proofEvaGeneratedEntry(void){\n'+body+'}\n')
template=target if (target/'command.txt').exists() and (target/('eva/'+fn+'/command.txt')).exists() else profile/'modbusClientFormatWriteMultipleCoilsReq';template_fn=template.name;wp_src=template/'command.txt';a=shlex.split(wp_src.read_text());a[a.index(source)]=str(unit);a=[x for x in a if not x.endswith('/interfaces/callee-contracts.c') and x!='-wp-split'];a[a.index('-wp-prover')+1]='alt-ergo,z3,cvc5';i=a.index('-wp-strategy');del a[i:i+2];a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(w/'independent/report.json');a[a.index('-wp-session')+1]=str(w/'independent/session')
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
