"""Client opening with a full non-TCP socket table and actual allocation/port-selection bodies."""
import argparse,pathlib,json,sys,shlex,re,subprocess,csv,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v;import inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();view=w/'view';(view/'modbus').mkdir(parents=True);(view/'core').mkdir();fn='modbusClientOpenConnection';source='modbus/modbus_client_transport.c';profile=run/'modbus__modbus_client_transport.c';template=fn;target=profile/fn;clock=r.parent/'Common/os_port_none.c'
full=r'\forall integer k; 0<=k<SOCKET_MAX_COUNT ==> \initialized(&context->socketTable[k].type) && context->socketTable[k].type!=SOCKET_TYPE_UNUSED && context->socketTable[k].type!=SOCKET_TYPE_STREAM'
spec=r'''/*@
 requires \valid_read(context) && \valid(&context->socket) && \initialized(&context->netContext);
 requires \valid(context->netContext) && \separated(context,context->netContext);
 requires FULL;
 requires \initialized(context->netContext->randState.s+(0 .. 35)) && \initialized(&context->netContext->entropy);
 requires \initialized(&systemTicks);
 terminates \true; exits \false;
 assigns context->socket \from indirect:context,indirect:context->netContext,indirect:context->netContext->socketTable[0 .. SOCKET_MAX_COUNT-1].type;
 assigns context->netContext->randState.s[0 .. 35] \from context->netContext->randState.s[0 .. 35],indirect:context,indirect:context->netContext;
 assigns \result \from indirect:context,indirect:context->netContext,indirect:context->netContext->socketTable[0 .. SOCKET_MAX_COUNT-1].type;
 ensures \result==ERROR_OPEN_FAILED && context->socket==\null && \initialized(&context->socket);
 ensures \initialized(context->netContext->randState.s+(0 .. 35));
*/
'''.replace('FULL',full.replace('context->','context->netContext->'))
selected=[('core/socket.c','socketOpenEx'),('core/socket_misc.c','socketAllocate'),('core/tcp.c','tcpGetDynamicPort'),('core/tcp.c','tcpIsPortInUse'),('core/tcp.c','tcpKillOldestConnection'),('core/net.c','netLock'),('core/net.c','netUnlock'),('core/net_misc.c','netGenerateRandRange'),('core/net_misc.c','netGenerateRand'),('core/net_misc.c','netGenerateRandBit')];helpers=[name for _,name in selected if name!='netGenerateRandBit']+['osAcquireMutex','osReleaseMutex','osGetSystemTime']
headers={'core/socket.h':['socketOpenEx'],'core/socket_misc.h':['socketAllocate'],'core/tcp.h':['tcpGetDynamicPort','tcpIsPortInUse','tcpKillOldestConnection'],'core/net.h':['netLock','netUnlock'],'core/net_misc.h':['netGenerateRandRange','netGenerateRand']}
def change(s,name,contract):
 m=re.search(r'^(?:error_t|uint32_t|uint16_t|bool_t|void|Socket\s*\*)\s*'+name+r'\(',s,re.M);assert m,name;i=m.start();aa=s.rfind('/*@',0,i)
 if aa<0:return s[:i]+contract+s[i:]
 z=s.index('*/',aa)+2;between=s[z:i].strip()
 if between=='':return s[:aa]+contract+s[i:]
 if between=='#endif':
  guard=s.rfind('#if',0,aa);e=s.index('\n',guard);assert not s[e:aa].strip();return s[:guard]+contract+s[i:]
 return s[:i]+contract+s[i:]
for rel in [source,source[:-1]+'h']+list(headers):
 old=(r/rel).read_text();s=old
 if rel in [source,source[:-1]+'h']:s=change(s,fn,spec)
 else:
  for name in headers[rel]:s=change(s,name,'/* Actual helper body is analyzed. */\n')
 if rel==source:
  mark='   //Associate the socket';assert s.count(mark)==1;s=s.replace(mark,r'   /*@ assert excluded_open_socket: \false; */'+'\n'+mark)
 assert v.verify.tokens(old)==v.verify.tokens(s)
 for h in list(headers)+[source[:-1]+'h']:s=s.replace('#include "'+h+'"','#include "'+str(view/h)+'"')
 # DHCP includes socket.h before other direct includes.
 if rel=='core/net.h':s=s.replace('#include "dhcp/dhcp_client.h"','#include "'+str(view/'core/socket.h')+'"\n#include "dhcp/dhcp_client.h"')
 (view/rel).write_text(s)
profileh=view/'profile.h';profileh.write_text('#include "'+str(view/'core/net.h')+'"\n#include "modbus/modbus_client.h"\n#include "'+str(view/'modbus/modbus_client_transport.h')+'"\n#include "'+str(view/'core/socket_misc.h')+'"\n#include "core/tcp_misc.h"\n#if MODBUS_CLIENT_TLS_SUPPORT != ENABLED || TCP_SUPPORT != ENABLED || NET_RTOS_SUPPORT != DISABLED\n#error Recorded TLS/TCP enabled no-RTOS profile required\n#endif\n')
parts=[]
for src,name in selected:
 text=(r/src).read_text();f=next(x for x in inventory.definitions(text) if x['name']==name);body=text[f['start']:f['end']];contract=''
 if name=='netGenerateRandBit':
  aa=text.rfind('/*@',0,f['start']);z=text.index('*/',aa)+2;assert not text[z:f['start']].strip();contract=text[aa:z]+'\n'
 if name=='socketAllocate':
  marker='for(i = 0; i < SOCKET_MAX_COUNT; i++)';inv=r'/*@ loop invariant 0<=i<=SOCKET_MAX_COUNT; loop invariant socket==\null; loop invariant FULL; loop assigns i,socket; loop variant SOCKET_MAX_COUNT-i; */'.replace('FULL',full);assert body.count(marker)==1;body=body.replace(marker,inv+'\n'+marker);body=body.replace('//Save socket descriptor',r'/*@ assert excluded_allocation: \false; */'+'\n//Save socket descriptor')
 if name=='tcpKillOldestConnection':
  marker='for(i = 0; i < SOCKET_MAX_COUNT; i++)';inv=r'/*@ loop invariant 0<=i<=SOCKET_MAX_COUNT; loop invariant oldestSocket==\null; loop invariant FULL; loop assigns i,socket,oldestSocket; loop variant SOCKET_MAX_COUNT-i; */'.replace('FULL',full);assert body.count(marker)==1;body=body.replace(marker,inv+'\n'+marker);body=body.replace('//Check current state',r'/*@ assert excluded_tcp_socket: \false; */'+'\n//Check current state');body=body.replace('//Enter CLOSED state',r'/*@ assert excluded_reclaim: \false; */'+'\n//Enter CLOSED state')
 if name=='tcpGetDynamicPort':
  marker='for(i = 0; i < n && tcpIsPortInUse(context, port); i++)';assert body.count(marker)==1;body=body.replace(marker,r'/*@ loop invariant i==0; loop invariant FULL; loop assigns i,port; loop variant 0; */'.replace('FULL',full)+'\n'+marker);body=body.replace('//Try the next port number',r'/*@ assert excluded_port_conflict: \false; */'+'\n//Try the next port number')
 if name=='netGenerateRand':
  marker=r'      loop invariant \initialized(context->randState.s + (0 .. 35));';assert body.count(marker)==1;body=body.replace(marker,marker+'\n      /*PLACEHOLDER*/'.replace('/*PLACEHOLDER*/','loop invariant '+full+';'))
 parts.append(contract+body)
helper=view/'helpers.c';helper.write_text('#define TRACE_LEVEL MODBUS_TRACE_LEVEL\n#include "'+str(profileh)+'"\n#include "debug.h"\n'+'\n'.join(parts)+'\n');unit=w/'unit.c';unit.write_text('#include "'+str(helper)+'"\n#include "'+str(view/source)+'"\n#undef TRACE_LEVEL\n#include "'+str(clock)+'"\n')
an=shlex.split((profile/'native-command.txt').read_text());an.remove('-fsyntax-only');an[1:1]=['-E','-P'];old=subprocess.check_output(an);an[-1]=str(view/source);new=subprocess.check_output(an);assert v.verify.tokens(old.decode())==v.verify.tokens(new.decode());an[-1]=str(unit);joined=subprocess.check_output(an,text=True);audit=[]
for src,name in selected+[(source,fn),(str(clock),'osAcquireMutex'),(str(clock),'osReleaseMutex'),(str(clock),'osGetSystemTime')]:
 an[-1]=src;separate=subprocess.check_output(an,text=True);f1=next(x for x in inventory.definitions(joined) if x['name']==name);f2=next(x for x in inventory.definitions(separate) if x['name']==name);assert v.verify.tokens(joined[f1['start']:f1['end']])==v.verify.tokens(separate[f2['start']:f2['end']]);audit.append(name)
v.write_json(w/'source-audit.json',{'native_amalgamation_body_identity':audit,'tls_enabled':True,'tcp_enabled':True,'rtos_enabled':False})
def ass(tag,terms):return ''.join('/*@ assert '+tag+'_'+str(i)+': '+term+'; */\n' for i,term in enumerate(terms))
body='systemTicks=Frama_C_unsigned_int_interval(0,4294967295U);\n'
for mode in range(2):
 body+='{ModbusClientContext c;NetContext net;c.netContext=&net;net.entropy=Frama_C_unsigned_int_interval(0,4294967295U);'
 for i in range(36):body+='net.randState.s['+str(i)+']=(uint8_t)Frama_C_unsigned_int_interval(0,255);'
 for i in range(16):body+='net.socketTable['+str(i)+'].type=Frama_C_unsigned_int_interval('+('2,2147483647' if mode==0 else '2147483648U,4294967295U')+');'
 body+='error_t e='+fn+'(&c);'+ass('full'+str(mode),['e==ERROR_OPEN_FAILED && c.socket==NULL',r'\initialized(&c.socket) && \initialized(net.randState.s+(0 .. 35))',r'!\initialized(&c.tlsContext) && !\initialized(&c.interface) && !\initialized(&c.timeout)',r'!\initialized(&net.socketTable[0].state) && !\initialized(&net.running)'])+'}\n'
body+=r'/*@ assert deliberately_false: \false; */'+'\n';entry=w/'entry.c';entry.write_text('#include "'+str(unit)+'"\n#include <__fc_builtin.h>\n_Static_assert(SOCKET_MAX_COUNT==16,"recorded caller capacity");\nvoid proofEvaGeneratedEntry(void){\n'+body+'}\n')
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
