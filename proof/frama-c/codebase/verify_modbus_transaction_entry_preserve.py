"""Resource-free Modbus transaction state paths with original clock and socket helpers."""
import argparse,pathlib,json,sys,shlex,re,subprocess,csv,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v;import inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--mode',choices=['general','wrong','drained','receive'],default='general');p.add_argument('--callee',choices=['socketSetTimeout','modbusClientReceiveData']);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();view=w/'view';(view/'modbus').mkdir(parents=True);(view/'core').mkdir();fn='modbusClientTransaction';source='modbus/modbus_client_misc.c';profile=run/'modbus__modbus_client_misc.c';template=fn;target=profile/fn;helpers=['osGetSystemTime','socketSetTimeout','socketReceive','socketReceiveFrom','modbusClientReceiveData'];
spec=r'''/*@
 requires \valid_read(context);
 requires \valid(&context->state);
 requires \initialized(&context->state) && \initialized(&context->timestamp) && \initialized(&context->timeout);
 requires \initialized(&context->socket) && context->socket==\null;
 requires \initialized(&systemTicks);
 requires context->state==3 ==> \initialized(&context->requestAduPos) && \initialized(&context->requestAduLen) && context->requestAduPos>=context->requestAduLen;
 requires context->state==3 ==> \valid(&context->responseAduLen) && \valid(&context->responseAduPos);
 requires context->state==4 ==> \initialized(&context->responseAduPos);
 requires context->state==4 && context->responseAduPos>=7 ==> \initialized(&context->responseAduLen) && context->responseAduPos<context->responseAduLen && context->responseAduPos<=MODBUS_MAX_ADU_SIZE;
#if MODBUS_CLIENT_TLS_SUPPORT == ENABLED
 requires context->state==4 ==> \initialized(&context->tlsContext) && context->tlsContext==\null;
#endif
 terminates \true; exits \false;
 behavior wrong_state:
 assumes context->state!=3 && context->state!=4;
 assigns context->state,\result \from indirect:context,indirect:context->state;
 ensures \result==ERROR_WRONG_STATE && context->state==MODBUS_CLIENT_STATE_CONNECTED;
 ensures \initialized(&context->state);
 behavior drained_send:
 assumes context->state==3;
 assigns context->state,context->responseAduLen,context->responseAduPos,\result \from indirect:context,indirect:context->state,indirect:context->requestAduPos,indirect:context->requestAduLen;
 ensures \result==NO_ERROR && context->state==MODBUS_CLIENT_STATE_RECEIVING;
 ensures context->responseAduLen==0 && context->responseAduPos==0;
 ensures \initialized(&context->state) && \initialized(&context->responseAduLen) && \initialized(&context->responseAduPos);
 behavior incomplete_receive:
 assumes context->state==4;
 assigns context->state,\result \from indirect:context,indirect:context->state,indirect:context->responseAduPos,indirect:context->responseAduLen,indirect:context->socket;
 ensures \result==ERROR_INVALID_PARAMETER && context->state==MODBUS_CLIENT_STATE_CONNECTED;
 ensures \initialized(&context->state);
 complete behaviors; disjoint behaviors;
*/
'''
spec=spec.replace(' complete behaviors; disjoint behaviors;',r' ensures context->responseAduPos==\old(context->responseAduPos);'+'\n'+r' ensures \initialized(&context->responseAduPos);'+'\n complete behaviors; disjoint behaviors;',1)
if args.mode!='general':
 label={'wrong':'wrong_state','drained':'drained_send','receive':'incomplete_receive'}[args.mode];start=spec.index(' behavior '+label+':');end=spec.find(' behavior ',start+1)
 if end<0:end=spec.index(' complete behaviors;',start)
 chunk=spec[start:end];lines=chunk.splitlines();assumption=next(x for x in lines if x.startswith(' assumes '));body='\n'.join(x for x in lines if not x.startswith((' behavior ',' assumes ')))+'\n';i=spec.index(' terminates ');spec=spec[:i]+assumption.replace(' assumes ',' requires ',1)+'\n'+r' terminates \true; exits \false;'+'\n'+body+'*/\n'
# The timeout read happens on every path; only the NULL socket helpers are selected.
for rel in [source,source[:-1]+'h']:
 old=(r/rel).read_text();i=old.index('error_t '+fn+'(');a=old.rfind('/*@',0,i);z=old.index('*/',a)+2;assert not old[z:i].strip();s=old[:a]+spec+old[i:]
 if rel==source:
  f=next(x for x in inventory.definitions(s) if x['name']==fn);body=s[f['body_start']:f['end']]
  for mark,label in [('         //Send more data','excluded_live_send'),('         //Point to the Modbus response PDU','excluded_complete_receive')]:assert body.count(mark)==1;body=body.replace(mark,'         /*@ assert '+label+r': \false; */'+'\n'+mark)
  s=s[:f['body_start']]+body+s[f['end']:]
 assert v.verify.tokens(old)==v.verify.tokens(s)
 for h in ['modbus_client_misc','modbus_client_transport']:s=s.replace('#include "modbus/'+h+'.h"','#include "'+str(view/'modbus'/(h+'.h'))+'"')
 (view/rel).write_text(s)
old=(r/'modbus/modbus_client_transport.h').read_text();i=old.index('error_t modbusClientReceiveData(');a=old.rfind('/*@',0,i);z=old.index('*/',a)+2;assert not old[z:i].strip();s=old[:a]+'/* Actual helper body is analyzed. */'+old[z:];assert v.verify.tokens(old)==v.verify.tokens(s);(view/'modbus/modbus_client_transport.h').write_text(s)
old=(r/'core/socket.h').read_text();s=old
for name in ['socketSetTimeout','socketReceive','socketReceiveFrom']:
 i=s.index('error_t '+name+'(');a=s.rfind('/*@',0,i);z=s.index('*/',a)+2;assert not s[z:i].replace('#endif','').strip();s=s[:a]+'/* Actual helper body is analyzed. */'+s[z:]
s=s.replace('#if defined(_OS_PORT_NONE_H)\n/* Actual helper body is analyzed. */\n#endif','/* Actual helper body is analyzed. */')
assert v.verify.tokens(old)==v.verify.tokens(s);(view/'core/socket.h').write_text(s);(view/'core/net.h').write_text((r/'core/net.h').read_text().replace('#include "core/socket.h"','#include "'+str(view/'core/socket.h')+'"'))
profileh=view/'profile.h';profileh.write_text('#include "'+str(view/'core/net.h')+'"\n#include "modbus/modbus_client.h"\n'+''.join('#include "'+str(view/'modbus'/(h+'.h'))+'"\n' for h in ['modbus_client_misc','modbus_client_transport']))
s=(r/'core/socket.c').read_text();prefix=s[:s.index('//Default socket message')];prefix=prefix.replace('#include "core/socket.h"','#include "'+str(view/'core/socket.h')+'"');parts=[]
for name in ['socketSetTimeout','socketReceive','socketReceiveFrom']:
 f=next(x for x in inventory.definitions(s) if x['name']==name);parts.append(s[f['start']:f['end']])
helper=view/'socket_helpers.c';helper.write_text(prefix+'\n'.join(parts)+'\n');s=(r/'modbus/modbus_client_transport.c').read_text();f=next(x for x in inventory.definitions(s) if x['name']=='modbusClientReceiveData');transport=view/'transport_helper.c';transport.write_text('#define TRACE_LEVEL MODBUS_TRACE_LEVEL\n#include "'+str(profileh)+'"\n#include "debug.h"\n'+s[f['start']:f['end']]+'\n');clock=r.parent/'Common/os_port_none.c';unit=w/'unit.c';unit.write_text('#include "'+str(profileh)+'"\n#include "'+str(helper)+'"\n#undef TRACE_LEVEL\n#include "'+str(transport)+'"\n#include "'+str(view/source)+'"\n#undef TRACE_LEVEL\n#include "'+str(clock)+'"\n')

# The two modular summaries are proved separately on their actual bodies.
timeout_spec=r'''/*@
 requires socket==\null;
 terminates \true; exits \false;
 assigns \result \from indirect:socket;
 ensures \result==ERROR_INVALID_PARAMETER;
*/
'''
receive_spec=r'''/*@
 requires \valid_read(context);
 requires \initialized(&context->socket) && context->socket==\null;
 requires received!=\null ==> \valid(received);
 terminates \true; exits \false;
 behavior no_output:
 assumes received==\null;
 assigns \result \from indirect:context,indirect:context->socket;
 ensures \result==ERROR_INVALID_PARAMETER;
 behavior output:
 assumes received!=\null;
 assigns \result \from indirect:context,indirect:context->socket;
 assigns *received \from indirect:received;
 ensures \result==ERROR_INVALID_PARAMETER;
 ensures *received==0 && \initialized(received);
 complete behaviors; disjoint behaviors;
*/
'''
for name,contract,files in [('socketSetTimeout',timeout_spec,[helper,view/'core/socket.h']),('modbusClientReceiveData',receive_spec,[transport,view/'modbus/modbus_client_transport.h'])]:
 for pp in files:
  old=pp.read_text();i=old.index('error_t '+name+'(');new=old[:i]+contract+old[i:];assert v.verify.tokens(old)==v.verify.tokens(new);pp.write_text(new)
profileh.write_text(profileh.read_text()+'\n#if MODBUS_CLIENT_TLS_SUPPORT != DISABLED\n#error This proof records the original client-misc TLS-disabled profile\n#endif\n')
an=shlex.split((profile/'native-command.txt').read_text());an.remove('-fsyntax-only');an[1:1]=['-E','-P'];old=subprocess.check_output(an);an[-1]=str(view/source);new=subprocess.check_output(an);assert old==new;an[-1]=str(unit);joined=subprocess.check_output(an,text=True);audit=[]
for name in helpers+[fn]:
 an[-1]=str(clock) if name=='osGetSystemTime' else 'modbus/modbus_client_transport.c' if name=='modbusClientReceiveData' else source if name==fn else 'core/socket.c';separate=subprocess.check_output(an,text=True);f1=next(x for x in inventory.definitions(joined) if x['name']==name);f2=next(x for x in inventory.definitions(separate) if x['name']==name);assert v.verify.tokens(joined[f1['start']:f1['end']])==v.verify.tokens(separate[f2['start']:f2['end']]);audit.append(name)
v.write_json(w/'source-audit.json',{'native_amalgamation_body_identity':audit,'configuration':'Original client-misc baseline; no RTOS; actual clock and socket NULL guards'})
def ass(tag,terms):return ''.join('/*@ assert '+tag+'_'+str(i)+': '+term+'; */\n' for i,term in enumerate(terms))
body='systemTicks=Frama_C_unsigned_int_interval(0,4294967295U);systime_t timestamp=Frama_C_unsigned_int_interval(0,4294967295U),timeout=Frama_C_unsigned_int_interval(0,4294967295U);\n'
common='c.socket=NULL;c.timestamp=timestamp;c.timeout=timeout;\n#if MODBUS_CLIENT_TLS_SUPPORT == ENABLED\nc.tlsContext=NULL;\n#endif\n'
for lo,hi in ([(0,2),(5,2147483647),(2147483648,4294967295)] if args.mode in ['general','wrong'] else []):
 body+='{ModbusClientContext c;'+common+'c.state=(ModbusClientState)Frama_C_unsigned_int_interval('+str(lo)+'U,'+str(hi)+'U);error_t e='+fn+'(&c);\n'+ass('wrong_'+str(lo),['e==ERROR_WRONG_STATE && c.state==MODBUS_CLIENT_STATE_CONNECTED',r'!\initialized(&c.requestAduPos) && !\initialized(&c.responseAduLen) && !\initialized(&c.responseAduPos)','c.timestamp==timestamp && c.timeout==timeout && c.socket==NULL'])+'}\n'
for i in ([0,1,2] if args.mode in ['general','drained'] else []):
 body+='{ModbusClientContext c;'+common+'c.state=MODBUS_CLIENT_STATE_SENDING;'
 if i==0:body+='c.requestAduPos=42;c.requestAduLen=42;'
 elif i==1:body+='c.requestAduPos=SIZE_MAX;c.requestAduLen=Frama_C_unsigned_long_long_interval(0,SIZE_MAX);'
 else:body+='c.requestAduLen=0;c.requestAduPos=Frama_C_unsigned_long_long_interval(0,SIZE_MAX);'
 body+='size_t pos=c.requestAduPos,len=c.requestAduLen;error_t e='+fn+'(&c);\n'+ass('drained_'+str(i),['e==NO_ERROR && c.state==MODBUS_CLIENT_STATE_RECEIVING','c.responseAduLen==0 && c.responseAduPos==0','c.requestAduPos==pos && c.requestAduLen==len',r'!\initialized(&c.requestAdu[0]) && !\initialized(&c.responseAdu[0])'])+'}\n'
for i in ([0,1,2] if args.mode in ['general','receive'] else []):
 body+='{ModbusClientContext c;'+common+'c.state=MODBUS_CLIENT_STATE_RECEIVING;'
 if i==0:body+='c.responseAduPos=Frama_C_unsigned_long_long_interval(0,6);'
 elif i==1:body+='c.responseAduPos=7;c.responseAduLen=Frama_C_unsigned_long_long_interval(8,SIZE_MAX);'
 else:body+='c.responseAduPos=MODBUS_MAX_ADU_SIZE;c.responseAduLen=Frama_C_unsigned_long_long_interval(MODBUS_MAX_ADU_SIZE+1,SIZE_MAX);'
 body+='size_t pos=c.responseAduPos;error_t e='+fn+'(&c);\n'+ass('receive_'+str(i),['e==ERROR_INVALID_PARAMETER && c.state==MODBUS_CLIENT_STATE_CONNECTED','c.responseAduPos==pos',r'!\initialized(&c.requestAduLen) && !\initialized(&c.responseAdu[0])']+([r'!\initialized(&c.responseAduLen)'] if i==0 else []))+'}\n'
body+=r'/*@ assert deliberately_false: \false; */'+'\n';entry=w/'entry.c';entry.write_text('#include "'+str(unit)+'"\n#include <__fc_builtin.h>\nvoid proofEvaGeneratedEntry(void){\n'+body+'}\n')
if args.callee:fn=args.callee
wp_src=target/'command.txt';a=shlex.split(wp_src.read_text());a[a.index(source)]=str(unit);a=[x for x in a if not x.endswith('/interfaces/callee-contracts.c') and x!='-wp-split'];a[a.index('-wp-prover')+1]='alt-ergo,z3,cvc5';i=a.index('-wp-strategy');del a[i:i+2];a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(w/'independent/report.json');a[a.index('-wp-session')+1]=str(w/'independent/session')
if '-wp-no-pruning' in a:a[a.index('-wp-no-pruning')]='-wp-pruning'
a[a.index('-wp-no-init-const')]='-wp-init-const';a[a.index('-wp-fct')+1]=fn;a[a.index('-rte-initialized')+1]=fn
if '-wp-model' in a:i=a.index('-wp-model');del a[i:i+2]
a+=['-wp-no-filter-init','-wp-print','-wp-model','Typed']
eva_src=target/('eva/'+template+'/command.txt');ev=shlex.split(eva_src.read_text());ev=[str(entry) if x.endswith('/entry.c') else x for x in ev];ev=[x for x in ev if not x.endswith('/interfaces/callee-contracts.c')];ev[ev.index('-rte-select')+1]=fn+',socketSetTimeout,modbusClientReceiveData';ev[ev.index('-rte-initialized')+1]=fn+',socketSetTimeout,modbusClientReceiveData';ev[ev.index('-report-csv')+1]=str(w/'eva/properties.csv');ev[ev.index('-save')+1]=str(w/'eva/eva.sav');i=ev.index('-eva');ev[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns','-eva-domains','cvalue,equality','-eva-equality-through-calls','all'];a[a.index('-then'):a.index('-then')]=['-inline-calls',','.join(['osGetSystemTime','socketReceive','socketReceiveFrom']),'-generated-spec-mode','safe'];ev[ev.index('-main'):ev.index('-main')]=['-inline-calls',','.join(['osGetSystemTime','socketReceive','socketReceiveFrom']),'-generated-spec-mode','safe'];a=[x+' -include '+str(profileh) if x.startswith('-cpp-extra-args=') else x for x in a];ev=[x+' -include '+str(profileh) if x.startswith('-cpp-extra-args=') else x for x in ev]
extra={unit,wp_src,eva_src,entry,pathlib.Path(__file__),run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h',profile/'native-command.txt'}|set(view.rglob('*.[ch]'))|set(pathlib.Path('/opt/frama-c/share/frama-c/share/libc').rglob('*.h'));before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);status={}
try:
 c=['-no-eva','-lib-entry','-wp-why3-config',str(run/'why3.conf')]+a[a.index('-wp'):];c.remove('-wp-rte');c.remove('-wp-print');c[c.index('-wp-fct')+1]=fn+',proofEvaGeneratedEntry';c[c.index('-wp-report-json')+1]=str(w/'combined/report.json');c[c.index('-wp-session')+1]=str(w/'combined/session');c+=['-then','-report','-report-csv',str(w/'combined/properties.csv')]
 for mode,cmd in ([('independent',a)] if args.callee else [('eva',ev),('independent',a),('combined',ev+['-then']+c)]):
  try:v.command_run(cmd,w/mode,timeout=180)
  except (RuntimeError,subprocess.TimeoutExpired) as e:status[mode]=str(e)
  if (w/mode/'properties.csv').exists():
   rows=[x for x in csv.DictReader((w/mode/'properties.csv').open(),delimiter='\t') if x['function'] in [fn,'proofEvaGeneratedEntry','socketSetTimeout','modbusClientReceiveData']];v.write_json(w/mode/'properties.json',rows);print(mode,collections.Counter(x['status'] for x in rows),flush=True)
  if (w/mode/'report.json').exists():
   g=json.load((w/mode/'report.json').open());assert g;assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(w/mode/'command.log').read_text())==[str(len(g))];print(mode,sum(x['passed'] for x in g),len(g),flush=True)
   for x in g:
    if not x['passed']:print(x['goal'],flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);status['inputs_unchanged']=before==after;v.write_json(w/'status.json',status);assert before==after
