"""Resource-free Modbus periodic expiry with original clock and connection cleanup."""
import argparse,pathlib,json,sys,shlex,re,subprocess,csv,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v;import inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--unroll',action='store_true');p.add_argument('--idle',action='store_true');args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();view=w/'view';(view/'modbus').mkdir(parents=True);fn='modbusServerTick';source='modbus/modbus_server_misc.c';profile=run/'modbus__modbus_server_misc.c';template=fn;target=profile/fn;helpers=['osGetSystemTime','modbusServerCloseConnection'];clock=r.parent/'Common/os_port_none.c'
cs='context->connection[j]';oldstate=r'\at('+cs+'.state,Pre)';active=cs+'.state!=MODBUS_CONNECTION_STATE_CLOSED';eligible='('+active+' && context->timeout!=0)';deadline='(uint32_t)('+r'\at('+cs+r'.timestamp,Pre)+\at(context->timeout,Pre))';diff='(int32_t)(uint32_t)(time-('+deadline+'))';want='('+oldstate+r'==0 || (\at(context->timeout,Pre)!=0 && '+diff+'>=0)?0:'+oldstate+')';result=cs+'.state=='+want
spec=r'''/*@
 requires \valid_read(context) && \initialized(&systemTicks);
 requires \initialized(&context->tickCallback) && context->tickCallback==\null;
 requires \forall integer j;0<=j<MODBUS_SERVER_MAX_CONNECTIONS ==> \initialized(&context->connection[j].state);
 requires \forall integer j;0<=j<MODBUS_SERVER_MAX_CONNECTIONS && context->connection[j].state!=0 ==> \initialized(&context->timeout);
 requires \forall integer j;0<=j<MODBUS_SERVER_MAX_CONNECTIONS && context->connection[j].state!=0 && context->timeout!=0 ==> \valid(&context->connection[j].state) && \initialized(&context->connection[j].timestamp) && \initialized(&context->connection[j].context) && context->connection[j].context==context && \initialized(&context->connection[j].socket) && context->connection[j].socket==\null && \initialized(&context->connection[j].tlsContext) && context->connection[j].tlsContext==\null && \initialized(&context->closeCallback) && context->closeCallback==\null;
 terminates \true; exits \false;
 assigns context->connection[0 .. MODBUS_SERVER_MAX_CONNECTIONS - 1].state \from context->connection[0 .. MODBUS_SERVER_MAX_CONNECTIONS - 1].state,indirect:context,indirect:context->connection[0 .. MODBUS_SERVER_MAX_CONNECTIONS - 1].state,indirect:context->connection[0 .. MODBUS_SERVER_MAX_CONNECTIONS - 1].timestamp,indirect:context->timeout,indirect:systemTicks,indirect:context->tickCallback,indirect:context->closeCallback,indirect:context->connection[0 .. MODBUS_SERVER_MAX_CONNECTIONS - 1].socket,indirect:context->connection[0 .. MODBUS_SERVER_MAX_CONNECTIONS - 1].tlsContext,indirect:context->connection[0 .. MODBUS_SERVER_MAX_CONNECTIONS - 1].context;
 ensures \forall integer j;0<=j<MODBUS_SERVER_MAX_CONNECTIONS ==> \initialized(&context->connection[j].state);
'''
# Guard timeout and timestamp logic reads just as the executable does.
post=r'\exists integer observed;0<=observed<4294967296 && (\forall integer j;0<=j<MODBUS_SERVER_MAX_CONNECTIONS ==> '+re.sub(r'\btime\b',lambda m:'observed',result)+')';spec+=' ensures '+post+';\n*/\n'
if args.idle:spec=spec.replace(r' terminates \true; exits \false;',r' requires \forall integer j;0<=j<MODBUS_SERVER_MAX_CONNECTIONS ==> context->connection[j].state==0 || context->timeout==0;'+'\n'+r' terminates \true; exits \false;')
for idx in range(2):
 c='context->connection['+str(idx)+'].state'
 spec=spec.replace('*/\n',r' ensures '+c+r'==0 || '+c+r'==\old('+c+');\n'+r' ensures \old(context->timeout)==0 ==> '+c+r'==\old('+c+');\n'+'*/\n')
inv=r'''   /*@
   loop invariant 0<=i<=MODBUS_SERVER_MAX_CONNECTIONS;
   loop invariant 0<=time<4294967296 && \initialized(&time);
   loop invariant \forall integer j;0<=j<MODBUS_SERVER_MAX_CONNECTIONS ==> \initialized(&context->connection[j].state);
   loop invariant \forall integer j;i<=j<MODBUS_SERVER_MAX_CONNECTIONS ==> context->connection[j].state==\at(context->connection[j].state,Pre);
'''
inv+='   loop invariant '+r'\forall integer j;0<=j<i ==> '+result+';\n'+r'   loop assigns i,connection,timeout,context->connection[0 .. MODBUS_SERVER_MAX_CONNECTIONS - 1].state;'+'\n   loop variant MODBUS_SERVER_MAX_CONNECTIONS-i;\n   */\n'
def change(s,name,contract):
 i=s.index('void '+name+'(');a=s.rfind('/*@',0,i);z=s.index('*/',a)+2;assert not s[z:i].strip();return s[:a]+contract+s[i:]
for rel in [source,source[:-1]+'h','modbus/modbus_server_transport.c','modbus/modbus_server_transport.h']:
 old=(r/rel).read_text();s=old
 if rel in [source,source[:-1]+'h']:s=change(s,fn,spec)
 else:s=change(s,'modbusServerCloseConnection','/* Actual cleanup body is analyzed. */\n')
 if rel==source:
  f=next(x for x in inventory.definitions(s) if x['name']==fn);body=s[f['body_start']:f['end']];mark='   for(i = 0; i < MODBUS_SERVER_MAX_CONNECTIONS; i++)';assert body.count(mark)==1;body=body.replace(mark,inv+mark);s=s[:f['body_start']]+body+s[f['end']:]
 assert v.verify.tokens(old)==v.verify.tokens(s)
 for h in ['modbus_server_misc','modbus_server_transport']:s=s.replace('#include "modbus/'+h+'.h"','#include "'+str(view/'modbus'/(h+'.h'))+'"')
 (view/rel).write_text(s)
profileh=view/'profile.h';profileh.write_text('#include "core/net.h"\n#include "modbus/modbus_server.h"\n#include "'+str(view/'modbus/modbus_server_misc.h')+'"\n#include "'+str(view/'modbus/modbus_server_transport.h')+'"\n#if MODBUS_SERVER_TLS_SUPPORT != ENABLED || NET_RTOS_SUPPORT != DISABLED\n#error Recorded TLS-enabled no-RTOS profile required\n#endif\n')
s=(view/'modbus/modbus_server_transport.c').read_text();f=next(x for x in inventory.definitions(s) if x['name']=='modbusServerCloseConnection');helper=view/'helpers.c';helper.write_text('#define TRACE_LEVEL MODBUS_TRACE_LEVEL\n#include "'+str(profileh)+'"\n#include "debug.h"\n'+s[f['start']:f['end']]+'\n');unit=w/'unit.c';unit.write_text('#include "'+str(helper)+'"\n#include "'+str(view/source)+'"\n#undef TRACE_LEVEL\n#include "'+str(clock)+'"\n')
an=shlex.split((profile/'native-command.txt').read_text());an.remove('-fsyntax-only');an[1:1]=['-E','-P'];old=subprocess.check_output(an);an[-1]=str(view/source);new=subprocess.check_output(an);assert old==new;an[-1]=str(unit);joined=subprocess.check_output(an,text=True);audit=[]
for name in helpers+[fn]:
 an[-1]=str(clock) if name=='osGetSystemTime' else 'modbus/modbus_server_transport.c' if name=='modbusServerCloseConnection' else source;separate=subprocess.check_output(an,text=True);f1=next(x for x in inventory.definitions(joined) if x['name']==name);f2=next(x for x in inventory.definitions(separate) if x['name']==name);assert v.verify.tokens(joined[f1['start']:f1['end']])==v.verify.tokens(separate[f2['start']:f2['end']]);audit.append(name)
v.write_json(w/'source-audit.json',{'native_amalgamation_body_identity':audit,'tls_enabled':True,'rtos_enabled':False})
def ass(tag,terms):return ''.join('/*@ assert '+tag+'_'+str(i)+': '+term+'; */\n' for i,term in enumerate(terms))
body='systemTicks=Frama_C_unsigned_int_interval(0,4294967295U);\n_Static_assert(MODBUS_SERVER_MAX_CONNECTIONS==2,"recorded capacity");\n'
body+='{ModbusServerContext c;c.connection[0].state=0;c.connection[1].state=0;c.tickCallback=NULL;'+fn+'(&c);'+ass('closed',['c.connection[0].state==0 && c.connection[1].state==0',r'!\initialized(&c.timeout) && !\initialized(&c.closeCallback) && !\initialized(&c.connection[0].socket)'])+'}\n'
body+='{static const ModbusServerContext c={.tickCallback=NULL};'+fn+'((ModbusServerContext*)&c);'+ass('readonly',['c.connection[0].state==0 && c.connection[1].state==0'])+'}\n'
body+='{ModbusServerContext c;c.timeout=0;c.tickCallback=NULL;c.connection[0].state=(ModbusConnectionState)Frama_C_unsigned_int_interval(0,4294967295U);c.connection[1].state=2;ModbusConnectionState st=c.connection[0].state;'+fn+'(&c);'+ass('disabled',['c.connection[0].state==st && c.connection[1].state==2',r'!\initialized(&c.closeCallback) && !\initialized(&c.connection[0].timestamp) && !\initialized(&c.connection[1].context)'])+'}\n'
for mode in ([] if args.idle else ['general','expired','future','wrap']):
 body+='{ModbusServerContext c;c.timeout='+('Frama_C_unsigned_int_interval(1,4294967295U)' if mode=='general' else '1')+';c.tickCallback=NULL;c.closeCallback=NULL;'
 if mode!='general':body+='systemTicks='+('1' if mode=='expired' else '0' if mode=='future' else '0')+';'
 for i in [0,1]:body+='c.connection['+str(i)+'].state=(ModbusConnectionState)Frama_C_unsigned_int_interval(1,4294967295U);c.connection['+str(i)+'].timestamp='+('Frama_C_unsigned_int_interval(0,4294967295U)' if mode=='general' else 'UINT32_MAX' if mode=='wrap' else '0')+';c.connection['+str(i)+'].context=&c;c.connection['+str(i)+'].socket=NULL;c.connection['+str(i)+'].tlsContext=NULL;'
 body+='ModbusConnectionState old0=c.connection[0].state,old1=c.connection[1].state;'+fn+'(&c);'+ass(mode,(['c.connection[0].state==0 || c.connection[0].state==old0','c.connection[1].state==0 || c.connection[1].state==old1'])+[r'!\initialized(&c.connection[0].requestAduLen) && !\initialized(&c.connection[1].responseAduLen)'])+'}\n'
body+=r'/*@ assert deliberately_false: \false; */'+'\n';entry=w/'entry.c';entry.write_text('#include "'+str(unit)+'"\n#include <__fc_builtin.h>\nvoid proofEvaGeneratedEntry(void){\n'+body+'}\n')
strategy=view/'strategy.c';strategy.write_text('/* Built-in checked existential instantiation; no axioms or admitted goals. */\n/*@ \\wp::strategy TickWitnessSMT: \\prover("alt-ergo", "z3", "cvc5", 3);\n    \\wp::strategy TickWitness:\n      \\tactic("Wp.instance",\n        \\when(t <= 4294967295),\n        \\ingoal(p: (\\exists integer observed; _)),\n        \\select(p), \\param("P1", t), \\children(TickWitnessSMT)),\n      TickWitnessSMT;\n*/\n')
wp_src=target/'command.txt';a=shlex.split(wp_src.read_text());a[a.index(source)]=str(unit);a=[x for x in a if not x.endswith('/interfaces/callee-contracts.c') and x!='-wp-split'];a[a.index('-wp-prover')+1]='alt-ergo,z3,cvc5';i=a.index('-wp-strategy');del a[i:i+2];a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(w/'independent/report.json');a[a.index('-wp-session')+1]=str(w/'independent/session')
if '-wp-no-pruning' in a:a[a.index('-wp-no-pruning')]='-wp-pruning'
a[a.index('-wp-no-init-const')]='-wp-init-const';a[a.index('-wp-fct')+1]=fn;a[a.index('-rte-initialized')+1]=fn
if '-wp-model' in a:i=a.index('-wp-model');del a[i:i+2]
a[a.index('-then'):a.index('-then')]=[str(strategy)];a[a.index('-wp-prover')+1]='alt-ergo,z3,cvc5,tip';a+=['-wp-strategy','TickWitness']
a+=['-wp-no-filter-init','-wp-print','-wp-model','Typed']
eva_src=target/('eva/'+template+'/command.txt');ev=shlex.split(eva_src.read_text());ev=[str(entry) if x.endswith('/entry.c') else x for x in ev];ev=[x for x in ev if not x.endswith('/interfaces/callee-contracts.c')];ev[ev.index('-rte-select')+1]=fn;ev[ev.index('-rte-initialized')+1]=fn;ev[ev.index('-report-csv')+1]=str(w/'eva/properties.csv');ev[ev.index('-save')+1]=str(w/'eva/eva.sav');i=ev.index('-eva');ev[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns']
ev[1:1]=[str(strategy)]
if helpers:
 a[a.index('-then'):a.index('-then')]=['-inline-calls',','.join(helpers),'-generated-spec-mode','safe'];ev[ev.index('-main'):ev.index('-main')]=['-inline-calls',','.join(helpers),'-generated-spec-mode','safe']
a=[x+' -include '+str(profileh) if x.startswith('-cpp-extra-args=') else x for x in a];ev=[x+' -include '+str(profileh) if x.startswith('-cpp-extra-args=') else x for x in ev]
if args.unroll:
 a[a.index('-then'):a.index('-then')]=['-ulevel','2'];ev[ev.index('-main'):ev.index('-main')]=['-ulevel','2']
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
