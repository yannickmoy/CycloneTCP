"""Modbus server entry/resource-free paths in the original TLS-enabled no-RTOS profile."""
import argparse,pathlib,json,sys,shlex,re,subprocess,csv,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v;import inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--function',choices=['Start','Stop','ShutdownConnection','CloseConnection'],required=True);p.add_argument('--callee',choices=['socketClose']);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();view=w/'view';(view/'modbus').mkdir(parents=True);(view/'core').mkdir();kind=args.function;fn='modbusServer'+kind;transport=kind.endswith('Connection');source='modbus/modbus_server'+('_transport' if transport else '')+'.c';profile=run/source.replace('/','__');template='modbusServerShutdownConnection' if transport else 'modbusServerStart';target=profile/template;helpers=['socketShutdown'] if kind=='ShutdownConnection' else ['osCreateTask'] if kind=='Start' else [];socketnames=(['socketShutdown'] if kind=='ShutdownConnection' else ['socketClose'] if kind=='Stop' else [])
specs={
'Start':r'''/*@
 requires context!=\null ==> \valid_read(&context->running) && \initialized(&context->running);
 requires context!=\null ==> context->running!=0;
 terminates \true; exits \false;
 assigns \result \from indirect:context,indirect:context->running;
 ensures \result==(context==\null?ERROR_INVALID_PARAMETER:ERROR_ALREADY_RUNNING);
*/
''',
'Stop':r'''/*@
 requires context!=\null ==> \valid_read(context) && \initialized(&context->running);
 requires context!=\null && context->running!=0 ==> \valid(&context->socket) && \initialized(&context->socket) && context->socket==\null;
 requires context!=\null && context->running!=0 ==> (\forall integer j;0<=j<MODBUS_SERVER_MAX_CONNECTIONS ==> \initialized(&context->connection[j].state) && context->connection[j].state==MODBUS_CONNECTION_STATE_CLOSED);
 terminates \true; exits \false;
 ensures context!=\null ==> context->running==\old(context->running) && \initialized(&context->running);
 behavior invalid:
 assumes context==\null;
 assigns \result \from indirect:context;
 ensures \result==ERROR_INVALID_PARAMETER;
 behavior inactive:
 assumes context!=\null && context->running==0;
 assigns \result \from indirect:context,indirect:context->running;
 ensures \result==NO_ERROR;
 behavior active:
 assumes context!=\null && context->running!=0;
 assigns context->socket,\result \from indirect:context,indirect:context->running,indirect:context->socket,indirect:context->connection[0 .. MODBUS_SERVER_MAX_CONNECTIONS - 1].state;
 ensures \result==NO_ERROR && context->socket==\null && \initialized(&context->socket);
 complete behaviors; disjoint behaviors;
*/
''',
'CloseConnection':r'''/*@
 requires \valid_read(connection) && \valid(&connection->state);
 requires \initialized(&connection->context) && \object_pointer(connection->context) && \valid_read(&connection->context->closeCallback) && \initialized(&connection->context->closeCallback);
 requires connection->context->closeCallback==\null;
 requires \initialized(&connection->socket) && connection->socket==\null;
 requires \initialized(&connection->tlsContext) && connection->tlsContext==\null;
 terminates \true; exits \false;
 assigns connection->state \from indirect:connection,indirect:connection->context,indirect:connection->context->closeCallback,indirect:connection->socket,indirect:connection->tlsContext;
 ensures connection->state==MODBUS_CONNECTION_STATE_CLOSED && \initialized(&connection->state);
*/
''',
'ShutdownConnection':r'''/*@
 requires \valid_read(connection) && \initialized(&connection->state);
 requires connection->state!=MODBUS_CONNECTION_STATE_SHUTDOWN_TLS;
 requires connection->state==MODBUS_CONNECTION_STATE_RECEIVE || connection->state==MODBUS_CONNECTION_STATE_SHUTDOWN_TX ==> \valid(&connection->state);
 requires connection->state==MODBUS_CONNECTION_STATE_RECEIVE ==> \initialized(&connection->tlsContext) && (connection->tlsContext==\null || \object_pointer(connection->tlsContext));
 requires connection->state==MODBUS_CONNECTION_STATE_SHUTDOWN_TX || (connection->state==MODBUS_CONNECTION_STATE_RECEIVE && connection->tlsContext==\null) ==> \initialized(&connection->socket) && connection->socket==\null;
 terminates \true; exits \false;
 behavior wrong:
 assumes connection->state!=MODBUS_CONNECTION_STATE_RECEIVE && connection->state!=MODBUS_CONNECTION_STATE_SHUTDOWN_TX;
 assigns \result \from indirect:connection,indirect:connection->state;
 ensures \result==ERROR_WRONG_STATE;
 ensures connection->state==\old(connection->state) && \initialized(&connection->state);
 behavior receive_tls:
 assumes connection->state==MODBUS_CONNECTION_STATE_RECEIVE && connection->tlsContext!=\null;
 assigns connection->state,\result \from indirect:connection,indirect:connection->state,indirect:connection->tlsContext;
 ensures \result==NO_ERROR && connection->state==MODBUS_CONNECTION_STATE_SHUTDOWN_TLS;
 ensures \initialized(&connection->state);
 behavior receive_plain:
 assumes connection->state==MODBUS_CONNECTION_STATE_RECEIVE && connection->tlsContext==\null;
 assigns connection->state,\result \from indirect:connection,indirect:connection->state,indirect:connection->tlsContext,indirect:connection->socket;
 ensures \result==ERROR_INVALID_PARAMETER && connection->state==MODBUS_CONNECTION_STATE_SHUTDOWN_TX;
 ensures \initialized(&connection->state);
 behavior shutdown_tx:
 assumes connection->state==MODBUS_CONNECTION_STATE_SHUTDOWN_TX;
 assigns connection->state,\result \from indirect:connection,indirect:connection->state,indirect:connection->socket;
 ensures \result==ERROR_INVALID_PARAMETER && connection->state==MODBUS_CONNECTION_STATE_SHUTDOWN_RX;
 ensures \initialized(&connection->state);
 complete behaviors; disjoint behaviors;
*/
'''}
spec=specs[kind]
def change(s,name,contract):
 i=s.index(('void ' if name in ['modbusServerCloseConnection','socketClose'] else 'error_t ')+name+'(');a=s.rfind('/*@',0,i);z=s.index('*/',a)+2;a=i if s[z:i].strip() else a;return s[:a]+contract+s[i:]
rels=set([source,source[:-1]+'h','modbus/modbus_server.h','modbus/modbus_server_transport.h'])
if socketnames:rels|={'core/socket.h','core/net.h'}
for rel in sorted(rels):
 old=(r/rel).read_text();s=old
 if rel in [source,source[:-1]+'h']:s=change(s,fn,spec)
 if rel=='core/net.h':s=s.replace('#include \"dhcp/dhcp_client.h\"','#include \"'+str(view/'core/socket.h')+'\"\n#include \"dhcp/dhcp_client.h\"')
 if rel=='core/socket.h':
  for name in socketnames:s=change(s,name,'/* Actual helper body is analyzed. */\n')
 if rel==source:
  f=next(x for x in inventory.definitions(s) if x['name']==fn);body=s[f['body_start']:f['end']]
  if kind=='Start':mark='   //Start of exception handling block';body=body.replace(mark,'   /*@ assert excluded_start: \\false; */\n'+mark)
  if kind=='Stop':
   mark='      for(i = 0; i < MODBUS_SERVER_MAX_CONNECTIONS; i++)';inv=r'''      /*@
      loop invariant 0<=i<=MODBUS_SERVER_MAX_CONNECTIONS;
      loop invariant context->running==\at(context->running,Pre) && context->running!=0;
      loop invariant context->socket==\null;
      loop invariant \forall integer j;0<=j<MODBUS_SERVER_MAX_CONNECTIONS ==> \initialized(&context->connection[j].state) && context->connection[j].state==MODBUS_CONNECTION_STATE_CLOSED;
      loop assigns i;
      loop variant MODBUS_SERVER_MAX_CONNECTIONS-i;
      */
''';assert body.count(mark)==1;body=body.replace(mark,inv+mark);mark='            //Close client connection';body=body.replace(mark,'            /*@ assert excluded_active_connection: \\false; */\n'+mark)
  if kind=='ShutdownConnection':mark='      //Gracefully close TLS session';body=body.replace(mark,'      /*@ assert excluded_tls_shutdown: \\false; */\n'+mark)
  s=s[:f['body_start']]+body+s[f['end']:]
 assert v.verify.tokens(old)==v.verify.tokens(s.replace('#include \"'+str(view/'core/socket.h')+'\"\n','')) if rel=='core/net.h' else v.verify.tokens(old)==v.verify.tokens(s)
 for h in ['modbus_server','modbus_server_transport']:s=s.replace('#include "modbus/'+h+'.h"','#include "'+str(view/'modbus'/(h+'.h'))+'"')
 if socketnames:s=s.replace('#include "core/socket.h"','#include "'+str(view/'core/socket.h')+'"')
 (view/rel).write_text(s)
profileh=view/'profile.h';profileh.write_text('#include "'+(str(view/'core/net.h') if socketnames else 'core/net.h')+'"\n#include "'+str(view/'modbus/modbus_server.h')+'"\n#include "'+str(view/'modbus/modbus_server_transport.h')+'"\n#if MODBUS_SERVER_TLS_SUPPORT != ENABLED || NET_RTOS_SUPPORT != DISABLED || TCP_SUPPORT != ENABLED\n#error Recorded TLS-enabled no-RTOS TCP profile required\n#endif\n')
parts=[]
if socketnames:
 s=(r/'core/socket.c').read_text();prefix=s[:s.index('//Default socket message')].replace('#include "core/socket.h"','#include "'+str(view/'core/socket.h')+'"')
 for name in socketnames:
  f=next(x for x in inventory.definitions(s) if x['name']==name);parts.append(s[f['start']:f['end']])
else:prefix='#include "'+str(profileh)+'"\n'
helper=view/'helpers.c';helper.write_text(prefix+'\n'.join(parts)+'\n')
if kind=='Start':
 ss=(r.parent/'Common/os_port_none.c').read_text();f=next(x for x in inventory.definitions(ss) if x['name']=='osCreateTask');helper.write_text(helper.read_text()+ss[f['start']:f['end']]+'\n')
if kind=='Stop':
 c=r'''/*@
 requires socket==\null;
 terminates \true; exits \false;
 assigns \nothing;
*/
'''
 for pp in [helper,view/'core/socket.h']:
  s=pp.read_text();i=s.index('void socketClose(');pp.write_text(s[:i]+c+s[i:])
unit=w/'unit.c';unit.write_text('#include "'+str(profileh)+'"\n#include "'+str(helper)+'"\n#undef TRACE_LEVEL\n#include "'+str(view/source)+'"\n')
a=shlex.split((profile/'native-command.txt').read_text());a.remove('-fsyntax-only');a[1:1]=['-E','-P'];old=subprocess.check_output(a);a[-1]=str(view/source);new=subprocess.check_output(a);assert old==new;a[-1]=str(unit);joined=subprocess.check_output(a,text=True);audit=[]
for name in socketnames+(['osCreateTask'] if kind=='Start' else [])+[fn]:
 a[-1]=str(r.parent/'Common/os_port_none.c') if name=='osCreateTask' else 'core/socket.c' if name in socketnames else source;separate=subprocess.check_output(a,text=True);f1=next(x for x in inventory.definitions(joined) if x['name']==name);f2=next(x for x in inventory.definitions(separate) if x['name']==name);assert v.verify.tokens(joined[f1['start']:f1['end']])==v.verify.tokens(separate[f2['start']:f2['end']]);audit.append(name)
v.write_json(w/'source-audit.json',{'native_amalgamation_body_identity':audit,'tls_enabled':True,'rtos_enabled':False})
def ass(tag,terms):return ''.join('/*@ assert '+tag+'_'+str(i)+': '+term+'; */\n' for i,term in enumerate(terms))
body=''
if kind in ['Start','Stop']:
 body+='{error_t e='+fn+'(NULL);'+ass('null',['e==ERROR_INVALID_PARAMETER'])+'}\n'
 if kind=='Start':
  for lo,hi in [(-2147483648,-1),(1,2147483647)]:
   body+='{ModbusServerContext c;c.running=Frama_C_int_interval('+str(lo)+','+str(hi)+');int running=c.running;error_t e='+fn+'(&c);'+ass('running_'+str(lo).replace('-','m'),['e==ERROR_ALREADY_RUNNING','c.running==running',r'!\initialized(&c.socket) && !\initialized(&c.stop)'])+'}\n'
  body+='{static const ModbusServerContext c={.running=-1};error_t e='+fn+'((ModbusServerContext*)&c);'+ass('readonly',['e==ERROR_ALREADY_RUNNING'])+'}\n'
 else:
  body+='{ModbusServerContext c;c.running=0;error_t e='+fn+'(&c);'+ass('inactive',['e==NO_ERROR && c.running==0',r'!\initialized(&c.socket) && !\initialized(&c.stop)'])+'}\n'
  body+='{static const ModbusServerContext c={.running=0};error_t e='+fn+'((ModbusServerContext*)&c);'+ass('readonly',['e==NO_ERROR'])+'}\n'
  for lo,hi in [(-2147483648,-1),(1,2147483647)]:
   body+='{ModbusServerContext c;c.running=Frama_C_int_interval('+str(lo)+','+str(hi)+');int running=c.running;c.socket=NULL;'
   # Explicit fixed-profile initialization, with compile-time binding to actual capacity.
   body+='\n_Static_assert(MODBUS_SERVER_MAX_CONNECTIONS==2,"recorded capacity");c.connection[0].state=0;c.connection[1].state=0;error_t e='+fn+'(&c);'+ass('active_'+str(lo).replace('-','m'),['e==NO_ERROR && c.running==running','c.socket==NULL',r'!\initialized(&c.stop) && !\initialized(&c.connection[0].socket) && !\initialized(&c.connection[1].context)'])+'}\n'
elif kind=='CloseConnection':
 for embed in [False,True]:
  body+='{ModbusServerContext owner;'+('ModbusClientConnection *c=&owner.connection[0];' if embed else 'ModbusClientConnection conn;ModbusClientConnection *c=&conn;')+'owner.closeCallback=NULL;c->context=&owner;c->socket=NULL;c->tlsContext=NULL;'+fn+'(c);'+ass('close_'+str(int(embed)),['c->state==0 && \\initialized(&c->state)','c->context==&owner && c->socket==NULL && c->tlsContext==NULL',r'!\initialized(&c->requestAduLen) && !\initialized(&owner.running)'])+'}\n'
 body+='{static const ModbusServerContext owner={.closeCallback=NULL};ModbusClientConnection c;c.context=(ModbusServerContext*)&owner;c.socket=NULL;c.tlsContext=NULL;'+fn+'(&c);'+ass('readonly_owner',['c.state==0'])+'}\n'
else:
 for lo,hi in [(0,1),(3,3),(6,2147483647),(2147483648,4294967295)]:
  body+='{ModbusClientConnection c;c.state=(ModbusConnectionState)Frama_C_unsigned_int_interval('+str(lo)+'U,'+str(hi)+'U);ModbusConnectionState st=c.state;error_t e='+fn+'(&c);'+ass('wrong_'+str(lo),['e==ERROR_WRONG_STATE && c.state==st',r'!\initialized(&c.socket) && !\initialized(&c.tlsContext) && !\initialized(&c.context)'])+'}\n'
 body+='{static const ModbusClientConnection c={.state=3};error_t e='+fn+'((ModbusClientConnection*)&c);'+ass('readonly',['e==ERROR_WRONG_STATE'])+'}\n'
 for state in [2,5]:
  body+='{ModbusClientConnection c;c.state=(ModbusConnectionState)'+str(state)+';c.socket=NULL;'+('c.tlsContext=NULL;' if state==2 else '')+'error_t e='+fn+'(&c);'+ass('plain_'+str(state),['e==ERROR_INVALID_PARAMETER && c.state=='+str(5 if state==2 else 6),r'!\initialized(&c.context) && !\initialized(&c.requestAduLen)']+([r'!\initialized(&c.tlsContext)'] if state==5 else []))+'}\n'
 body+='{ModbusClientConnection c;TlsContext tls;c.state=2;c.tlsContext=&tls;error_t e='+fn+'(&c);'+ass('tls_transition',['e==NO_ERROR && c.state==4',r'!\initialized(&tls) && !\initialized(&c.socket) && !\initialized(&c.context)'])+'}\n'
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
   rows=[x for x in csv.DictReader((w/mode/'properties.csv').open(),delimiter='\t') if x['function'] in [fn,'proofEvaGeneratedEntry']];v.write_json(w/mode/'properties.json',rows);print(mode,collections.Counter(x['status'] for x in rows),flush=True)
  if (w/mode/'report.json').exists():
   g=json.load((w/mode/'report.json').open());assert g;assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(w/mode/'command.log').read_text())==[str(len(g))];print(mode,sum(x['passed'] for x in g),len(g),flush=True)
   for x in g:
    if not x['passed']:print(x['goal'],flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);status['inputs_unchanged']=before==after;v.write_json(w/'status.json',status);assert before==after
