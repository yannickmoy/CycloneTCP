"""Exception response formatting with original MBAP/endian helpers and explicit rejected effects."""
import argparse,pathlib,json,sys,shlex,re,subprocess,csv,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v;import inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--mode',choices=['general','short'],required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();view=w/'view';(view/'modbus').mkdir(parents=True);(view/'common').mkdir();fn='modbusServerFormatExceptionResp';source='modbus/modbus_server_pdu.c';profile=run/'modbus__modbus_server_pdu.c';target=profile/fn;helpers=['swapInt16','modbusDumpResponsePdu','modbusServerGetResponsePdu','modbusServerFormatMbapHeader'];inline=','.join(helpers)
spec=r'''/*@
 requires \valid(connection);
 requires \initialized(&connection->requestAduPos);
 requires connection->requestAduPos>=7 ==> \initialized(&connection->requestAdu[0 .. 3]) && \initialized(&connection->requestAdu[6]);
'''
if args.mode=='short':spec+=' requires connection->requestAduPos<7;\n'
spec+=r''' terminates \true; exits \false;
 ensures connection->responseAdu[7]==(uint8_t)(128|functionCode);
 ensures connection->responseAdu[8]==(uint8_t)exceptionCode;
 ensures \initialized(&connection->responseAdu[7 .. 8]);
 behavior short_request:
  assumes connection->requestAduPos<7;
  assigns connection->responseAdu[7] \from functionCode,indirect:connection;
  assigns connection->responseAdu[8] \from exceptionCode,indirect:connection;
  assigns \result \from indirect:connection,indirect:connection->requestAduPos;
  ensures \result==ERROR_INVALID_LENGTH;
 behavior complete_request:
  assumes connection->requestAduPos>=7;
  assigns connection->responseAdu[0 .. 3] \from connection->requestAdu[0 .. 3],indirect:connection,indirect:connection->requestAduPos;
  assigns connection->responseAdu[4 .. 5] \from indirect:connection,indirect:connection->requestAduPos;
  assigns connection->responseAdu[6] \from connection->requestAdu[6],indirect:connection,indirect:connection->requestAduPos;
  assigns connection->responseAdu[7] \from functionCode,indirect:connection;
  assigns connection->responseAdu[8] \from exceptionCode,indirect:connection;
  assigns connection->responseAduLen,connection->responseAduPos,connection->state \from indirect:connection,indirect:connection->requestAduPos;
  assigns \result \from indirect:connection,indirect:connection->requestAduPos;
  ensures \result==NO_ERROR;
  ensures \forall integer i; 0<=i<=3 ==> connection->responseAdu[i]==\old(connection->requestAdu[i]);
  ensures connection->responseAdu[4]==0 && connection->responseAdu[5]==3 && connection->responseAdu[6]==\old(connection->requestAdu[6]);
  ensures connection->responseAduLen==9 && connection->responseAduPos==0 && connection->state==MODBUS_CONNECTION_STATE_SEND;
  ensures \initialized(&connection->responseAdu[0 .. 8]) && \initialized(&connection->responseAduLen) && \initialized(&connection->responseAduPos) && \initialized(&connection->state);
 complete behaviors; disjoint behaviors;
*/
'''
for rel in [source,source[:-1]+'h']:
 old=(r/rel).read_text();i=old.index('error_t '+fn+'(');a=old.rfind('/*@',0,i);z=old.index('*/',a)+2;assert not old[z:i].strip();s=old[:a]+spec+old[i:];assert v.verify.tokens(old)==v.verify.tokens(s)
 for h in ['modbus_server_pdu','modbus_server_misc','modbus_debug']:s=s.replace('#include "modbus/'+h+'.h"','#include "'+str(view/'modbus'/(h+'.h'))+'"')
 (view/rel).write_text(s)
old=(r/'modbus/modbus_server_misc.h').read_text();s=old
for name in ['modbusServerGetResponsePdu','modbusServerFormatMbapHeader']:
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
body=r'''
 ModbusClientConnection connection;connection.requestAduPos=Frama_C_interval(0,6);connection.responseAduLen=123;connection.responseAduPos=42;connection.state=MODBUS_CONNECTION_STATE_CLOSED;connection.responseAdu[0]=0xAA;connection.responseAdu[6]=0xBB;connection.responseAdu[9]=0xCC;connection.responseAdu[259]=0xDD;
 ModbusFunctionCode functionCode=(ModbusFunctionCode)Frama_C_unsigned_int_interval(0,4294967295U);ModbusExceptionCode exceptionCode=(ModbusExceptionCode)Frama_C_unsigned_int_interval(0,4294967295U);
 error_t error=modbusServerFormatExceptionResp(&connection,functionCode,exceptionCode);
 /*@ assert short_result: error==ERROR_INVALID_LENGTH; */
 /*@ assert pdu_bytes: connection.responseAdu[7]==(uint8_t)(128|functionCode) && connection.responseAdu[8]==(uint8_t)exceptionCode; */
 /*@ assert short_frame: connection.responseAduLen==123 && connection.responseAduPos==42 && connection.state==MODBUS_CONNECTION_STATE_CLOSED && connection.responseAdu[0]==0xAA && connection.responseAdu[6]==0xBB && connection.responseAdu[9]==0xCC && connection.responseAdu[259]==0xDD; */
'''
if args.mode=='general':body+=r'''
 connection.requestAduPos=Frama_C_unsigned_long_long_interval(7,18446744073709551615ULL);connection.requestAdu[0]=0x12;connection.requestAdu[1]=0x34;connection.requestAdu[2]=0xAB;connection.requestAdu[3]=0xCD;connection.requestAdu[6]=0x55;
 error=modbusServerFormatExceptionResp(&connection,functionCode,exceptionCode);
 /*@ assert complete_result: error==NO_ERROR; */
 /*@ assert complete_bytes: connection.responseAdu[0]==0x12 && connection.responseAdu[1]==0x34 && connection.responseAdu[2]==0xAB && connection.responseAdu[3]==0xCD && connection.responseAdu[4]==0 && connection.responseAdu[5]==3 && connection.responseAdu[6]==0x55 && connection.responseAdu[7]==(uint8_t)(128|functionCode) && connection.responseAdu[8]==(uint8_t)exceptionCode; */
 /*@ assert complete_state: connection.responseAduLen==9 && connection.responseAduPos==0 && connection.state==MODBUS_CONNECTION_STATE_SEND; */
 /*@ assert complete_frame: connection.responseAdu[9]==0xCC && connection.responseAdu[259]==0xDD && connection.requestAdu[0]==0x12 && connection.requestAdu[1]==0x34 && connection.requestAdu[2]==0xAB && connection.requestAdu[3]==0xCD && connection.requestAdu[6]==0x55; */
'''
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
