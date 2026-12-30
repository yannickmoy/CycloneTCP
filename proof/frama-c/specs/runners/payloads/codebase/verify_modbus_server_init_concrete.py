"""Server initialization with original default-context and no-RTOS event helpers."""
import argparse,pathlib,json,sys,shlex,re,subprocess,csv,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v;import inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--invalid',action='store_true');p.add_argument('--context-only',action='store_true');args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();view=w/'view';(view/'modbus').mkdir(parents=True);fn='modbusServerInit';source='modbus/modbus_server.c';profile=run/'modbus__modbus_server.c';template=fn;target=profile/fn;helpers=['osCreateEvent','netGetDefaultContext'];clock=r.parent/'Common/os_port_none.c'
fields=['interface','port','unitId','timeout','openCallback','closeCallback','lockCallback','unlockCallback','readCoilCallback','readDiscreteInputCallback','writeCoilCallback','readRegCallback','readHoldingRegCallback','readInputRegCallback','writeRegCallback','processPduCallback','tickCallback','tlsInitCallback'];active=r'context!=\null && settings!=\null';fallback=r'settings->netContext==\null && settings->interface==\null';via=r'settings->netContext==\null && settings->interface!=\null'
spec='/*@\n requires ('+active+r') ==> \valid(context) && \valid_read(settings) && \separated(context,settings);'+'\n'
for field in ['task.stackSize','task.priority','netContext']+fields:spec+=' requires ('+active+r') ==> \initialized(&settings->'+field+');\n'
for field in fields:
 if field.endswith('Callback'):spec+=' requires ('+active+r') ==> settings->'+field+r'==\null || \valid_function(settings->'+field+');\n'
spec+=' requires ('+active+r') ==> (settings->netContext==\null || \object_pointer(settings->netContext)) && (settings->interface==\null || \object_pointer(settings->interface));'+'\n'
spec+=' requires ('+active+') && ('+via+r') ==> \valid_read(&settings->interface->netContext) && \initialized(&settings->interface->netContext) && (settings->interface->netContext==\null || \object_pointer(settings->interface->netContext)) && \separated(context,&settings->interface->netContext);'+'\n'
spec+=' requires ('+active+') && ('+fallback+r') ==> \initialized(&netDefaultContext) && (netDefaultContext==\null || \object_pointer(netDefaultContext));'+'\n'
spec+=r' terminates \true; exits \false;'+'\n ensures \\result==('+active+'?NO_ERROR:ERROR_INVALID_PARAMETER);\n'
for field in fields:spec+=' ensures ('+active+') ==> context->'+field+'==\\old(settings->'+field+');\n'
spec+=' ensures ('+active+r') ==> context->taskParams.stackSize==\old(settings->task.stackSize) && context->taskParams.priority==\old(settings->task.priority) && context->taskId==OS_INVALID_TASK_ID;'+'\n'
spec+=' ensures ('+active+r') ==> context->netContext==\old(settings->netContext!=\null?settings->netContext:settings->interface!=\null?settings->interface->netContext:netDefaultContext);'+'\n'
spec+=' ensures ('+active+r') ==> context->running==0 && context->stop==0 && context->event==0 && context->socket==\null;'+'\n'

for field in fields+['netContext','taskParams.stackSize','taskParams.priority','taskId','running','stop','event','socket']:
 spec+=' ensures ('+active+r') ==> \initialized(&context->'+field+');\n'
spec+=' ensures ('+active+r') ==> \forall integer i; 0<=i<MODBUS_SERVER_MAX_CONNECTIONS ==> \initialized(&context->connection[i]);'+'\n'
spec+=' ensures ('+active+r') ==> \forall integer i; 0<=i<MODBUS_SERVER_MAX_CONNECTIONS ==> context->connection[i].state==MODBUS_CONNECTION_STATE_CLOSED && context->connection[i].socket==\null && context->connection[i].tlsContext==\null;'+'\n'
spec+=' behavior invalid:\n assumes !('+active+');\n'+r' assigns \result \from indirect:context,indirect:settings;'+'\n'
for label,cond,extra in [('explicit',r'settings->netContext!=\null',''),('interface',via,',settings->interface->netContext'),('default',fallback,',netDefaultContext')]:
 spec+=' behavior '+label+':\n assumes '+active+' && ('+cond+');\n'+r' assigns *context,\result \from *settings,indirect:*settings'+extra+',indirect:context,indirect:settings;\n'
spec+=' complete behaviors; disjoint behaviors;\n*/\n'
if args.invalid:spec='/*@\n requires context==\\null || settings==\\null;\n terminates \\true; exits \\false;\n assigns \\result \\from indirect:context,indirect:settings;\n ensures \\result==ERROR_INVALID_PARAMETER;\n*/\n'
for rel in [source,source[:-1]+'h']:
 old=(r/rel).read_text();i=old.index('error_t '+fn+'(');aa=old.rfind('/*@',0,i);z=old.index('*/',aa)+2;s=old[:aa]+spec+old[i:] if not old[z:i].strip() else old[:i]+spec+old[i:];assert v.verify.tokens(old)==v.verify.tokens(s);s=s.replace('#include "modbus/modbus_server.h"','#include "'+str(view/'modbus/modbus_server.h')+'"');(view/rel).write_text(s)
net=(r/'core/net.c').read_text();decl='static NetContext *netDefaultContext;';assert net.count(decl)==1
profileh=view/'profile.h';profileh.write_text('#ifndef PROOF_SERVER_INIT_PROFILE\n#define PROOF_SERVER_INIT_PROFILE\n#include "core/net.h"\n'+decl+'\n#include "'+str(view/'modbus/modbus_server.h')+'"\n#if MODBUS_SERVER_TLS_SUPPORT != ENABLED || TLS_TICKET_SUPPORT != DISABLED || NET_RTOS_SUPPORT != DISABLED || !defined(_OS_PORT_NONE_H)\n#error Recorded TLS enabled tickets disabled no-RTOS profile required\n#endif\n#endif\n')
f=next(x for x in inventory.definitions(net) if x['name']=='netGetDefaultContext');helper=view/'helpers.c';helper.write_text('#include "'+str(profileh)+'"\n'+net[f['start']:f['end']]+'\n');unit=w/'unit.c';unit.write_text('#include "'+str(helper)+'"\n#include "'+str(view/source)+'"\n#undef TRACE_LEVEL\n#include "'+str(clock)+'"\n')
an=shlex.split((profile/'native-command.txt').read_text());an.remove('-fsyntax-only');an[1:1]=['-E','-P'];old=subprocess.check_output(an);an[-1]=str(view/source);new=subprocess.check_output(an);assert old==new;an[-1]=str(unit);joined=subprocess.check_output(an,text=True);audit=[]
for name in helpers+[fn]:
 an[-1]=str(clock) if name=='osCreateEvent' else 'core/net.c' if name=='netGetDefaultContext' else source;separate=subprocess.check_output(an,text=True);f1=next(x for x in inventory.definitions(joined) if x['name']==name);f2=next(x for x in inventory.definitions(separate) if x['name']==name);assert v.verify.tokens(joined[f1['start']:f1['end']])==v.verify.tokens(separate[f2['start']:f2['end']]);audit.append(name)
v.write_json(w/'source-audit.json',{'native_amalgamation_body_identity':audit,'tls_enabled':True,'tickets_enabled':False,'rtos_enabled':False,'original_static_default_context_declaration':decl})
def ass(tag,terms):return ''.join('/*@ assert '+tag+'_'+str(i)+': '+term+'; */\n' for i,term in enumerate(terms))
body='{error_t e='+fn+'(NULL,NULL);'+ass('both_null',['e==ERROR_INVALID_PARAMETER'])+'}\n'
body+='{ModbusServerContext c;error_t e='+fn+'(&c,NULL);'+ass('null_settings',['e==ERROR_INVALID_PARAMETER',r'!\initialized(&c)'])+'}\n'
body+='{ModbusServerSettings s;error_t e='+fn+'(NULL,&s);'+ass('null_context',['e==ERROR_INVALID_PARAMETER',r'!\initialized(&s)'])+'}\n'
if not args.invalid:
 for mode in ['explicit','interface','default','default_null']:
  body+='{ModbusServerContext c;ModbusServerSettings s;NetContext net;NetInterface iface;'
  for field in fields:
   body+='s.'+field+'='+('NULL' if field.endswith('Callback') or field=='interface' else '4294967295U' if field=='timeout' else '65535' if field=='port' else '255')+';'
  body+='s.task.stackSize=SIZE_MAX;s.task.priority=4294967295U;s.netContext='+('&net' if mode=='explicit' else 'NULL')+';'
  if mode=='interface':body+='s.interface=&iface;iface.netContext=&net;'
  if mode.startswith('default'):body+='netDefaultContext='+('NULL' if mode=='default_null' else '&net')+';'
  body+='error_t e='+fn+'(&c,&s);'+ass(mode,['e==NO_ERROR','c.netContext=='+('NULL' if mode=='default_null' else '&net'),'c.running==0 && c.stop==0 && c.event==0 && c.socket==NULL','c.port==s.port && c.unitId==s.unitId && c.timeout==s.timeout','c.taskParams.stackSize==s.task.stackSize && c.taskParams.priority==s.task.priority',r'\initialized(&c.port) && \initialized(&c.taskParams.stackSize) && \initialized(&c.taskParams.priority) && \initialized(&c.connection[0])',r'!\initialized(&net)'])+'}\n'
body+=r'/*@ assert deliberately_false: \false; */'+'\n';entry=w/'entry.c';entry.write_text('#include "'+str(unit)+'"\n#include <__fc_builtin.h>\nvoid proofEvaGeneratedEntry(void){\n'+body+'}\n')
strict_entry=w/'strict-entry.c';strict_entry.write_text(entry.read_text().replace('#include <__fc_builtin.h>',''));strict=shlex.split((profile/'native-command.txt').read_text());strict[-1]=str(strict_entry);strict[1:1]=['-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration']
wp_src=target/'command.txt';a=shlex.split(wp_src.read_text());a[a.index(source)]=str(unit);a=[x for x in a if not x.endswith('/interfaces/callee-contracts.c') and x!='-wp-split'];a[a.index('-wp-prover')+1]='alt-ergo,z3,cvc5';i=a.index('-wp-strategy');del a[i:i+2];a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(w/'independent/report.json');a[a.index('-wp-session')+1]=str(w/'independent/session')
if '-wp-no-pruning' in a:a[a.index('-wp-no-pruning')]='-wp-pruning'
a[a.index('-wp-no-init-const')]='-wp-init-const';a[a.index('-wp-fct')+1]=fn;a[a.index('-rte-initialized')+1]=fn
if '-wp-model' in a:i=a.index('-wp-model');del a[i:i+2]
a+=['-wp-no-filter-init','-wp-print','-wp-model','Typed']
eva_src=target/('eva/'+template+'/command.txt');ev=shlex.split(eva_src.read_text());ev=[str(entry) if x.endswith('/entry.c') else x for x in ev];ev=[x for x in ev if not x.endswith('/interfaces/callee-contracts.c')];ev[ev.index('-rte-select')+1]=fn;ev[ev.index('-rte-initialized')+1]=fn;ev[ev.index('-report-csv')+1]=str(w/'eva/properties.csv');ev[ev.index('-save')+1]=str(w/'eva/eva.sav');i=ev.index('-eva');ev[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns']
if helpers:
 a[a.index('-then'):a.index('-then')]=['-inline-calls',','.join(helpers),'-generated-spec-mode','safe'];ev[ev.index('-main'):ev.index('-main')]=['-inline-calls',','.join(helpers),'-generated-spec-mode','safe']
# The main unit includes its profile itself; do not inject its static declaration into strategy units.
extra={strict_entry,unit,wp_src,eva_src,entry,pathlib.Path(__file__),run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h',profile/'native-command.txt'}|set(view.rglob('*.[ch]'))|set(pathlib.Path('/opt/frama-c/share/frama-c/share/libc').rglob('*.h'));before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);status={}
try:
 v.command_run(strict,w,'strict-caller',120)
 c=['-no-eva','-lib-entry','-wp-why3-config',str(run/'why3.conf')]+a[a.index('-wp'):];c.remove('-wp-rte');c.remove('-wp-print');c[c.index('-wp-fct')+1]=fn+',proofEvaGeneratedEntry';c[c.index('-wp-report-json')+1]=str(w/'combined/report.json');c[c.index('-wp-session')+1]=str(w/'combined/session');c+=['-then','-report','-report-csv',str(w/'combined/properties.csv')]
 for mode,cmd in ([('eva',ev),('combined',ev+['-then']+c)] if args.context_only else [('eva',ev),('independent',a),('combined',ev+['-then']+c)]):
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
