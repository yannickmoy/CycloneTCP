"""Resource-free Modbus event handling, with actual clock and separately checked transport summaries."""
import argparse,pathlib,json,sys,shlex,re,subprocess,csv,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v;import inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--callee',choices=['modbusServerReceiveData','modbusServerShutdownConnection','modbusServerCloseConnection']);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();view=w/'view';(view/'modbus').mkdir(parents=True);(view/'core').mkdir();fn='modbusServerProcessConnectionEvents';source='modbus/modbus_server_misc.c';profile=run/'modbus__modbus_server_misc.c';template=fn;target=profile/fn;modular=['modbusServerReceiveData','modbusServerShutdownConnection','modbusServerCloseConnection'];helpers=['osGetSystemTime','socketShutdown','socketReceive','socketReceiveFrom'];clock=r.parent/'Common/os_port_none.c'
spec=r'''/*@
 requires \valid_read(connection) && \valid(&connection->state) && \valid(&connection->timestamp);
 requires \initialized(&connection->state) && connection->state!=1 && connection->state!=4;
 requires \initialized(&connection->socket) && connection->socket==\null && \initialized(&connection->tlsContext) && connection->tlsContext==\null;
 requires \initialized(&connection->context) && \object_pointer(connection->context) && \valid_read(&connection->context->closeCallback) && \initialized(&connection->context->closeCallback) && connection->context->closeCallback==\null;
 requires \initialized(&systemTicks);
 requires connection->state==2 ==> \initialized(&connection->requestAduPos);
 requires connection->state==2 && connection->requestAduPos>=7 ==> \initialized(&connection->requestAduLen) && connection->requestAduPos<connection->requestAduLen && connection->requestAduPos<=MODBUS_MAX_ADU_SIZE;
 requires connection->state==3 ==> \initialized(&connection->responseAduPos) && \initialized(&connection->responseAduLen) && connection->responseAduPos>=connection->responseAduLen;
 terminates \true; exits \false;
 assigns connection->timestamp \from systemTicks,indirect:connection;
 assigns connection->state \from indirect:connection,indirect:connection->state,indirect:connection->context,indirect:connection->context->closeCallback,indirect:connection->socket,indirect:connection->tlsContext,indirect:connection->requestAduPos,indirect:connection->requestAduLen,indirect:connection->responseAduPos,indirect:connection->responseAduLen;
 ensures connection->state==MODBUS_CONNECTION_STATE_CLOSED;
 ensures \initialized(&connection->state) && \initialized(&connection->timestamp);
*/
'''
contracts={'modbusServerReceiveData':r'''/*@
 requires \valid_read(connection);
 requires \initialized(&connection->socket) && connection->socket==\null && \initialized(&connection->tlsContext) && connection->tlsContext==\null;
 requires received!=\null ==> \valid(received);
 terminates \true; exits \false;
 behavior no_output:
 assumes received==\null;
 assigns \result \from indirect:connection,indirect:connection->socket,indirect:connection->tlsContext;
 ensures \result==ERROR_INVALID_PARAMETER;
 behavior output:
 assumes received!=\null;
 assigns \result \from indirect:connection,indirect:connection->socket,indirect:connection->tlsContext;
 assigns *received \from indirect:received,indirect:connection,indirect:connection->tlsContext;
 ensures \result==ERROR_INVALID_PARAMETER;
 ensures *received==0 && \initialized(received);
 complete behaviors; disjoint behaviors;
*/
''','modbusServerShutdownConnection':r'''/*@
 requires \valid_read(connection) && \valid(&connection->state);
 requires \initialized(&connection->state) && connection->state==MODBUS_CONNECTION_STATE_SHUTDOWN_TX;
 requires \initialized(&connection->socket) && connection->socket==\null;
 terminates \true; exits \false;
 assigns connection->state,\result \from indirect:connection,indirect:connection->state,indirect:connection->socket;
 ensures \result==ERROR_INVALID_PARAMETER && connection->state==MODBUS_CONNECTION_STATE_SHUTDOWN_RX;
 ensures \initialized(&connection->state);
*/
''','modbusServerCloseConnection':r'''/*@
 requires \valid_read(connection) && \valid(&connection->state);
 requires \initialized(&connection->context) && \object_pointer(connection->context) && \valid_read(&connection->context->closeCallback) && \initialized(&connection->context->closeCallback);
 requires connection->context->closeCallback==\null;
 requires \initialized(&connection->socket) && connection->socket==\null;
 requires \initialized(&connection->tlsContext) && connection->tlsContext==\null;
 terminates \true; exits \false;
 assigns connection->state \from indirect:connection,indirect:connection->context,indirect:connection->context->closeCallback,indirect:connection->socket,indirect:connection->tlsContext;
 ensures connection->state==MODBUS_CONNECTION_STATE_CLOSED && \initialized(&connection->state);
*/
'''}
def change(s,name,contract):
 i=s.index(('void ' if name in [fn,'modbusServerCloseConnection'] else 'error_t ')+name+'(');a=s.rfind('/*@',0,i);z=s.index('*/',a)+2;assert not s[z:i].strip();return s[:a]+contract+s[i:]
for rel in [source,source[:-1]+'h','modbus/modbus_server_transport.c','modbus/modbus_server_transport.h','core/socket.h','core/net.h']:
 old=(r/rel).read_text();s=old
 if rel in [source,source[:-1]+'h']:s=change(s,fn,spec)
 elif rel in ['modbus/modbus_server_transport.c','modbus/modbus_server_transport.h']:
  for name,c in contracts.items():s=change(s,name,c)
 elif rel=='core/socket.h':
  for name in helpers[1:]:s=change(s,name,'/* Actual helper body is analyzed. */\n')
 if rel==source:
  f=next(x for x in inventory.definitions(s) if x['name']==fn);body=s[f['body_start']:f['end']]
  for mark,label in [('      //Perform TLS handshake','excluded_handshake'),('         //Send more data','excluded_live_send')]:assert body.count(mark)==1;body=body.replace(mark,'      /*@ assert '+label+r': \false; */'+'\n'+mark)
  s=s[:f['body_start']]+body+s[f['end']:]
 assert v.verify.tokens(old)==v.verify.tokens(s)
 if rel=='core/net.h':s=s.replace('#include "dhcp/dhcp_client.h"','#include "'+str(view/'core/socket.h')+'"\n#include "dhcp/dhcp_client.h"')
 for h in ['modbus_server_misc','modbus_server_transport']:s=s.replace('#include "modbus/'+h+'.h"','#include "'+str(view/'modbus'/(h+'.h'))+'"')
 s=s.replace('#include "core/socket.h"','#include "'+str(view/'core/socket.h')+'"');(view/rel).write_text(s)
profileh=view/'profile.h';profileh.write_text('#include "'+str(view/'core/net.h')+'"\n#include "modbus/modbus_server.h"\n#include "'+str(view/'modbus/modbus_server_misc.h')+'"\n#include "'+str(view/'modbus/modbus_server_transport.h')+'"\n#if MODBUS_SERVER_TLS_SUPPORT != ENABLED || MODBUS_SERVER_DIAG_SUPPORT != DISABLED || NET_RTOS_SUPPORT != DISABLED\n#error Recorded TLS-enabled diagnostics-disabled no-RTOS profile required\n#endif\n')
s=(r/'core/socket.c').read_text();prefix=s[:s.index('//Default socket message')].replace('#include "core/socket.h"','#include "'+str(view/'core/socket.h')+'"');parts=[]
for name in helpers[1:]:
 f=next(x for x in inventory.definitions(s) if x['name']==name);parts.append(s[f['start']:f['end']])
sockets=view/'socket_helpers.c';sockets.write_text(prefix+'\n'.join(parts)+'\n');s=(view/'modbus/modbus_server_transport.c').read_text();parts=[]
for name in modular:
 f=next(x for x in inventory.definitions(s) if x['name']==name);parts.append(contracts[name]+s[f['start']:f['end']])
transport=view/'transport_helpers.c';transport.write_text('#define TRACE_LEVEL MODBUS_TRACE_LEVEL\n#include "'+str(profileh)+'"\n#include "debug.h"\n'+'\n'.join(parts)+'\n');unit=w/'unit.c';unit.write_text('#include "'+str(profileh)+'"\n#include "'+str(sockets)+'"\n#undef TRACE_LEVEL\n#include "'+str(transport)+'"\n#include "'+str(view/source)+'"\n#undef TRACE_LEVEL\n#include "'+str(clock)+'"\n')
an=shlex.split((profile/'native-command.txt').read_text());an.remove('-fsyntax-only');an[1:1]=['-E','-P'];old=subprocess.check_output(an);an[-1]=str(view/source);new=subprocess.check_output(an);assert old==new;an[-1]=str(unit);joined=subprocess.check_output(an,text=True);audit=[]
for name in helpers+modular+[fn]:
 an[-1]=str(clock) if name=='osGetSystemTime' else 'modbus/modbus_server_transport.c' if name in modular else source if name==fn else 'core/socket.c';separate=subprocess.check_output(an,text=True);f1=next(x for x in inventory.definitions(joined) if x['name']==name);f2=next(x for x in inventory.definitions(separate) if x['name']==name);assert v.verify.tokens(joined[f1['start']:f1['end']])==v.verify.tokens(separate[f2['start']:f2['end']]);audit.append(name)
v.write_json(w/'source-audit.json',{'native_amalgamation_body_identity':audit,'tls_enabled':True,'diagnostics_enabled':False,'rtos_enabled':False})
def ass(tag,terms):return ''.join('/*@ assert '+tag+'_'+str(i)+': '+term+'; */\n' for i,term in enumerate(terms))
body='systemTicks=Frama_C_unsigned_int_interval(0,4294967295U);\n'
common='c.context=&owner;c.socket=NULL;c.tlsContext=NULL;owner.closeCallback=NULL;'
for lo,hi in [(0,0),(5,6),(7,2147483647),(2147483648,4294967295)]:
 body+='{ModbusServerContext owner;ModbusClientConnection c;'+common+'c.state=(ModbusConnectionState)Frama_C_unsigned_int_interval('+str(lo)+'U,'+str(hi)+'U);'+fn+'(&c);'+ass('wrong_'+str(lo),['c.state==0 && \\initialized(&c.timestamp)',r'!\initialized(&c.requestAduPos) && !\initialized(&c.responseAduLen) && !\initialized(&owner.running)'])+'}\n'
for n in range(3):
 body+='{ModbusServerContext owner;ModbusClientConnection c;'+common+'c.state=3;'
 if n==0:body+='c.responseAduPos=42;c.responseAduLen=42;'
 elif n==1:body+='c.responseAduPos=SIZE_MAX;c.responseAduLen=Frama_C_unsigned_long_long_interval(0,SIZE_MAX);'
 else:body+='c.responseAduLen=0;c.responseAduPos=Frama_C_unsigned_long_long_interval(0,SIZE_MAX);'
 body+='size_t pos=c.responseAduPos,len=c.responseAduLen;'+fn+'(&c);'+ass('drained_'+str(n),['c.state==0 && \\initialized(&c.timestamp)','c.responseAduPos==pos && c.responseAduLen==len',r'!\initialized(&c.requestAduLen) && !\initialized(&c.responseAdu[0])'])+'}\n'
for n in range(3):
 body+='{ModbusServerContext owner;ModbusClientConnection c;'+common+'c.state=2;'
 if n==0:body+='c.requestAduPos=Frama_C_unsigned_long_long_interval(0,6);'
 elif n==1:body+='c.requestAduPos=7;c.requestAduLen=Frama_C_unsigned_long_long_interval(8,SIZE_MAX);'
 else:body+='c.requestAduPos=MODBUS_MAX_ADU_SIZE;c.requestAduLen=Frama_C_unsigned_long_long_interval(MODBUS_MAX_ADU_SIZE+1,SIZE_MAX);'
 body+='size_t pos=c.requestAduPos;'+fn+'(&c);'+ass('receive_'+str(n),['c.state==0 && \\initialized(&c.timestamp)','c.requestAduPos==pos',r'!\initialized(&c.responseAduLen) && !\initialized(&c.requestAdu[0])']+([r'!\initialized(&c.requestAduLen)'] if n==0 else []))+'}\n'
body+='{ModbusServerContext owner;ModbusClientConnection *c=&owner.connection[0];owner.closeCallback=NULL;c->context=&owner;c->socket=NULL;c->tlsContext=NULL;c->state=6;'+fn+'(c);'+ass('embedded',['c->state==0 && \\initialized(&c->timestamp)',r'!\initialized(&owner.running) && !\initialized(&c->requestAduLen)'])+'}\n'
body+='{static const ModbusServerContext owner={.closeCallback=NULL};ModbusClientConnection c;c.context=(ModbusServerContext*)&owner;c.socket=NULL;c.tlsContext=NULL;c.state=0;'+fn+'(&c);'+ass('readonly_owner',['c.state==0 && \\initialized(&c.timestamp)'])+'}\n'
body+=r'/*@ assert deliberately_false: \false; */'+'\n';entry=w/'entry.c';entry.write_text('#include "'+str(unit)+'"\n#include <__fc_builtin.h>\nvoid proofEvaGeneratedEntry(void){\n'+body+'}\n')
if args.callee:fn=args.callee
wp_src=target/'command.txt';a=shlex.split(wp_src.read_text());a[a.index(source)]=str(unit);a=[x for x in a if not x.endswith('/interfaces/callee-contracts.c') and x!='-wp-split'];a[a.index('-wp-prover')+1]='alt-ergo,z3,cvc5';i=a.index('-wp-strategy');del a[i:i+2];a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(w/'independent/report.json');a[a.index('-wp-session')+1]=str(w/'independent/session')
if '-wp-no-pruning' in a:a[a.index('-wp-no-pruning')]='-wp-pruning'
a[a.index('-wp-no-init-const')]='-wp-init-const';a[a.index('-wp-fct')+1]=fn;a[a.index('-rte-initialized')+1]=fn
if '-wp-model' in a:i=a.index('-wp-model');del a[i:i+2]
a+=['-wp-no-filter-init','-wp-print','-wp-model','Typed']
eva_src=target/('eva/'+template+'/command.txt');ev=shlex.split(eva_src.read_text());ev=[str(entry) if x.endswith('/entry.c') else x for x in ev];ev=[x for x in ev if not x.endswith('/interfaces/callee-contracts.c')];ev[ev.index('-rte-select')+1]=fn;ev[ev.index('-rte-initialized')+1]=fn;ev[ev.index('-report-csv')+1]=str(w/'eva/properties.csv');ev[ev.index('-save')+1]=str(w/'eva/eva.sav');i=ev.index('-eva');ev[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns']
if helpers:
 a[a.index('-then'):a.index('-then')]=['-inline-calls',','.join(helpers),'-generated-spec-mode','safe'];ev[ev.index('-main'):ev.index('-main')]=['-inline-calls',','.join(helpers),'-generated-spec-mode','safe']
a=[x+' -include '+str(profileh) if x.startswith('-cpp-extra-args=') else x for x in a];ev=[x+' -include '+str(profileh) if x.startswith('-cpp-extra-args=') else x for x in ev]
extra={unit,wp_src,eva_src,entry,pathlib.Path(__file__),run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h',profile/'native-command.txt'}|set(view.rglob('*.[ch]'))|set(pathlib.Path('/opt/frama-c/share/frama-c/share/libc').rglob('*.h'));before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);status={}
try:
 c=['-no-eva','-lib-entry','-wp-why3-config',str(run/'why3.conf')]+a[a.index('-wp'):];c.remove('-wp-rte');c.remove('-wp-print');c[c.index('-wp-fct')+1]=fn+',proofEvaGeneratedEntry';c[c.index('-wp-report-json')+1]=str(w/'combined/report.json');c[c.index('-wp-session')+1]=str(w/'combined/session');c+=['-then','-report','-report-csv',str(w/'combined/properties.csv')]
 for mode,cmd in ([('independent',a)] if args.callee else [('eva',ev),('independent',a),('combined',ev+['-then']+c)]):
  try:v.command_run(cmd,w/mode,timeout=180)
  except (RuntimeError,subprocess.TimeoutExpired) as e:status[mode]=str(e)
  if (w/mode/'properties.csv').exists():
   rows=[x for x in csv.DictReader((w/mode/'properties.csv').open(),delimiter='\t') if x['function'] in [fn,'proofEvaGeneratedEntry']+modular];v.write_json(w/mode/'properties.json',rows);print(mode,collections.Counter(x['status'] for x in rows),flush=True)
  if (w/mode/'report.json').exists():
   g=json.load((w/mode/'report.json').open());assert g;assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(w/mode/'command.log').read_text())==[str(len(g))];print(mode,sum(x['passed'] for x in g),len(g),flush=True)
   for x in g:
    if not x['passed']:print(x['goal'],flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);status['inputs_unchanged']=before==after;v.write_json(w/'status.json',status);assert before==after
