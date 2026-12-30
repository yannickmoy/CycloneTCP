"""Bit-read failure scopes with absent callbacks and original inlined helpers."""
import argparse,pathlib,json,sys,shlex,re,subprocess,csv,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v;import inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--kind',choices=['coil','input'],required=True);p.add_argument('--mode',choices=['general','short'],default='general');args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();view=w/'view';(view/'modbus').mkdir(parents=True);(view/'common').mkdir();fn='modbusServerProcessReadCoilsReq' if args.kind=='coil' else 'modbusServerProcessReadDiscreteInputsReq';typ='ModbusReadCoilsReq' if args.kind=='coil' else 'ModbusReadDiscreteInputsReq';field='quantityOfCoils' if args.kind=='coil' else 'quantityOfInputs';readfn='modbusServerReadCoil' if args.kind=='coil' else 'modbusServerReadDiscreteInput';source='modbus/modbus_server_pdu.c';profile=run/'modbus__modbus_server_pdu.c';target=profile/fn;helpers=['swapInt16','modbusDumpResponsePdu','modbusServerGetResponsePdu','modbusServerFormatMbapHeader','modbusServerLock','modbusServerUnlock',readfn];inline=','.join(helpers)
Q='((uint16_t) SWAPINT16(request->'+field+'))';full='length>=sizeof('+typ+')';good='('+full+' && 1<='+Q+' && '+Q+'<=2000)';callbacks=['lockCallback','unlockCallback','readCoilCallback']+(['readDiscreteInputCallback'] if args.kind=='input' else [])
spec='/*@\n requires '+full+r' ==> \valid_read(request);'+'\n requires '+full+r' ==> \initialized(&request->startingAddr) && \initialized(&request->'+field+');\n requires '+good+r' ==> \initialized(&request->functionCode) && \valid(connection);'+'\n requires '+good+r' ==> \initialized(&connection->context) && \valid_read(connection->context);'+'\n requires '+good+r' ==> \separated(connection->responseAdu+(7..258),request,&connection->context,'+','.join('&connection->context->'+f for f in callbacks)+');'+'\n'
for f in callbacks:spec+=' requires '+good+r' ==> \initialized(&connection->context->'+f+r') && connection->context->'+f+r'==\null;'+'\n'
if args.mode=='short':spec+=' requires length<sizeof('+typ+');\n'
spec+=r' terminates \true; exits \false;'+'\n behavior short_request:\n assumes length<sizeof('+typ+');\n'+r' assigns \result \from indirect:length;'+'\n'+r' ensures \result==ERROR_INVALID_LENGTH;'+'\n behavior invalid_quantity:\n assumes '+full+' && ('+Q+'<1 || '+Q+'>2000);\n'+r' assigns \result \from indirect:length,indirect:request,indirect:request->'+field+';\n'+r' ensures \result==ERROR_INVALID_VALUE;'+'\n'
control='indirect:length,indirect:request,indirect:request->'+field+',indirect:connection,indirect:connection->context,'+','.join('indirect:connection->context->'+f for f in callbacks)
for label,condition in [('aligned',Q+'%8==0'),('padded',Q+'%8!=0')]:
 spec+=' behavior '+label+':\n assumes '+good+' && '+condition+';\n'+r' assigns connection->responseAdu[7] \from request->functionCode,'+control+';\n'+r' assigns connection->responseAdu[8] \from request->'+field+','+control+';\n'
 if label=='padded':spec+=r' assigns connection->responseAdu[8+('+Q+r'+7)/8] \from '+control+';\n'
 spec+=r' assigns \result \from '+control+';\n'+r' ensures \result==ERROR_INVALID_ADDRESS;'+'\n'+r' ensures connection->responseAdu[7]==\old(request->functionCode);'+'\n ensures connection->responseAdu[8]==('+Q+'+7)/8;\n'+r' ensures \initialized(&connection->responseAdu[7..8]);'+'\n'
 if label=='padded':spec+=' ensures connection->responseAdu[8+('+Q+'+7)/8]==0;\n'+r' ensures \initialized(&connection->responseAdu[8+('+Q+'+7)/8]);\n'
spec+=' complete behaviors; disjoint behaviors;\n*/\n'
for rel in [source,source[:-1]+'h']:
 old=(r/rel).read_text();i=old.index('error_t '+fn+'(');a=old.rfind('/*@',0,i);z=old.index('*/',a)+2;assert not old[z:i].strip();s=old[:a]+spec+old[i:]
 if rel.endswith('.c'):
  ff=next(x for x in inventory.definitions(s) if x['name']==fn);body=s[ff['body_start']:ff['end']];qm=re.search(r'quantity = ntohs\(request->\w+\);',body);assert qm;body=body[:qm.end()]+'\n   /*@ assert decoded_quantity: quantity=='+Q+'; */\n'+body[qm.end():];mark='   for(i = 0; i < quantity && !error; i++)';assert body.count(mark)==1;body=body.replace(mark,r'''   /*@ loop invariant 0<=i<=1;
       loop invariant i<=quantity;
       loop invariant i==0 ==> error==NO_ERROR;
       loop invariant i==1 ==> error==ERROR_INVALID_ADDRESS;
       loop assigns i,error;
       loop variant 1-i; */
'''+mark);mark='      //Successful read operation?';assert body.count(mark)==1;body=body.replace(mark,r'      /*@ check state_unread: !\initialized(&state); */'+'\n'+mark);mark='         //The coils in the response message';assert body.count(mark)==1;body=body.replace(mark,r'         /*@ assert excluded_state_use: \false; */'+'\n'+mark);mark='   //Compute the length of the response PDU';assert body.count(mark)==1;body=body.replace(mark,r'   /*@ assert excluded_success: \false; */'+'\n'+mark);s=s[:ff['body_start']]+body+s[ff['end']:]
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
body='size_t shortLen=Frama_C_unsigned_long_long_interval(0,4);\nerror_t error='+fn+'(NULL,NULL,shortLen);\n/*@ assert short_null: error==ERROR_INVALID_LENGTH; */\nstatic const '+typ+' ro={0};\nerror='+fn+'(NULL,&ro+1,shortLen);\n/*@ assert short_onepast: error==ERROR_INVALID_LENGTH; */\n'
if args.mode=='general':
 for j,q in enumerate([0,1,7,8,9,16,1999,2000,2001,65535]):
  body+='{'+typ+' request;request.startingAddr=Frama_C_unsigned_int_interval(0,65535);request.'+field+'=HTONS('+str(q)+');\nsize_t length=Frama_C_unsigned_long_long_interval(5,18446744073709551615ULL);\n'
  if q<1 or q>2000:body+='error='+fn+'(NULL,&request,length);\n/*@ assert invalid_'+str(j)+': error==ERROR_INVALID_VALUE; */\n}\n';continue
  body+='ModbusClientConnection connection;static const ModbusServerContext owner={0};connection.context=(ModbusServerContext *)&owner;request.functionCode=Frama_C_unsigned_int_interval(0,255);connection.responseAduLen=123;connection.responseAduPos=42;connection.state=MODBUS_CONNECTION_STATE_CLOSED;connection.responseAdu[0]=0xAA;connection.responseAdu[6]=0xBB;connection.responseAdu[259]=0xCC;\nerror='+fn+'(&connection,&request,length);\n/*@ assert result_'+str(j)+': error==ERROR_INVALID_ADDRESS; */\n/*@ assert header_'+str(j)+': connection.responseAdu[7]==request.functionCode && connection.responseAdu[8]=='+str((q+7)//8)+'; */\n/*@ assert frame_'+str(j)+': connection.responseAduLen==123 && connection.responseAduPos==42 && connection.state==MODBUS_CONNECTION_STATE_CLOSED && connection.responseAdu[0]==0xAA && connection.responseAdu[6]==0xBB && connection.responseAdu[259]==0xCC; */\n'
  if q%8:body+='/*@ assert pad_'+str(j)+': connection.responseAdu['+str(8+(q+7)//8)+']==0; */\n'
  if q>=8:body+=r'/*@ assert unread_'+str(j)+r': !\initialized(&connection.responseAdu[9]); */'+'\n'
  body+='}\n'
if args.mode=='general':
 body+='{ModbusServerContext embedded;'+''.join('embedded.'+f+'=NULL;' for f in callbacks)+'ModbusClientConnection *c=&embedded.connection[0];c->context=&embedded;'+typ+' req={.functionCode=1,.startingAddr=0,.'+field+'=HTONS(9)};\nerror='+fn+'(c,&req,5);\n/*@ assert embedded_result: error==ERROR_INVALID_ADDRESS; */\n/*@ assert embedded_header: c->responseAdu[7]==1 && c->responseAdu[8]==2 && c->responseAdu[10]==0; */\n}\n'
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
