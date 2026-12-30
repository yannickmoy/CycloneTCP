"""Client initialization with the original default getter, TLS reset and network generator."""
import argparse,pathlib,json,sys,shlex,re,subprocess,csv,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v;import inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--invalid',action='store_true');p.add_argument('--callees',action='store_true');args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();view=w/'view';(view/'modbus').mkdir(parents=True);fn='modbusClientInit';source='modbus/modbus_client.c';profile=run/'modbus__modbus_client.c';template=fn;target=profile/fn;helpers=['tlsInitSessionState','netGetDefaultContext'];clock=r.parent/'Common/os_port_none.c';tls=r.parent/'CycloneSSL/tls/tls.c';net=(r/'core/net.c').read_text();misc=(r/'core/net_misc.c').read_text()
spec=r'''/*@
 requires context!=\null ==> \valid(context);
 requires context!=\null ==> \initialized(&netDefaultContext) && \valid(netDefaultContext);
 requires context!=\null ==> \initialized(&netDefaultContext->running) && \initialized(&netDefaultContext->entropy) && \initialized(netDefaultContext->randState.s+(0 .. 35));
 requires context!=\null ==> \separated(context,netDefaultContext,&netDefaultContext);
 terminates \true; exits \false;
 behavior absent:
 assumes context==\null;
 assigns \result \from indirect:context;
 ensures \result==ERROR_INVALID_PARAMETER;
 behavior present:
 assumes context!=\null;
 assigns *context \from netDefaultContext,netDefaultContext->randState.s[0 .. 35],netDefaultContext->entropy,indirect:context,indirect:netDefaultContext,indirect:netDefaultContext->running;
 assigns netDefaultContext->randState.s[0 .. 35] \from netDefaultContext->randState.s[0 .. 35],indirect:context,indirect:netDefaultContext;
 assigns \result \from indirect:context;
 ensures \result==NO_ERROR;
 ensures \initialized(context) && \initialized(netDefaultContext->randState.s+(0 .. 35));
 ensures context->netContext==\old(netDefaultContext);
 ensures context->state==MODBUS_CLIENT_STATE_DISCONNECTED && context->timeout==MODBUS_CLIENT_DEFAULT_TIMEOUT && context->unitId==MODBUS_DEFAULT_UNIT_ID;
 ensures context->socket==\null && context->tlsContext==\null && context->tlsInitCallback==\null;
 ensures context->tlsSession.ticket==\null && context->tlsSession.ticketAlpn==\null && context->tlsSession.serverName==\null;
 ensures context->requestAduLen==0 && context->requestAduPos==0 && context->responseAduLen==0 && context->responseAduPos==0;
 complete behaviors; disjoint behaviors;
*/
'''
if args.invalid:spec=r'''/*@ requires context==\null; terminates \true; exits \false; assigns \result \from indirect:context; ensures \result==ERROR_INVALID_PARAMETER; */'''+'\n'
for rel in [source,source[:-1]+'h']:
 old=(r/rel).read_text();i=old.index('error_t '+fn+'(');aa=old.rfind('/*@',0,i);z=old.index('*/',aa)+2 if aa>=0 else 0;s=old[:aa]+spec+old[i:] if aa>=0 and not old[z:i].strip() else old[:i]+spec+old[i:];assert v.verify.tokens(old)==v.verify.tokens(s);s=s.replace('#include "modbus/modbus_client.h"','#include "'+str(view/'modbus/modbus_client.h')+'"');(view/rel).write_text(s)
decl='static NetContext *netDefaultContext;';assert net.count(decl)==1
profileh=view/'profile.h';profileh.write_text('#ifndef PROOF_CLIENT_INIT_PROFILE\n#define PROOF_CLIENT_INIT_PROFILE\n#include "core/net.h"\n'+decl+'\n#include "'+str(view/'modbus/modbus_client.h')+'"\n#if MODBUS_CLIENT_TLS_SUPPORT != ENABLED || NET_RTOS_SUPPORT != DISABLED || !defined(_OS_PORT_NONE_H) || TLS_MAX_VERSION < TLS_VERSION_1_3 || TLS_SNI_SUPPORT != ENABLED\n#error Recorded TLS enabled no-RTOS profile required\n#endif\n#endif\n')
selected=[('core/net.c',net,'netGetDefaultContext',False),('core/net.c',net,'netGetRand',True),('core/net.c',net,'netLock',True),('core/net.c',net,'netUnlock',True),('core/net_misc.c',misc,'netGenerateRand',True),('core/net_misc.c',misc,'netGenerateRandBit',True),(str(tls),tls.read_text(),'tlsInitSessionState',False)];parts=[]
for src,text,name,contract in selected:
 f=next(x for x in inventory.definitions(text) if x['name']==name);c=''
 if contract:
  aa=text.rfind('/*@',0,f['start']);z=text.index('*/',aa)+2;assert text[z:f['start']].strip() in ['', '#endif'];c=text[aa:z]+'\n'
 body=text[f['start']:f['end']]
 if name=='netGenerateRand':
  c=c.replace(r'   ensures \initialized(context->randState.s + (0 .. 35));',r'   ensures \initialized(context->randState.s + (0 .. 35));'+'\n'+r'   ensures \initialized{Pre}(&context->running) ==> \initialized(&context->running);')
  body=body.replace(r'      loop invariant \initialized(context->randState.s + (0 .. 35));',r'      loop invariant \initialized(context->randState.s + (0 .. 35));'+'\n'+r'      loop invariant \initialized{Pre}(&context->running) ==> \initialized(&context->running);')
 parts.append(c+body)
helper=view/'helpers.c';helper.write_text('#include "'+str(profileh)+'"\n'+'\n'.join(parts)+'\n');unit=w/'unit.c';unit.write_text('#include "'+str(helper)+'"\n#include "'+str(view/source)+'"\n#undef TRACE_LEVEL\n#include "'+str(clock)+'"\n')
an=shlex.split((profile/'native-command.txt').read_text());an.remove('-fsyntax-only');an[1:1]=['-E','-P'];old=subprocess.check_output(an);an[-1]=str(view/source);new=subprocess.check_output(an);assert old==new;an[-1]=str(unit);joined=subprocess.check_output(an,text=True);audit=[]
for src,text,name,c in selected+[(source,'',fn,False),(str(clock),'','osAcquireMutex',False),(str(clock),'','osReleaseMutex',False)]:
 an[-1]=src;separate=subprocess.check_output(an,text=True);f1=next(x for x in inventory.definitions(joined) if x['name']==name);f2=next(x for x in inventory.definitions(separate) if x['name']==name);assert v.verify.tokens(joined[f1['start']:f1['end']])==v.verify.tokens(separate[f2['start']:f2['end']]);audit.append(name)
v.write_json(w/'source-audit.json',{'native_amalgamation_body_identity':audit,'tls_enabled':True,'rtos_enabled':False,'original_static_default_context_declaration':decl})
def ass(tag,terms):return ''.join('/*@ assert '+tag+'_'+str(i)+': '+term+'; */\n' for i,term in enumerate(terms))
body='{error_t e='+fn+'(NULL);'+ass('null',['e==ERROR_INVALID_PARAMETER'])+'}\n'
if not args.invalid:
 for mode in range(3):
  body+='{ModbusClientContext c;NetContext net;netDefaultContext=&net;net.running='+('0' if mode==0 else 'Frama_C_int_interval(1,2147483647)' if mode==1 else 'Frama_C_int_interval(-2147483647-1,-1)')+';net.entropy=Frama_C_unsigned_int_interval(0,4294967295U);'
  for i in range(36):body+='net.randState.s['+str(i)+']=(uint8_t)Frama_C_unsigned_int_interval(0,255);'
  body+='error_t e='+fn+'(&c);'+ass('init'+str(mode),['e==NO_ERROR','c.netContext==&net','c.state==MODBUS_CLIENT_STATE_DISCONNECTED && c.timeout==MODBUS_CLIENT_DEFAULT_TIMEOUT && c.unitId==MODBUS_DEFAULT_UNIT_ID','c.socket==NULL && c.tlsContext==NULL',r'\initialized(&c)',r'!\initialized(&net.interfaces) && !\initialized(&net.randState.counter)'])+'}\n'
body+=r'/*@ assert deliberately_false: \false; */'+'\n';entry=w/'entry.c';entry.write_text('#include "'+str(unit)+'"\n#include <__fc_builtin.h>\nvoid proofEvaGeneratedEntry(void){\n'+body+'}\n')
wp_src=target/'command.txt';a=shlex.split(wp_src.read_text());a[a.index(source)]=str(unit);a=[x for x in a if not x.endswith('/interfaces/callee-contracts.c') and x!='-wp-split'];a[a.index('-wp-prover')+1]='alt-ergo,z3,cvc5';i=a.index('-wp-strategy');del a[i:i+2];a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(w/'independent/report.json');a[a.index('-wp-session')+1]=str(w/'independent/session')
if '-wp-no-pruning' in a:a[a.index('-wp-no-pruning')]='-wp-pruning'
a[a.index('-wp-no-init-const')]='-wp-init-const';a[a.index('-wp-fct')+1]=fn;a[a.index('-rte-initialized')+1]=fn
if '-wp-model' in a:i=a.index('-wp-model');del a[i:i+2]
a+=['-wp-no-filter-init','-wp-print','-wp-model','Typed']
eva_src=target/('eva/'+template+'/command.txt');ev=shlex.split(eva_src.read_text());ev=[str(entry) if x.endswith('/entry.c') else x for x in ev];ev=[x for x in ev if not x.endswith('/interfaces/callee-contracts.c')];ev[ev.index('-rte-select')+1]=fn;ev[ev.index('-rte-initialized')+1]=fn;ev[ev.index('-report-csv')+1]=str(w/'eva/properties.csv');ev[ev.index('-save')+1]=str(w/'eva/eva.sav');i=ev.index('-eva');ev[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns']
if args.callees:
 fn='netGetRand,netGenerateRand,netGenerateRandBit,netLock,netUnlock'
 a[a.index('-wp-fct')+1]=fn;a[a.index('-rte-initialized')+1]=fn
 a.insert(a.index('-then'),str((b/'strategies/net_random_shift.c').resolve()));a+=['-wp-strategy','RandShiftCases'];a[a.index('-wp-prover')+1]='tip,alt-ergo,z3,cvc5';helpers=['osAcquireMutex','osReleaseMutex'];a[a.index('-wp-timeout')+1]='3'
if helpers:
 a[a.index('-then'):a.index('-then')]=['-inline-calls',','.join(helpers),'-generated-spec-mode','safe'];ev[ev.index('-main'):ev.index('-main')]=['-inline-calls',','.join(helpers),'-generated-spec-mode','safe']
# The main unit includes its profile itself; do not inject its static declaration into strategy units.
extra={unit,wp_src,eva_src,entry,pathlib.Path(__file__),run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h',profile/'native-command.txt'}|set(view.rglob('*.[ch]'))|set(pathlib.Path('/opt/frama-c/share/frama-c/share/libc').rglob('*.h'));before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);status={}
try:
 c=['-no-eva','-lib-entry','-wp-why3-config',str(run/'why3.conf')]+a[a.index('-wp'):];c.remove('-wp-rte');c.remove('-wp-print');c[c.index('-wp-fct')+1]=fn+',proofEvaGeneratedEntry';c[c.index('-wp-report-json')+1]=str(w/'combined/report.json');c[c.index('-wp-session')+1]=str(w/'combined/session');c+=['-then','-report','-report-csv',str(w/'combined/properties.csv')]
 for mode,cmd in ([('independent',a)] if args.callees else [('eva',ev),('independent',a),('combined',ev+['-then']+c)]):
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
