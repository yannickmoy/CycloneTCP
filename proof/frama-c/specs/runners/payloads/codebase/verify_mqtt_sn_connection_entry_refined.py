"""MQTT-SN idempotent and resource-free wrong-state paths with original close/clock bodies."""
import argparse,pathlib,json,sys,shlex,re,subprocess,hashlib,csv,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v;import inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--function',choices=['SearchGateway','Connect','Disconnect'],required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();view=w/'view';(view/'mqtt_sn').mkdir(parents=True);fn='mqttSnClient'+args.function;profile=run/'mqtt_sn__mqtt_sn_client.c';target=profile/'mqttSnClientSetIdentifier'
search=args.function=='SearchGateway';stable=None if search else 3 if args.function=='Connect' else 0;excluded=[0,1,5] if search else [0,2,4,5] if args.function=='Connect' else [3,4,9];valid=r'context!=\null'+(r' && destIpAddr!=\null' if search else '');invalid='!('+valid+')';inactive=' && '.join('context->state!='+str(n) for n in excluded);wrong='('+valid+')'+(' && context->state!='+str(stable) if stable is not None else '');deps='indirect:context'+(',indirect:destIpAddr' if search else '')
spec='/*@\n requires ('+valid+r') ==> \valid_read(&context->state) && \initialized(&context->state);'+'\n requires ('+valid+') ==> ('+inactive+');\n'
for req in [r'\valid(&context->state)',r'\valid_read(&context->transportProtocol) && \initialized(&context->transportProtocol)',r'\valid_read(&context->socket) && \initialized(&context->socket) && context->socket==\null',r'context->transportProtocol==MQTT_SN_TRANSPORT_PROTOCOL_DTLS ==> \valid_read(&context->dtlsContext) && \initialized(&context->dtlsContext) && context->dtlsContext==\null']:
 spec+=' requires ('+wrong+') ==> ('+req+');\n'
spec+=r' terminates \true;'+'\n'+r' exits \false;'+'\n behavior invalid:\n assumes '+invalid+';\n'+r' assigns \result \from '+deps+';\n'+r' ensures \result==ERROR_INVALID_PARAMETER;'+'\n'
if stable is not None:spec+=' behavior already_done:\n assumes '+valid+';\n assumes context->state=='+str(stable)+';\n'+r' assigns \result \from '+deps+',indirect:context->state;\n'+r' ensures \result==NO_ERROR;'+'\n'+r' ensures context->state==\old(context->state);'+'\n'
spec+=' behavior wrong_state:\n assumes '+wrong+';\n'+r' assigns \result \from '+deps+',indirect:context->state;\n'+r' assigns context->state \from '+deps+',indirect:context->state;\n'+r' ensures \result==ERROR_WRONG_STATE;'+'\n ensures context->state==MQTT_SN_CLIENT_STATE_DISCONNECTED;\n'+r' ensures \initialized(&context->state);'+'\n complete behaviors;\n disjoint behaviors;\n*/\n'
for rel in ['mqtt_sn/mqtt_sn_client.c','mqtt_sn/mqtt_sn_client.h']:
 old=(r/rel).read_text();s=old;i=s.index('error_t '+fn+'(');start=s.rfind('/*@',0,i);end=s.index('*/',start)+2
 if s[end:i].strip():assert rel.endswith('.h');start=i
 s=s[:start]+spec+s[i:]
 if rel.endswith('.c'):
  f=next(x for x in inventory.definitions(s) if x['name']==fn);body=s[f['body_start']:f['end']];mark='   while(!error)';assert body.count(mark)==1
  stable_inv=(' loop invariant context->state=='+str(stable)+' ==> error==NO_ERROR;\n') if stable is not None else '';loop='   /*@\n loop invariant '+inactive+';\n loop invariant context->state==\\at(context->state,Pre);\n'+r' loop invariant \initialized(&error) && \initialized(&context->state);'+'\n loop invariant error==NO_ERROR || error==ERROR_WRONG_STATE;\n'+stable_inv+' loop assigns error,time;\n loop variant error==NO_ERROR?1:0;\n */\n';body=body.replace(mark,loop+mark);s=s[:f['body_start']]+body+s[f['end']:]
 assert v.verify.tokens(old)==v.verify.tokens(s);s=s.replace('#include "mqtt_sn/mqtt_sn_client.h"','#include "'+str(view/'mqtt_sn/mqtt_sn_client.h')+'"').replace('#include "mqtt_sn/mqtt_sn_client_transport.h"','#include "'+str(view/'mqtt_sn/mqtt_sn_client_transport.h')+'"');(view/rel).write_text(s)
for rel in ['mqtt_sn/mqtt_sn_client_transport.c','mqtt_sn/mqtt_sn_client_transport.h']:
 old=(r/rel).read_text();i=old.index('void mqttSnClientCloseConnection(');a=old.rfind('/*@',0,i);z=old.index('*/',a)+2;assert not old[z:i].strip();s=old[:a]+old[i:];assert v.verify.tokens(old)==v.verify.tokens(s);s=s.replace('#include "mqtt_sn/mqtt_sn_client.h"','#include "'+str(view/'mqtt_sn/mqtt_sn_client.h')+'"').replace('#include "mqtt_sn/mqtt_sn_client_transport.h"','#include "'+str(view/'mqtt_sn/mqtt_sn_client_transport.h')+'"');(view/rel).write_text(s)
(view/'profile.h').write_text('#include "core/net.h"\n#include "'+str(view/'mqtt_sn/mqtt_sn_client.h')+'"\n')
clock=r.parent/'Common/os_port_none.c'
a=shlex.split((profile/'native-command.txt').read_text());a.remove('-fsyntax-only');a[1:1]=['-E','-P'];a[-1]='mqtt_sn/mqtt_sn_client.c';old=subprocess.check_output(a);a[-1]=str(view/'mqtt_sn/mqtt_sn_client.c');new=subprocess.check_output(a);assert old==new;v.write_json(w/'native.json',{'preprocessing_identical':True,'sha256':hashlib.sha256(new).hexdigest()})
entry=w/'entry.c';body='bool_t clean=Frama_C_interval(INT_MIN,INT_MAX);systime_t duration=Frama_C_unsigned_int_interval(0,4294967295U);uint16_t port=(uint16_t)Frama_C_unsigned_int_interval(0,65535);\n'
def call(ctx,addr='&addr'):
 return fn+'('+ctx+(','+addr+',port' if search else ',clean' if args.function=='Connect' else ',duration')+')'
def assertions(tag,terms):return ''.join('/*@ assert '+tag+'_'+str(i)+': '+term+'; */\n' for i,term in enumerate(terms))
for ctx,addr,tag in [('NULL','NULL','null')]+([('NULL','&addr','null_context'),('&c','NULL','null_address')] if search else []):
 body+='{MqttSnClientContext c;IpAddr addr;error_t error='+call(ctx,addr)+';\n'+assertions(tag,['error==ERROR_INVALID_PARAMETER',r'!\initialized(&c.state) && !\initialized(&addr)'])+'}\n'
if stable is not None:
 body+='{MqttSnClientContext c;c.state=(MqttSnClientState)'+str(stable)+';error_t error='+call('&c')+';\n'+assertions('already',['error==NO_ERROR','c.state=='+str(stable),r'!\initialized(&c.socket) && !\initialized(&c.dtlsContext) && !\initialized(&c.transportProtocol)'])+'}\n'
 body+='{static const MqttSnClientContext c={.state=(MqttSnClientState)'+str(stable)+'};error_t error='+call('(MqttSnClientContext*)&c')+';\n'+assertions('readonly',['error==NO_ERROR','c.state=='+str(stable)])+'}\n'
intervals={'SearchGateway':[(2,4),(6,2147483647),(2147483648,4294967295)],'Connect':[(1,1),(6,2147483647),(2147483648,4294967295)],'Disconnect':[(1,2),(5,8),(10,2147483647),(2147483648,4294967295)]}[args.function]
for lo,hi in intervals:
 for proto_lo,proto_hi in [(0,1),(2,2),(3,2147483647),(2147483648,4294967295)]:
  tag=str(lo)+'_'+str(proto_lo);body+='{MqttSnClientContext c;IpAddr addr;MqttSnClientState state=(MqttSnClientState)Frama_C_unsigned_int_interval('+str(lo)+'U,'+str(hi)+'U);MqttSnTransportProtocol protocol=(MqttSnTransportProtocol)Frama_C_unsigned_int_interval('+str(proto_lo)+'U,'+str(proto_hi)+'U);c.state=state;c.transportProtocol=protocol;c.socket=NULL;'
  if proto_lo==2:body+='c.dtlsContext=NULL;'
  body+='error_t error='+call('&c')+';\n'+assertions('wrong_'+tag,['error==ERROR_WRONG_STATE','c.state==0','c.socket==NULL','c.transportProtocol==protocol',('c.dtlsContext==NULL' if proto_lo==2 else r'!\initialized(&c.dtlsContext)'),r'!\initialized(&c.msgType) && !\initialized(&c.startTime) && !\initialized(&c.timeout) && !\initialized(&addr)'])+'}\n'
body+=r'/*@ assert deliberately_false: \false; */'+'\n';entry.write_text('#include "'+str(view/'mqtt_sn/mqtt_sn_client.c')+'"\n#include <__fc_builtin.h>\n#include <limits.h>\nvoid proofEvaGeneratedEntry(void){\n'+body+'}\n')
wp_src=target/'command.txt';a=shlex.split(wp_src.read_text());a[a.index('mqtt_sn/mqtt_sn_client.c')]=str(view/'mqtt_sn/mqtt_sn_client.c');a=[x for x in a if not x.endswith('/interfaces/callee-contracts.c') and x!='-wp-split'];a[a.index('-wp-prover')+1]='alt-ergo,z3,cvc5';i=a.index('-wp-strategy');del a[i:i+2];a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(w/'independent/report.json');a[a.index('-wp-session')+1]=str(w/'independent/session')
if '-wp-no-pruning' in a:a[a.index('-wp-no-pruning')]='-wp-pruning'
if '-wp-model' in a:
 i=a.index('-wp-model');del a[i:i+2]
a[a.index('-wp-fct')+1]=fn;a[a.index('-rte-initialized')+1]=fn
a[a.index('-then'):a.index('-then')]=[str(clock),str(view/'mqtt_sn/mqtt_sn_client_transport.c'),'-inline-calls','osGetSystemTime,mqttSnClientCloseConnection','-generated-spec-mode','safe']
a+=['-wp-no-filter-init','-wp-print','-wp-no-split-switch','-wp-model','Typed']
eva_src=target/'eva/mqttSnClientSetIdentifier/command.txt';ev=shlex.split(eva_src.read_text());ev=[str(entry) if x.endswith('/entry.c') else x for x in ev];ev=[x for x in ev if not x.endswith('/interfaces/callee-contracts.c')];ev[ev.index('-report-csv')+1]=str(w/'eva/properties.csv');ev[ev.index('-save')+1]=str(w/'eva/eva.sav');ev[ev.index('-rte-select')+1]=fn+',osGetSystemTime';ev[ev.index('-rte-initialized')+1]=fn+',osGetSystemTime';ev[ev.index('-main'):ev.index('-main')]=[str(clock),str(view/'mqtt_sn/mqtt_sn_client_transport.c'),'-inline-calls','osGetSystemTime,mqttSnClientCloseConnection','-generated-spec-mode','safe'];i=ev.index('-eva');ev[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns','-eva-domains','cvalue,equality','-eva-equality-through-calls','all']
a=[x+' -include '+str(view/'profile.h') if x.startswith('-cpp-extra-args=') else x for x in a];ev=[x+' -include '+str(view/'profile.h') if x.startswith('-cpp-extra-args=') else x for x in ev]
if '-wp-model' in ev:
 i=ev.index('-wp-model');del ev[i:i+2]
assert a.count('-wp-model')==1
extra={wp_src,eva_src,entry,pathlib.Path(__file__),run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h',profile/'native-command.txt'}|set(view.rglob('*.[ch]'))|set(pathlib.Path('/opt/frama-c/share/frama-c/share/libc').rglob('*.h'));before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);status={}
try:
 c=['-no-eva','-lib-entry','-wp-why3-config',str(run/'why3.conf')]+a[a.index('-wp'):];c.remove('-wp-rte');c.remove('-wp-print');c[c.index('-wp-fct')+1]=fn+',proofEvaGeneratedEntry';c[c.index('-wp-report-json')+1]=str(w/'combined/report.json');c[c.index('-wp-session')+1]=str(w/'combined/session');c+=['-then','-report','-report-csv',str(w/'combined/properties.csv')]
 for mode,cmd in [('eva',ev),('independent',a),('combined',ev+['-then']+c)]:
  try:v.command_run(cmd,w/mode,timeout=180)
  except (RuntimeError,subprocess.TimeoutExpired) as e:status[mode]=str(e)
  if (w/mode/'properties.csv').exists():
   rs=[x for x in csv.DictReader((w/mode/'properties.csv').open(),delimiter='\t') if x['function'] in [fn,'proofEvaGeneratedEntry']];v.write_json(w/mode/'properties.json',rs);print(mode,collections.Counter(x['status'] for x in rs),flush=True)
  if (w/mode/'report.json').exists():
   g=json.load((w/mode/'report.json').open());assert g;assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(w/mode/'command.log').read_text())==[str(len(g))];print(mode,sum(x['passed'] for x in g),len(g),flush=True)
   for x in g:
    if not x['passed']:print(x['goal'],flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);status['inputs_unchanged']=before==after;v.write_json(w/'status.json',status);assert before==after
