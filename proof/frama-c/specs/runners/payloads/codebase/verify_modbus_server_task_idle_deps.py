"""Idle server task and NULL-socket polling, with separately verified actual helpers."""
import argparse,pathlib,json,sys,shlex,re,subprocess,csv,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v;import inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--target',choices=['task','poll','tick'],default='task');args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();view=w/'view';(view/'modbus').mkdir(parents=True);(view/'core').mkdir();source='modbus/modbus_server.c';profile=run/'modbus__modbus_server.c';template='modbusServerTask';target=profile/template;fn={'task':template,'poll':'socketPoll','tick':'modbusServerTick'}[args.target];helpers=['osCreateEvent','osWaitForEvent','osResetEvent','osDeleteEvent','osDeleteTask','osGetSystemTime'];clock=r.parent/'Common/os_port_none.c'
closed=r'\forall integer k; 0<=k<MODBUS_SERVER_MAX_CONNECTIONS ==> \initialized(&context->connection[k].state) && context->connection[k].state==MODBUS_CONNECTION_STATE_CLOSED'
base=r''' requires \valid_read(context);
 requires CLOSED;
 requires \initialized(&context->tickCallback) && context->tickCallback==\null;
 requires \initialized(&systemTicks);
'''.replace('CLOSED',closed)
contracts={'modbusServerTask': '/*@\n'+base+r'''
 requires \valid(&context->event) && \initialized(&context->event);
 requires \initialized(&context->socket) && context->socket==\null;
 requires \initialized(&context->stop);
 requires context->stop!=0 ==> \valid(&context->running);
 terminates \true; exits \false;
 behavior stay:
 assumes context->stop==0;
 assigns context->event \from indirect:context;
 ensures context->event==0 && \initialized(&context->event);
 behavior stop:
 assumes context->stop!=0;
 assigns context->event \from indirect:context;
 assigns context->running \from indirect:context,indirect:context->stop,indirect:context->event;
 ensures context->event==0 && \initialized(&context->event);
 ensures context->running==0 && \initialized(&context->running);
 complete behaviors; disjoint behaviors;
*/
''','modbusServerTick':'/*@\n'+base+r''' terminates \true; exits \false;
 assigns \nothing;
*/
''','socketPoll':r'''/*@
 requires eventDesc!=\null && size>0 ==> \valid_read(eventDesc+(0 .. size-1));
 requires eventDesc!=\null && size>0 ==> (\forall integer k; 0<=k<size ==> \initialized(&eventDesc[k].socket) && eventDesc[k].socket==\null);
 requires eventDesc!=\null && size>0 && extEvent!=\null ==> \valid(extEvent) && \initialized(extEvent);
 requires eventDesc!=\null && size>0 && extEvent!=\null ==> (\forall integer k; 0<=k<size ==> \separated(extEvent,&eventDesc[k].socket));
 terminates \true; exits \false;
 behavior invalid:
 assumes eventDesc==\null || size==0;
 assigns \result \from indirect:eventDesc,indirect:size;
 ensures \result==ERROR_INVALID_PARAMETER;
 behavior local_event:
 assumes eventDesc!=\null && size>0 && extEvent==\null;
 assigns \result \from indirect:eventDesc,indirect:size,indirect:eventDesc[0 .. size-1].socket,indirect:extEvent;
 ensures \result==ERROR_TIMEOUT;
 behavior external_event:
 assumes eventDesc!=\null && size>0 && extEvent!=\null;
 assigns \result \from indirect:eventDesc,indirect:size,indirect:eventDesc[0 .. size-1].socket,indirect:extEvent,indirect:*extEvent;
 assigns *extEvent \from indirect:extEvent,indirect:*extEvent,indirect:eventDesc,indirect:size;
 ensures *extEvent==0 && \initialized(extEvent);
 ensures \result==(\old(*extEvent)==0 ? ERROR_TIMEOUT : ERROR_WAIT_CANCELED);
 complete behaviors; disjoint behaviors;
*/
'''}
def change(s,name,contract):
 i=s.index(('error_t ' if name=='socketPoll' else 'void ')+name+'(');a=s.rfind('/*@',0,i);z=s.index('*/',a)+2
 return s[:a]+contract+s[i:] if not s[z:i].strip() else s[:i]+contract+s[i:]
def annotate(s,name):
 f=next(x for x in inventory.definitions(s) if x['name']==name);body=s[f['body_start']:f['end']]
 if name in ['modbusServerTask','modbusServerTick']:
  inv='/*@ loop invariant 0<=i<=MODBUS_SERVER_MAX_CONNECTIONS;\n loop invariant '+closed+';\n loop assigns i,connection; loop variant MODBUS_SERVER_MAX_CONNECTIONS-i; */\n'
  body=body.replace('for(i = 0; i < MODBUS_SERVER_MAX_CONNECTIONS; i++)',inv+'for(i = 0; i < MODBUS_SERVER_MAX_CONNECTIONS; i++)')
 else:
  marker='for(i = 0; i < size; i++)';parts=body.split(marker);assert len(parts)==4;body=parts[0]
  for n,part in enumerate(parts[1:]):
   inv=r'/*@ loop invariant 0<=i<=size; loop invariant \forall integer k; 0<=k<size ==> \initialized(&eventDesc[k].socket) && eventDesc[k].socket==\null; '
   inv+= 'loop invariant status==0; loop assigns i,status;' if n==1 else 'loop assigns i;'
   inv+=' loop variant size-i; */\n';body+=inv+marker+part
 marks={'modbusServerTask':['//Register connection events','//Connection event handler','//Accept connection request'],'modbusServerTick':['//Retrieve idle connection timeout','//Invoke user callback function'],'socketPoll':['//Clear event flags','//Retrieve event flags for the current socket','//Unsubscribe previously registered events']}[name]
 for n,mark in enumerate(marks):assert body.count(mark)==1;body=body.replace(mark,'/*@ assert excluded_'+str(n)+r': \false; */'+'\n'+mark)
 return s[:f['body_start']]+body+s[f['end']:]
files={'modbus/modbus_server.c':'modbusServerTask','modbus/modbus_server.h':'modbusServerTask','modbus/modbus_server_misc.c':'modbusServerTick','modbus/modbus_server_misc.h':'modbusServerTick','core/socket.c':'socketPoll','core/socket.h':'socketPoll','core/net.h':None}
for rel,name in files.items():
 old=(r/rel).read_text();s=old
 if name:s=change(s,name,contracts[name])
 if name and rel.endswith('.c'):s=annotate(s,name)
 assert v.verify.tokens(old)==v.verify.tokens(s)
 if rel=='core/net.h':s=s.replace('#include "dhcp/dhcp_client.h"','#include "'+str(view/'core/socket.h')+'"\n#include "dhcp/dhcp_client.h"')
 for h in ['modbus/modbus_server.h','modbus/modbus_server_misc.h','core/socket.h']:s=s.replace('#include "'+h+'"','#include "'+str(view/h)+'"')
 (view/rel).write_text(s)
profileh=view/'profile.h';profileh.write_text('#include "'+str(view/'core/net.h')+'"\n#include "'+str(view/'modbus/modbus_server.h')+'"\n#include "'+str(view/'modbus/modbus_server_misc.h')+'"\n#if MODBUS_SERVER_TLS_SUPPORT != ENABLED || NET_RTOS_SUPPORT != DISABLED || TLS_TICKET_SUPPORT != DISABLED\n#error Recorded TLS-enabled no-RTOS ticket-disabled profile required\n#endif\n')
s=(view/'core/socket.c').read_text();f=next(x for x in inventory.definitions(s) if x['name']=='socketPoll');sockets=view/'socket_poll.c';sockets.write_text(s[:s.index('//Default socket message')]+contracts['socketPoll']+s[f['start']:f['end']]+'\n')
unit=w/'unit.c';unit.write_text('#include "'+str(profileh)+'"\n#include "'+str(sockets)+'"\n#undef TRACE_LEVEL\n#include "'+str(view/source)+'"\n#include "'+str(view/'modbus/modbus_server_misc.c')+'"\n#undef TRACE_LEVEL\n#include "'+str(clock)+'"\n')
an=shlex.split((profile/'native-command.txt').read_text());an.remove('-fsyntax-only');an[1:1]=['-E','-P'];audit=[]
for rel,name in files.items():
 if name and rel.endswith('.c'):
  an[-1]=rel;old=subprocess.check_output(an);an[-1]=str(view/rel);new=subprocess.check_output(an);assert v.verify.tokens(old.decode())==v.verify.tokens(new.decode())
an[-1]=str(unit);joined=subprocess.check_output(an,text=True)
for name in helpers+list(contracts):
 an[-1]=str(clock) if name in helpers else source if name==template else 'modbus/modbus_server_misc.c' if name=='modbusServerTick' else 'core/socket.c';separate=subprocess.check_output(an,text=True);f1=next(x for x in inventory.definitions(joined) if x['name']==name);f2=next(x for x in inventory.definitions(separate) if x['name']==name);assert v.verify.tokens(joined[f1['start']:f1['end']])==v.verify.tokens(separate[f2['start']:f2['end']]);audit.append(name)
v.write_json(w/'source-audit.json',{'native_amalgamation_body_identity':audit,'tls_enabled':True,'rtos_enabled':False,'tickets_enabled':False})
def ass(tag,terms):return ''.join('/*@ assert '+tag+'_'+str(i)+': '+term+'; */\n' for i,term in enumerate(terms))
body='systemTicks=Frama_C_unsigned_int_interval(0,4294967295U);\n'
if args.target in ['task','tick']:
 for mode in range(3):
  body+='{ModbusServerContext c;c.tickCallback=NULL;c.socket=NULL;'
  for j in range(2):body+='c.connection['+str(j)+'].state=0;'
  body+='c.event=Frama_C_unsigned_int_interval(0,4294967295U);'
  body+='c.stop=0;' if mode==0 else 'c.stop=Frama_C_int_interval(1,2147483647);' if mode==1 else 'c.stop=Frama_C_int_interval(-2147483647-1,-1);'
  body+=fn+'(&c);'+ass('case'+str(mode),([r'c.event==0 && \initialized(&c.event)']+([r'!\initialized(&c.running)'] if mode==0 else [r'c.running==0 && \initialized(&c.running)']) if args.target=='task' else [r'!\initialized(&c.running)'])+[r'!\initialized(&c.timeout)',r'!\initialized(&c.connection[0].socket)'])+'}\n'
else:
 body+='socketPoll(NULL,Frama_C_unsigned_int_interval(0,4294967295U),NULL,0);\n{SocketEventDesc d;OsEvent e;error_t z=socketPoll(&d,0,&e,0);'+ass('empty',['z==ERROR_INVALID_PARAMETER',r'!\initialized(&e)'])+'}\n'
 for n in [1,3]:
  for mode in range(4):
   body+='{SocketEventDesc d['+str(n)+'];OsEvent e;'
   for j in range(n):body+='d['+str(j)+'].socket=NULL;'
   event='NULL' if mode==0 else '&e' if mode<3 else '&d[0].eventFlags'
   if mode==1:body+='e=0;'
   if mode==2:body+='e=Frama_C_unsigned_int_interval(1,4294967295U);'
   if mode==3:body+='d[0].eventFlags=42;'
   body+='error_t z=socketPoll(d,'+str(n)+','+event+',Frama_C_unsigned_int_interval(0,4294967295U));'+ass('poll'+str(n)+'_'+str(mode),['z=='+('ERROR_TIMEOUT' if mode<2 else 'ERROR_WAIT_CANCELED')]+(['*('+event+r')==0 && \initialized('+event+')'] if mode else [])+[r'!\initialized(&d[0].eventMask)'])+'}\n'
 body+='{static const SocketEventDesc d[1]={{.socket=NULL}};OsEvent e=42;error_t z=socketPoll((SocketEventDesc*)d,1,&e,0);'+ass('readonly',['z==ERROR_WAIT_CANCELED && e==0'])+'}\n'
body+=r'/*@ assert deliberately_false: \false; */'+'\n';entry=w/'entry.c';entry.write_text('#include "'+str(unit)+'"\n#include <__fc_builtin.h>\n_Static_assert(MODBUS_SERVER_MAX_CONNECTIONS==2,"recorded caller capacity");\nvoid proofEvaGeneratedEntry(void){\n'+body+'}\n')
wp_src=target/'command.txt';a=shlex.split(wp_src.read_text());a[a.index(source)]=str(unit);a=[x for x in a if not x.endswith('/interfaces/callee-contracts.c') and x!='-wp-split'];a[a.index('-wp-prover')+1]='alt-ergo,z3,cvc5';i=a.index('-wp-strategy');del a[i:i+2];a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(w/'independent/report.json');a[a.index('-wp-session')+1]=str(w/'independent/session')
if '-wp-no-pruning' in a:a[a.index('-wp-no-pruning')]='-wp-pruning'
a[a.index('-wp-no-init-const')]='-wp-init-const';a[a.index('-wp-fct')+1]=fn;a[a.index('-rte-initialized')+1]=fn
if '-wp-model' in a:i=a.index('-wp-model');del a[i:i+2]
a+=['-wp-no-filter-init','-wp-print','-wp-model','Typed']
eva_src=target/('eva/'+template+'/command.txt');ev=shlex.split(eva_src.read_text());ev=[str(entry) if x.endswith('/entry.c') else x for x in ev];ev=[x for x in ev if not x.endswith('/interfaces/callee-contracts.c')];ev[ev.index('-rte-select')+1]=fn;ev[ev.index('-rte-initialized')+1]=fn;ev[ev.index('-report-csv')+1]=str(w/'eva/properties.csv');ev[ev.index('-save')+1]=str(w/'eva/eva.sav');i=ev.index('-eva');ev[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns']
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
