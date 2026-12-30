"""Modbus event registration with actual TLS buffer-readiness bodies."""
import argparse,pathlib,json,sys,shlex,re,subprocess,csv,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v;import inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();view=w/'view';(view/'modbus').mkdir(parents=True);fn='modbusServerRegisterConnectionEvents';source='modbus/modbus_server_misc.c';profile=run/'modbus__modbus_server_misc.c';template=fn;target=profile/fn;helpers=['tlsIsTxReady','tlsIsRxReady'];tls=r.parent/'CycloneSSL/tls/tls.c'
T='connection->tlsContext';state='connection->state';active='1<=connection->state<=6';rx=T+'!=\\null && '+T+'->rxBufferLen>0';tx='('+T+'->transportProtocol==TLS_TRANSPORT_PROTOCOL_STREAM || '+T+'->transportProtocol==TLS_TRANSPORT_PROTOCOL_EAP) && '+T+'->txBufferPos<'+T+'->txBufferLen';poll='('+active+') && !(connection->state==2 && ('+rx+'))'
spec=r'''/*@
 requires \valid_read(&connection->state) && \initialized(&connection->state);
 requires connection->state==1 || connection->state==2 ==> \valid_read(&connection->tlsContext) && \initialized(&connection->tlsContext) && (connection->tlsContext==\null || \valid_read(connection->tlsContext));
 requires connection->state==1 && connection->tlsContext!=\null ==> \initialized(&connection->tlsContext->transportProtocol);
 requires connection->state==1 && connection->tlsContext!=\null && (connection->tlsContext->transportProtocol==TLS_TRANSPORT_PROTOCOL_STREAM || connection->tlsContext->transportProtocol==TLS_TRANSPORT_PROTOCOL_EAP) ==> \initialized(&connection->tlsContext->txBufferPos) && \initialized(&connection->tlsContext->txBufferLen);
 requires connection->state==2 && connection->tlsContext!=\null ==> \initialized(&connection->tlsContext->rxBufferLen);
'''
spec+=' requires '+poll+r' ==> \valid_read(&connection->socket) && \initialized(&connection->socket) && (connection->socket==\null || \object_pointer(connection->socket));'+'\n'
spec+=' requires '+poll+r' ==> \valid(&eventDesc->socket) && \valid(&eventDesc->eventMask);'+'\n'
spec+=' requires connection->state==2 && ('+rx+r') ==> \valid(&eventDesc->eventFlags) && \initialized(&eventDesc->eventFlags);'+'\n'+r' terminates \true; exits \false;'+'\n'
base='indirect:connection,indirect:connection->state';td=base+',indirect:'+T;ed=',indirect:eventDesc'
cases=[('idle','connection->state<1 || connection->state>6','',None),('connect_null',r'connection->state==1 && connection->tlsContext==\null',td,'SOCKET_EVENT_RX_READY'),('connect_tls',r'connection->state==1 && connection->tlsContext!=\null',td+',indirect:'+T+'->transportProtocol,indirect:'+T+'->txBufferPos,indirect:'+T+'->txBufferLen','('+tx+'?SOCKET_EVENT_TX_READY:SOCKET_EVENT_RX_READY)'),('receive_null',r'connection->state==2 && connection->tlsContext==\null',td,'SOCKET_EVENT_RX_READY'),('receive_empty',r'connection->state==2 && connection->tlsContext!=\null && connection->tlsContext->rxBufferLen==0',td+',indirect:'+T+'->rxBufferLen','SOCKET_EVENT_RX_READY'),('receive_ready','connection->state==2 && ('+rx+')',td+',indirect:'+T+'->rxBufferLen','FLAGS'),('other_poll','3<=connection->state<=6',base,'(connection->state<=4?SOCKET_EVENT_TX_READY:connection->state==5?SOCKET_EVENT_TX_SHUTDOWN:SOCKET_EVENT_RX_SHUTDOWN)')]
for name,cond,deps,mask in cases:
 spec+=' behavior '+name+':\n assumes '+cond+';\n'
 if mask is None:spec+=r' assigns \nothing;'+'\n';continue
 if mask=='FLAGS':
  spec+=r' assigns eventDesc->eventFlags \from eventDesc->eventFlags,'+deps+ed+';\n'+r' ensures eventDesc->eventFlags==(\old(eventDesc->eventFlags) | SOCKET_EVENT_RX_READY);'+'\n'+r' ensures \initialized(&eventDesc->eventFlags);'+'\n'
 else:
  spec+=r' assigns eventDesc->socket \from connection->socket,'+deps+ed+';\n'+r' assigns eventDesc->eventMask \from '+deps+ed+';\n'+r' ensures eventDesc->socket==\old(connection->socket);'+'\n ensures eventDesc->eventMask==\\old('+mask+');\n'+r' ensures \initialized(&eventDesc->socket) && \initialized(&eventDesc->eventMask);'+'\n'
spec+=' complete behaviors; disjoint behaviors;\n*/\n'
for rel in [source,source[:-1]+'h']:
 old=(r/rel).read_text();i=old.index('void '+fn+'(');a=old.rfind('/*@',0,i);z=old.index('*/',a)+2;assert not old[z:i].strip();s=old[:a]+spec+old[i:];assert v.verify.tokens(old)==v.verify.tokens(s);s=s.replace('#include "modbus/modbus_server_misc.h"','#include "'+str(view/'modbus/modbus_server_misc.h')+'"');(view/rel).write_text(s)
profileh=view/'profile.h';profileh.write_text('#include "core/net.h"\n#include "modbus/modbus_server.h"\n#include "'+str(view/'modbus/modbus_server_misc.h')+'"\n#if MODBUS_SERVER_TLS_SUPPORT != ENABLED || DTLS_SUPPORT != DISABLED\n#error Recorded TLS-enabled DTLS-disabled profile required\n#endif\n')
s=tls.read_text();parts=[]
for name in helpers:
 f=next(x for x in inventory.definitions(s) if x['name']==name);parts.append(s[f['start']:f['end']])
helper=view/'helpers.c';helper.write_text('#include "'+str(profileh)+'"\n'+'\n'.join(parts)+'\n');unit=w/'unit.c';unit.write_text('#include "'+str(helper)+'"\n#include "'+str(view/source)+'"\n')
an=shlex.split((profile/'native-command.txt').read_text());an.remove('-fsyntax-only');an[1:1]=['-E','-P'];old=subprocess.check_output(an);an[-1]=str(view/source);new=subprocess.check_output(an);assert old==new;an[-1]=str(unit);joined=subprocess.check_output(an,text=True);audit=[]
for name in helpers+[fn]:
 an[-1]=str(tls) if name in helpers else source;separate=subprocess.check_output(an,text=True);f1=next(x for x in inventory.definitions(joined) if x['name']==name);f2=next(x for x in inventory.definitions(separate) if x['name']==name);assert v.verify.tokens(joined[f1['start']:f1['end']])==v.verify.tokens(separate[f2['start']:f2['end']]);audit.append(name)
v.write_json(w/'source-audit.json',{'native_amalgamation_body_identity':audit,'tls_enabled':True,'dtls_enabled':False})
def ass(tag,terms):return ''.join('/*@ assert '+tag+'_'+str(i)+': '+term+'; */\n' for i,term in enumerate(terms))
body=''
for lo,hi in [(0,0),(7,2147483647),(2147483648,4294967295)]:
 body+='{ModbusClientConnection c;c.state=(ModbusConnectionState)Frama_C_unsigned_int_interval('+str(lo)+'U,'+str(hi)+'U);'+fn+'(&c,NULL);'+ass('idle_'+str(lo),[r'!\initialized(&c.socket) && !\initialized(&c.tlsContext)'])+'}\n'
for state in range(1,7):
 body+='{ModbusClientConnection c;SocketEventDesc e;Socket socket;c.state=(ModbusConnectionState)'+str(state)+';c.socket=&socket;'+('c.tlsContext=NULL;' if state in [1,2] else '')+fn+'(&c,&e);'+ass('plain_'+str(state),['e.socket==&socket','e.eventMask=='+('SOCKET_EVENT_RX_READY' if state<=2 else 'SOCKET_EVENT_TX_READY' if state<=4 else 'SOCKET_EVENT_TX_SHUTDOWN' if state==5 else 'SOCKET_EVENT_RX_SHUTDOWN'),r'!\initialized(&e.eventFlags) && !\initialized(&socket)']+([r'!\initialized(&c.tlsContext)'] if state>=3 else []))+'}\n'
for protocol in ['TLS_TRANSPORT_PROTOCOL_STREAM','TLS_TRANSPORT_PROTOCOL_EAP','TLS_TRANSPORT_PROTOCOL_DATAGRAM','2147483648U']:
 for ready in [False,True]:
  body+='{ModbusClientConnection c;SocketEventDesc e;TlsContext t;c.state=1;c.socket=NULL;c.tlsContext=&t;t.transportProtocol=(TlsTransportProtocol)'+protocol+';'
  if protocol in ['TLS_TRANSPORT_PROTOCOL_STREAM','TLS_TRANSPORT_PROTOCOL_EAP']:body+='t.txBufferPos='+('0' if ready else 'SIZE_MAX')+';t.txBufferLen=Frama_C_unsigned_long_long_interval('+('1' if ready else '0')+',SIZE_MAX);'
  body+=fn+'(&c,&e);'+ass('tls_'+protocol.replace('2147483648U','high')+'_'+str(int(ready)),['e.socket==NULL','e.eventMask=='+('SOCKET_EVENT_TX_READY' if ready and protocol in ['TLS_TRANSPORT_PROTOCOL_STREAM','TLS_TRANSPORT_PROTOCOL_EAP'] else 'SOCKET_EVENT_RX_READY'),r'!\initialized(&e.eventFlags) && !\initialized(&t.rxBufferLen)'])+'}\n'
for ready in [False,True]:
 body+='{ModbusClientConnection c;SocketEventDesc e;TlsContext t;c.state=2;c.tlsContext=&t;t.rxBufferLen='+('Frama_C_unsigned_long_long_interval(1,SIZE_MAX)' if ready else '0')+';'
 if ready:body+='e.eventFlags=Frama_C_unsigned_int_interval(0,4294967295U);uint_t flags=e.eventFlags;'
 else:body+='c.socket=NULL;'
 body+=fn+'(&c,&e);'+ass('rx_'+str(int(ready)),(['e.eventFlags==(flags|SOCKET_EVENT_RX_READY)',r'!\initialized(&e.socket) && !\initialized(&e.eventMask) && !\initialized(&c.socket)'] if ready else ['e.socket==NULL && e.eventMask==SOCKET_EVENT_RX_READY',r'!\initialized(&e.eventFlags)'])+[r'!\initialized(&t.transportProtocol) && !\initialized(&t.txBufferPos)'])+'}\n'
body+='{static const ModbusClientConnection c={.state=3,.socket=NULL};SocketEventDesc e;'+fn+'((ModbusClientConnection*)&c,&e);'+ass('readonly',['e.socket==NULL && e.eventMask==SOCKET_EVENT_TX_READY'])+'}\n'
body+=r'/*@ assert deliberately_false: \false; */'+'\n';entry=w/'entry.c';entry.write_text('#include "'+str(unit)+'"\n#include <__fc_builtin.h>\nvoid proofEvaGeneratedEntry(void){\n'+body+'}\n')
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
