"""Prove MQTT Connect rejection/already-connected paths and the non-TLS saved-packet transition."""
import argparse,pathlib,json,sys,shlex,re,subprocess,csv,collections,hashlib
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v;import inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--mode',choices=['errors','saved'],required=True);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();view=w/'view';(view/'mqtt').mkdir(parents=True);fn='mqttClientConnect';source='mqtt/mqtt_client.c';profile=run/'mqtt__mqtt_client.c';target=profile/fn;proto='context->settings.transportProtocol';saved=args.mode=='saved';valid=r'context!=\null && serverIpAddr!=\null';active='('+valid+') && context->state!=3';unknown='('+proto+'!=1 && '+proto+'!=2)';cfg=(profile/'config/net_config.h').read_text();assert '#define MQTT_CLIENT_TLS_SUPPORT ENABLED' in cfg and '#define MQTT_CLIENT_WS_SUPPORT ENABLED' not in cfg
if saved:
 req=[r'serverIpAddr!=\null',r'\valid(&context->state) && \initialized(&context->state)',r'context->state==9',r'\valid(&context->packetType)',r'\valid_read(&context->settings.transportProtocol) && \initialized(&context->settings.transportProtocol)',proto+'!=2']
 deps='indirect:context,indirect:serverIpAddr,indirect:context->state,indirect:'+proto
 clauses=r' assigns \result \from '+deps+';\n'+r' assigns context->state,context->packetType \from '+deps+';\n'+r' ensures \result==NO_ERROR;'+'\n'+r' ensures context->state==3 && \initialized(&context->state);'+'\n'+r' ensures context->packetType==MQTT_PACKET_TYPE_INVALID && \initialized(&context->packetType);'+'\n'
 inv=[r'\initialized(&context->state)',r'context->state==9 || context->state==3',r'\valid(&context->state) && \valid(&context->packetType)',req[-2],req[-1],r'context->state==3 ==> context->packetType==MQTT_PACKET_TYPE_INVALID && \initialized(&context->packetType)',r'\initialized(&error) && error==NO_ERROR'];loopframe='error,context->state,context->packetType';variant='context->state==9?1:0';helpers=['mqttClientSaveSession','mqttClientChangeState']
else:
 req=['('+valid+r') ==> \valid_read(&context->state) && \initialized(&context->state)','('+valid+') ==> context->state!=2 && context->state!=4 && context->state!=6 && context->state!=8 && context->state!=9','('+valid+') && (context->state==0 || context->state==1) ==> '+unknown,'('+active+r') ==> \valid_read(&'+proto+r') && \initialized(&'+proto+')','('+active+') && ('+proto+'==1 || '+proto+r'==2) ==> \valid_read(&context->socket) && \initialized(&context->socket) && context->socket==\null','('+active+') && '+proto+r'==2 ==> \valid_read(&context->tlsContext) && \initialized(&context->tlsContext) && context->tlsContext==\null','('+active+r') ==> \valid(&context->state)']
 deps='indirect:context,indirect:serverIpAddr';state_deps=deps+',indirect:context->state';clauses=' behavior invalid:\n assumes '+r'context==\null || serverIpAddr==\null;'+'\n'+r' assigns \result \from '+deps+';\n'+r' ensures \result==ERROR_INVALID_PARAMETER;'+'\n'
 clauses+=' behavior connected:\n assumes '+valid+' && context->state==3;\n'+r' assigns \result \from '+state_deps+';\n'+r' ensures \result==NO_ERROR;'+'\n'
 for name,assume,result,fr in [('unknown_protocol','('+valid+') && (context->state==0 || context->state==1)','ERROR_INVALID_PROTOCOL',state_deps+',indirect:'+proto),('invalid_state','('+active+') && context->state!=0 && context->state!=1','ERROR_NOT_CONNECTED',state_deps)]:
  clauses+=' behavior '+name+':\n assumes '+assume+';\n'+r' assigns \result \from '+fr+';\n'+r' assigns context->state \from '+fr+';\n'+r' ensures \result=='+result+';\n'+r' ensures context->state==0 && \initialized(&context->state);'+'\n'
 clauses+=' complete behaviors;\n disjoint behaviors;\n'
 inv=req+[r'\initialized(&error)',r'error==NO_ERROR || error==ERROR_NOT_CONNECTED || error==ERROR_INVALID_PROTOCOL',r'error!=NO_ERROR ==> context->state!=3',r'error==ERROR_INVALID_PROTOCOL ==> context->state==0 || context->state==1',r'error==ERROR_NOT_CONNECTED ==> context->state!=0 && context->state!=1'];loopframe='error';variant='error==NO_ERROR?1:0';helpers=['mqttClientOpenConnection','mqttClientEstablishConnection','mqttClientCloseConnection','mqttClientChangeState']
spec='/*@\n'+''.join(' requires '+x+';\n' for x in req)+r' terminates \true;'+'\n'+r' exits \false;'+'\n'+clauses+'*/\n'
def replace_spec(s,name,replacement):
 m=re.search(r'\b(?:error_t|void) '+name+r'\(',s);assert m;i=m.start();a=s.rfind('/*@',0,i);z=s.index('*/',a)+2;assert not s[z:i].strip();return s[:a]+replacement+s[i:]
rels=['mqtt/'+n+ext for n in ['mqtt_client','mqtt_client_misc','mqtt_client_transport'] for ext in ['.c','.h']]
for rel in rels:
 old=(r/rel).read_text();s=old
 if 'error_t '+fn+'(' in s:s=replace_spec(s,fn,spec)
 for h in helpers:
  if re.search(r'\b(?:error_t|void) '+h+r'\(',s):s=replace_spec(s,h,'')
 if rel==source:
  ff=next(x for x in inventory.definitions(s) if x['name']==fn);body=s[ff['body_start']:ff['end']];mark='   while(!error)';assert body.count(mark)==1;loop='   /*@\n'+''.join(' loop invariant '+x+';\n' for x in inv)+' loop assigns '+loopframe+';\n loop variant '+variant+';\n */\n';body=body.replace(mark,loop+mark)
  if not saved:
   for marker in ['error = mqttClientOpenConnection(context);','error = mqttClientEstablishConnection(context, serverIpAddr,\n            serverPort);']:
    assert body.count(marker)==1;body=body.replace(marker,marker+'\n /*@ assert unsupported_transport_error: error==ERROR_INVALID_PROTOCOL; */')
  s=s[:ff['body_start']]+body+s[ff['end']:]
 assert v.verify.tokens(old)==v.verify.tokens(s)
 for h in ['mqtt_client','mqtt_client_misc','mqtt_client_transport']:s=s.replace('#include "mqtt/'+h+'.h"','#include "'+str(view/'mqtt'/(h+'.h'))+'"')
 (view/rel).write_text(s)
(view/'profile.h').write_text('#include "core/net.h"\n'+''.join('#include "'+str(view/'mqtt'/(h+'.h'))+'"\n' for h in ['mqtt_client','mqtt_client_misc','mqtt_client_transport']))
sources=[source,'mqtt/mqtt_client_transport.c','mqtt/mqtt_client_misc.c'];native={}
for rel in sources:
 a=shlex.split((profile/'native-command.txt').read_text());a.remove('-fsyntax-only');a[1:1]=['-E','-P'];a[-1]=rel;old=subprocess.check_output(a);a[-1]=str(view/rel);new=subprocess.check_output(a);assert old==new;native[rel]={'preprocessing_identical':True,'sha256':hashlib.sha256(new).hexdigest()}
v.write_json(w/'native.json',native)
body='IpAddr address;uint16_t port=(uint16_t)Frama_C_unsigned_int_interval(0,65535);bool_t clean=Frama_C_interval(-2147483647-1,2147483647);\n'
def asserts(tag,terms):return ''.join('/*@ assert '+tag+'_'+str(i)+': '+s+'; */\n' for i,s in enumerate(terms))
def call(ctx,addr='&address'):return 'error_t error='+fn+'('+ctx+','+addr+',port,clean);\n'
if not saved:
 for tag,ctx,addr in [('null','NULL','NULL'),('null_context','NULL','&address'),('null_address','&c','NULL')]:body+='{MqttClientContext c;'+call(ctx,addr)+asserts('invalid_'+tag,['error==ERROR_INVALID_PARAMETER',r'!\initialized(&c.state)',r'!\initialized(&address)'])+'}\n'
 body+='{MqttClientContext c;c.state=3;'+call('&c')+asserts('already',['error==NO_ERROR','c.state==3',r'!\initialized(&c.settings.transportProtocol)',r'!\initialized(&c.packetType)',r'!\initialized(&address)'])+'}\n'
 body+='{static const MqttClientContext c={.state=3};'+call('(MqttClientContext*)&c')+asserts('readonly',['error==NO_ERROR','c.state==3','c.settings.transportProtocol==0'])+'}\n'
pranges=[(0,0),(1,1),(3,2147483647),(2147483648,4294967295)]+([] if saved else [(2,2)])
sranges=[(9,9)] if saved else [(0,1),(5,5),(7,7),(10,2147483647),(2147483648,4294967295)]
for lo,hi in pranges:
 for sl,sh in sranges:
  if not saved and sl==0 and lo in [1,2]:continue
  tag=str(lo)+'_'+str(sl);body+='{MqttClientContext c;MqttTransportProtocol protocol=(MqttTransportProtocol)Frama_C_unsigned_int_interval('+str(lo)+'U,'+str(hi)+'U);MqttClientState state=(MqttClientState)Frama_C_unsigned_int_interval('+str(sl)+'U,'+str(sh)+'U);c.settings.transportProtocol=protocol;c.state=state;'
  if not saved and lo in [1,2]:body+='c.socket=NULL;'
  if not saved and lo==2:body+='c.tlsContext=NULL;'
  body+=call('&c');terms=['error=='+('NO_ERROR' if saved else 'ERROR_INVALID_PROTOCOL' if sl==0 else 'ERROR_NOT_CONNECTED'),'c.state=='+('3' if saved else '0'),'c.settings.transportProtocol==protocol']+[r'!\initialized(&'+x+')' for x in ['c.startTime','c.settings.timeout','c.packet','c.packetLen','address']]
  terms+=['c.packetType==MQTT_PACKET_TYPE_INVALID' if saved else r'!\initialized(&c.packetType)',r'\initialized(&c.packetType)' if saved else r'\initialized(&c.state)']
  if saved or lo not in [1,2]:terms+=[r'!\initialized(&c.socket)']
  else:terms+=['c.socket==NULL']
  if saved or lo!=2:terms+=[r'!\initialized(&c.tlsContext)']
  else:terms+=['c.tlsContext==NULL']
  body+=asserts('case_'+tag,terms)+'}\n'
body+=r'/*@ assert deliberately_false: \false; */'+'\n';entry=w/'entry.c';entry.write_text(''.join('#include "'+str(view/src)+'"\n' for src in sources)+'#include <__fc_builtin.h>\nvoid proofEvaGeneratedEntry(void){\n'+body+'}\n')
wp_src=target/'command.txt';a=shlex.split(wp_src.read_text());a[a.index(source)]=str(view/source);a=[x for x in a if not x.endswith('/interfaces/callee-contracts.c') and x!='-wp-split'];a[a.index('-wp-prover')+1]='alt-ergo,z3,cvc5';i=a.index('-wp-strategy');del a[i:i+2];a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(w/'independent/report.json');a[a.index('-wp-session')+1]=str(w/'independent/session');a[a.index('-wp-no-pruning')]='-wp-pruning';a[a.index('-wp-fct')+1]=fn;a[a.index('-rte-initialized')+1]=fn;a+=['-wp-no-filter-init','-wp-print','-wp-no-split-switch','-wp-model','Typed']
eva_src=target/('eva/'+fn+'/command.txt');ev=shlex.split(eva_src.read_text());ev=[str(entry) if x.endswith('/entry.c') else x for x in ev];ev=[x for x in ev if not x.endswith('/interfaces/callee-contracts.c')];ev[ev.index('-report-csv')+1]=str(w/'eva/properties.csv');ev[ev.index('-save')+1]=str(w/'eva/eva.sav');ev[ev.index('-rte-select')+1]=fn;ev[ev.index('-rte-initialized')+1]=fn;i=ev.index('-eva');ev[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns','-eva-domains','cvalue,equality','-eva-equality-through-calls','all'];a=[x+' -include '+str(view/'profile.h') if x.startswith('-cpp-extra-args=') else x for x in a];ev=[x+' -include '+str(view/'profile.h') if x.startswith('-cpp-extra-args=') else x for x in ev]
for src in sources[1:]:a.insert(a.index('-then'),str(view/src))
if helpers:
 a[a.index('-then'):a.index('-then')]=['-inline-calls',','.join(helpers)];ev[ev.index('-main'):ev.index('-main')]=['-inline-calls',','.join(helpers)]
a[a.index('-then'):a.index('-then')]=['-generated-spec-mode','safe'];ev[ev.index('-main'):ev.index('-main')]=['-generated-spec-mode','safe']
extra={wp_src,eva_src,entry,pathlib.Path(__file__),run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h',profile/'native-command.txt'}|set(view.rglob('*.[ch]'))|set(pathlib.Path('/opt/frama-c/share/frama-c/share/libc').rglob('*.h'));before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);status={}
try:
 c=['-no-eva','-lib-entry','-wp-why3-config',str(run/'why3.conf')]+a[a.index('-wp'):];c.remove('-wp-rte');c.remove('-wp-print');c[c.index('-wp-fct')+1]=fn+',proofEvaGeneratedEntry';c[c.index('-wp-report-json')+1]=str(w/'combined/report.json');c[c.index('-wp-session')+1]=str(w/'combined/session');c+=['-then','-report','-report-csv',str(w/'combined/properties.csv')]
 for mode,cmd in [('eva',ev),('independent',a),('combined',ev+['-then']+c)]:
  try:v.command_run(cmd,w/mode,timeout=180)
  except (RuntimeError,subprocess.TimeoutExpired) as e:status[mode]=str(e)
  if (w/mode/'properties.csv').exists():
   rs=[x for x in csv.DictReader((w/mode/'properties.csv').open(),delimiter='\t') if x['function'] in [fn,'proofEvaGeneratedEntry']];v.write_json(w/mode/'properties.json',rs);print(mode,collections.Counter(x['status'] for x in rs),flush=True)
  if (w/mode/'report.json').exists():
   g=json.loads((w/mode/'report.json').read_text());assert g;assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(w/mode/'command.log').read_text())==[str(len(g))];print(mode,sum(x['passed'] for x in g),len(g),flush=True)
   for x in g:
    if not x['passed']:print(x['goal'],flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);status['inputs_unchanged']=before==after;v.write_json(w/'status.json',status);assert before==after
