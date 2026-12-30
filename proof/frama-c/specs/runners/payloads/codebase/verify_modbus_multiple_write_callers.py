"""Multiple-write failure scopes with absent callbacks and original inlined helpers."""
import argparse,pathlib,json,sys,shlex,re,subprocess,csv,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v;import inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--kind',choices=['coil','reg'],required=True);p.add_argument('--mode',choices=['general','short'],default='general');args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();view=w/'view';(view/'modbus').mkdir(parents=True);(view/'common').mkdir();fn='modbusServerProcessWriteMultiple'+('Coils' if args.kind=='coil' else 'Regs')+'Req';typ='ModbusWriteMultiple'+('Coils' if args.kind=='coil' else 'Regs')+'Req';field='quantityOfOutputs' if args.kind=='coil' else 'quantityOfRegs';readfn='modbusServerWriteCoil' if args.kind=='coil' else 'modbusServerWriteReg';source='modbus/modbus_server_pdu.c';profile=run/'modbus__modbus_server_pdu.c';target=profile/fn;helpers=['swapInt16','modbusDumpResponsePdu','modbusServerGetResponsePdu','modbusServerFormatMbapHeader','modbusServerLock','modbusServerUnlock',readfn];inline=','.join(helpers)

Q='((uint16_t) SWAPINT16(request->'+field+'))';full='length>=sizeof('+typ+')';enough='('+full+' && length-sizeof('+typ+')>=request->byteCount)';limit=1968 if args.kind=='coil' else 123;count='(('+Q+'+7)/8)' if args.kind=='coil' else '('+Q+'*2)';good='('+enough+' && 1<='+Q+' && '+Q+'<='+str(limit)+' && request->byteCount=='+count+')';payload='outputValue' if args.kind=='coil' else 'regValue';callbacks=['lockCallback','unlockCallback','writeCoilCallback' if args.kind=='coil' else 'writeRegCallback']
spec='/*@\n requires '+full+r' ==> \valid_read(&request->byteCount) && \initialized(&request->byteCount);'+'\n requires '+enough+r' ==> \valid_read(&request->startingAddr) && \valid_read(&request->'+field+r') && \initialized(&request->startingAddr) && \initialized(&request->'+field+');\n requires '+good+r' ==> \valid_read(connection) && \initialized(&connection->context) && \valid_read(connection->context);'+'\n requires '+good+r' ==> \valid_read(&request->'+payload+r'[0]) && \initialized(&request->'+payload+'[0]);\n'
for f in callbacks:spec+=' requires '+good+r' ==> \initialized(&connection->context->'+f+r') && connection->context->'+f+r'==\null;'+'\n'
if args.mode=='short':spec+=' requires length<sizeof('+typ+');\n'
spec+=r' terminates \true; exits \false;'+'\n'
behaviors=[('short_request','length<sizeof('+typ+')','ERROR_INVALID_LENGTH','indirect:length'),('truncated',full+' && length-sizeof('+typ+')<request->byteCount','ERROR_INVALID_LENGTH','indirect:length,indirect:request,indirect:request->byteCount'),('invalid_fields',enough+' && ('+Q+'<1 || '+Q+'>'+str(limit)+' || request->byteCount!='+count+')','ERROR_INVALID_VALUE','indirect:length,indirect:request,indirect:request->byteCount,indirect:request->'+field),('absent_write',good,'ERROR_INVALID_ADDRESS','indirect:length,indirect:request,indirect:request->byteCount,indirect:request->'+field+',indirect:connection,indirect:connection->context,'+','.join('indirect:connection->context->'+f for f in callbacks))]
for label,condition,result,deps in behaviors:spec+=' behavior '+label+':\n assumes '+condition+';\n'+r' assigns \result \from '+deps+';\n'+r' ensures \result=='+result+';\n'
spec+=' complete behaviors; disjoint behaviors;\n*/\n'
for rel in [source,source[:-1]+'h']:
 old=(r/rel).read_text();i=old.index('error_t '+fn+'(');a=old.rfind('/*@',0,i);z=old.index('*/',a)+2;assert not old[z:i].strip();s=old[:a]+spec+old[i:]
 if rel.endswith('.c'):
  ff=next(x for x in inventory.definitions(s) if x['name']==fn);body=s[ff['body_start']:ff['end']];qm=re.search(r'quantity = ntohs\(request->\w+\);',body);assert qm;body=body[:qm.end()]+'\n   /*@ assert decoded_quantity: quantity=='+Q+'; */\n'+body[qm.end():]
  mark='   for(i = 0; i < quantity && !error; i++)';assert body.count(mark)==2
  inv1='   /*@ loop invariant 0<=i<=1; loop invariant i<=quantity; loop invariant i==0 ==> error==NO_ERROR; loop invariant i==1 ==> error==ERROR_INVALID_ADDRESS; loop assigns i,error; loop variant 1-i; */\n'
  inv2='   /*@ loop invariant i==0; loop invariant error==ERROR_INVALID_ADDRESS; loop assigns i,error; loop variant quantity-i; */\n'
  parts=body.split(mark);body=parts[0]+inv1+mark+parts[1]+inv2+mark+parts[2]
  mark='   //Commit changes (second phase)';assert body.count(mark)==1;body=body.replace(mark,'   /*@ assert validation_failed: error==ERROR_INVALID_ADDRESS; */\n'+mark)
  mark='      //Force the current coil' if args.kind=='coil' else '      //Write the value of the current register';assert body.count(mark)==1;body=body.replace(mark,r'      /*@ assert excluded_commit: \false; */'+'\n'+mark)
  mark='   //Point to the Modbus response PDU';assert body.count(mark)==1;body=body.replace(mark,r'   /*@ assert excluded_response: \false; */'+'\n'+mark);s=s[:ff['body_start']]+body+s[ff['end']:]
 assert v.verify.tokens(old)==v.verify.tokens(s)
 for h in ['modbus_server_pdu','modbus_server_misc','modbus_debug']:s=s.replace('#include "modbus/'+h+'.h"','#include "'+str(view/'modbus'/(h+'.h'))+'"')
 (view/rel).write_text(s)
old=(r/'modbus/modbus_server_misc.h').read_text();s=old
for name in helpers[2:]:
 m=re.search(r'\b(?:void\s*\*?|error_t)\s*'+name+r'\(',s);assert m,name;i=m.start();a=s.rfind('/*@',0,i);z=s.index('*/',a)+2;assert not s[z:i].strip();s=s[:a]+'/*@ */\n'+s[i:]
assert v.verify.tokens(old)==v.verify.tokens(s);(view/'modbus/modbus_server_misc.h').write_text(s)
old=(r/'modbus/modbus_debug.h').read_text();s=old;i=s.index('error_t modbusDumpResponsePdu(');a=s.rfind('/*@',0,i);z=s.index('*/',a)+2;assert not s[z:i].strip();s=s[:a]+'/*@ */\n'+s[i:];assert v.verify.tokens(old)==v.verify.tokens(s);(view/'modbus/modbus_debug.h').write_text(s)
old=(r.parent/'Common/cpu_endian.h').read_text();s=old;i=s.index('uint16_t swapInt16(');a=s.rfind('/*@',0,i);z=s.index('*/',a)+2;assert not s[z:i].strip();s=s[:a]+'/*@ */\n'+s[i:];assert v.verify.tokens(old)==v.verify.tokens(s);(view/'common/cpu_endian.h').write_text(s)
profileh=view/'profile.h';profileh.write_text('#include "'+str(view/'common/cpu_endian.h')+'"\n#include "core/net.h"\n#include "modbus/modbus_server.h"\n#include "'+str(view/'modbus/modbus_server_misc.h')+'"\n#include "'+str(view/'modbus/modbus_server_pdu.h')+'"\n#include "'+str(view/'modbus/modbus_debug.h')+'"\n');helper=view/'helpers.c';bodies=[]
for name in helpers:
 file=r.parent/'Common/cpu_endian.c' if name=='swapInt16' else r/('modbus/modbus_debug.c' if name=='modbusDumpResponsePdu' else 'modbus/modbus_server_misc.c');s=file.read_text();ff=next(x for x in inventory.definitions(s) if x['name']==name);bodies.append(s[ff['start']:ff['end']])
helper.write_text('#define TRACE_LEVEL MODBUS_TRACE_LEVEL\n#include "'+str(profileh)+'"\n#include "debug.h"\n'+'\n'.join(bodies)+'\n');unit=w/'unit.c';unit.write_text('#include "'+str(helper)+'"\n#include "'+str(view/source)+'"\n')
an=shlex.split((profile/'native-command.txt').read_text());an.remove('-fsyntax-only');an[1:1]=['-E','-P'];old=subprocess.check_output(an);an[-1]=str(view/source);new=subprocess.check_output(an);assert old==new
# Verify preprocessed helper/target bodies in the amalgamation against separately preprocessed originals.
an[-1]=str(unit);joined=subprocess.check_output(an,text=True);audit=[]
for name in helpers+[fn]:
 file=(r.parent/'Common/cpu_endian.c') if name=='swapInt16' else (r/source if name==fn else r/('modbus/modbus_debug.c' if name=='modbusDumpResponsePdu' else 'modbus/modbus_server_misc.c'));an[-1]=str(file);separate=subprocess.check_output(an,text=True);a1=next(x for x in inventory.definitions(joined) if x['name']==name);a2=next(x for x in inventory.definitions(separate) if x['name']==name);assert v.verify.tokens(joined[a1['start']:a1['end']])==v.verify.tokens(separate[a2['start']:a2['end']]);audit.append(name)
v.write_json(w/'source-audit.json',{'native_amalgamation_body_identity':audit,'trace_level':'MODBUS_TRACE_LEVEL, original debug macros'})

body='size_t shortLen=Frama_C_unsigned_long_long_interval(0,5);\nerror_t error='+fn+'(NULL,NULL,shortLen);\n/*@ assert short_null: error==ERROR_INVALID_LENGTH; */\nstatic const uint8_t ro[1]={0};\nerror='+fn+'(NULL,(const '+typ+'*)(ro+1),shortLen);\n/*@ assert short_onepast: error==ERROR_INVALID_LENGTH; */\n'
if args.mode=='general':
 body+='{uint8_t raw[6];'+typ+' *request=('+typ+'*)raw;request->byteCount=Frama_C_unsigned_int_interval(1,255);error='+fn+'(NULL,request,6);\n/*@ assert truncated_header: error==ERROR_INVALID_LENGTH; */\n}\n'
 cases=[(0,0),(limit+1,0),(65535,0),(1,0),(limit,255)]+[(q,(q+7)//8 if args.kind=='coil' else q*2) for q in ([1,7,8,9,16,1967,1968] if args.kind=='coil' else [1,2,7,122,123])]
 for j,(q,bc) in enumerate(cases):
  legal=1<=q<=limit and bc==((q+7)//8 if args.kind=='coil' else q*2)
  body+='{uint8_t raw[8];'+typ+' *request=('+typ+' *)raw;request->startingAddr=Frama_C_unsigned_int_interval(0,65535);request->'+field+'=HTONS('+str(q)+');request->byteCount='+str(bc)+';size_t length=Frama_C_unsigned_long_long_interval('+str(6+bc)+',18446744073709551615ULL);\n'
  if not legal:body+='error='+fn+'(NULL,request,length);\n/*@ assert invalid_'+str(j)+': error==ERROR_INVALID_VALUE; */\n}\n';continue
  body+='ModbusServerContext owner;ModbusClientConnection *connection=&owner.connection[0];connection->context=&owner;'+''.join('owner.'+f+'=NULL;' for f in callbacks)+'request->'+payload+'[0]=Frama_C_unsigned_int_interval(0,'+('255' if args.kind=='coil' else '65535')+');connection->responseAduLen=123;connection->responseAduPos=42;connection->state=MODBUS_CONNECTION_STATE_CLOSED;connection->responseAdu[0]=0xAA;\nerror='+fn+'(connection,request,length);\n/*@ assert result_'+str(j)+': error==ERROR_INVALID_ADDRESS; */\n/*@ assert frame_'+str(j)+': connection->responseAduLen==123 && connection->responseAduPos==42 && connection->state==MODBUS_CONNECTION_STATE_CLOSED && connection->responseAdu[0]==0xAA; */\n'+r'/*@ assert untouched_'+str(j)+r': !\initialized(&connection->responseAdu[7]); */'+'\n}\n'
 # A read-only connection and owner are sufficient for absent callbacks.
 body+='{static const ModbusServerContext owner={0};static const ModbusClientConnection connection={.context=(ModbusServerContext *)&owner};uint8_t raw[8];'+typ+' *request=('+typ+'*)raw;request->byteCount='+('1' if args.kind=='coil' else '2')+';request->'+field+'=HTONS(1);request->startingAddr=0;request->'+payload+'[0]=0;error='+fn+'((ModbusClientConnection*)&connection,request,SIZE_MAX);\n/*@ assert readonly_connection: error==ERROR_INVALID_ADDRESS; */\n}\n'
body+=r'/*@ assert deliberately_false: \false; */'+'\n';entry=w/'entry.c';entry.write_text('#include "'+str(unit)+'"\n#include <__fc_builtin.h>\nvoid proofEvaGeneratedEntry(void){\n'+body+'}\n')
wp_src=target/'command.txt';a=shlex.split(wp_src.read_text());a[a.index(source)]=str(unit);a=[x for x in a if not x.endswith('/interfaces/callee-contracts.c') and x!='-wp-split'];a[a.index('-wp-prover')+1]='alt-ergo,z3,cvc5';i=a.index('-wp-strategy');del a[i:i+2];a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(w/'independent/report.json');a[a.index('-wp-session')+1]=str(w/'independent/session')
if '-wp-no-pruning' in a:a[a.index('-wp-no-pruning')]='-wp-pruning'
a[a.index('-wp-no-init-const')]='-wp-init-const';a[a.index('-wp-fct')+1]=fn;a[a.index('-rte-initialized')+1]=fn;a+=['-wp-no-filter-init','-wp-print','-wp-model','Typed']
eva_src=target/('eva/'+fn+'/command.txt');ev=shlex.split(eva_src.read_text());ev=[str(entry) if x.endswith('/entry.c') else x for x in ev];ev=[x for x in ev if not x.endswith('/interfaces/callee-contracts.c')];ev[ev.index('-rte-select')+1]=fn;ev[ev.index('-rte-initialized')+1]=fn;ev[ev.index('-report-csv')+1]=str(w/'eva/properties.csv');ev[ev.index('-save')+1]=str(w/'eva/eva.sav');i=ev.index('-eva');ev[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns']
a[a.index('-then'):a.index('-then')]=['-inline-calls',inline,'-generated-spec-mode','safe'];ev[ev.index('-main'):ev.index('-main')]=['-inline-calls',inline,'-generated-spec-mode','safe']
a=[x+' -include '+str(profileh) if x.startswith('-cpp-extra-args=') else x for x in a];ev=[x+' -include '+str(profileh) if x.startswith('-cpp-extra-args=') else x for x in ev]
extra={unit,wp_src,eva_src,entry,pathlib.Path(__file__),run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h',profile/'native-command.txt'}|set(view.rglob('*.[ch]'))|set(pathlib.Path('/opt/frama-c/share/frama-c/share/libc').rglob('*.h'));before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);status={}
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
