"""Prove unsupported MQTT transports and guarded missing-handle wait errors with all profile features retained."""
import argparse,pathlib,json,sys,shlex,re,subprocess,csv,collections,hashlib
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v;import inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--function',choices=['OpenConnection','EstablishConnection','SendData','ReceiveData','WaitForData'],required=True);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();view=w/'view';(view/'mqtt').mkdir(parents=True);fn='mqttClient'+args.function;source='mqtt/mqtt_client_transport.c';profile=run/source.replace('/','__');target=profile/fn;proto='context->settings.transportProtocol';unknown='('+proto+'!=1 && '+proto+'!=2 && '+proto+'!=3 && '+proto+'!=4)';wait=args.function=='WaitForData';receive=args.function=='ReceiveData';cfg=(profile/'config/net_config.h').read_text();assert all('#define '+x+' ENABLED' in cfg for x in ['MQTT_CLIENT_TLS_SUPPORT','MQTT_CLIENT_WS_SUPPORT','WEB_SOCKET_TLS_SUPPORT'])
req=[r'\valid_read(&'+proto+r') && \initialized(&'+proto+')']
if wait:
 req+=[proto+'!=1',proto+r'==2 ==> \valid_read(&context->tlsContext) && \initialized(&context->tlsContext) && context->tlsContext==\null','('+proto+'==3 || '+proto+r'==4) ==> \valid_read(&context->webSocket) && \initialized(&context->webSocket)',proto+r'==3 ==> context->webSocket==\null',proto+r'==4 && context->webSocket!=\null ==> \valid_read(&context->webSocket->tlsContext) && \initialized(&context->webSocket->tlsContext) && context->webSocket->tlsContext==\null']
else:req+=[unknown]
if receive:req+=[r'\valid(received)',r'\separated(received,&context->settings.transportProtocol)']
spec='/*@\n'+''.join(' requires '+x+';\n' for x in req)+r' terminates \true;'+'\n'+r' exits \false;'+'\n'
deps='indirect:context,indirect:'+proto
if wait:
 branches=[('unknown',unknown,deps,'ERROR_INVALID_PROTOCOL'),('tls_empty',proto+'==2',deps+',indirect:context->tlsContext','ERROR_FAILURE'),('ws_empty',proto+'==3',deps+',indirect:context->webSocket','ERROR_FAILURE'),('wss_empty',proto+r'==4 && context->webSocket==\null',deps+',indirect:context->webSocket','ERROR_FAILURE'),('wss_no_tls',proto+r'==4 && context->webSocket!=\null',deps+',indirect:context->webSocket,indirect:context->webSocket->tlsContext','ERROR_FAILURE')]
 for name,assume,fr,result in branches:spec+=' behavior '+name+':\n assumes '+assume+';\n'+r' assigns \result \from '+fr+';\n'+r' ensures \result=='+result+';\n'+r' ensures context->settings.transportProtocol==\old(context->settings.transportProtocol);'+'\n'
 spec+=' complete behaviors;\n disjoint behaviors;\n'
else:
 spec+=r' assigns \result \from '+deps+';\n'
 if receive:spec+=r' assigns *received \from indirect:received;'+'\n'+r' ensures *received==0 && \initialized(received);'+'\n'
 spec+=r' ensures \result==ERROR_INVALID_PROTOCOL;'+'\n'+r' ensures context->settings.transportProtocol==\old(context->settings.transportProtocol);'+'\n'
spec+='*/\n'
for rel in [source,source[:-1]+'h']:
 old=(r/rel).read_text();i=old.index('error_t '+fn+'(');a=old.rfind('/*@',0,i);z=old.index('*/',a)+2;assert not old[z:i].strip();s=old[:a]+spec+old[i:];assert v.verify.tokens(old)==v.verify.tokens(s);s=s.replace('#include "mqtt/mqtt_client_transport.h"','#include "'+str(view/'mqtt/mqtt_client_transport.h')+'"');(view/rel).write_text(s)
(view/'profile.h').write_text('#include "core/net.h"\n#include "mqtt/mqtt_client.h"\n#include "'+str(view/'mqtt/mqtt_client_transport.h')+'"\n')
a=shlex.split((profile/'native-command.txt').read_text());a.remove('-fsyntax-only');a[1:1]=['-E','-P'];old=subprocess.check_output(a);a[-1]=str(view/source);new=subprocess.check_output(a);assert old==new;v.write_json(w/'native.json',{'preprocessing_identical':True,'sha256':hashlib.sha256(new).hexdigest(),'tls_enabled':True,'websocket_enabled':True,'websocket_tls_enabled':True})
body='char data;IpAddr address;size_t length=(size_t)Frama_C_unsigned_long_long_interval(0,18446744073709551615ULL);uint_t flags=Frama_C_unsigned_int_interval(0,4294967295U);systime_t timeout=Frama_C_unsigned_int_interval(0,4294967295U);uint16_t port=(uint16_t)Frama_C_unsigned_int_interval(0,65535);\n'
def asserts(tag,terms):return ''.join('/*@ assert '+tag+'_'+str(i)+': '+s+'; */\n' for i,s in enumerate(terms))
def call(ctx,dat='&data',out='&output',addr='&address'):
 tail='' if args.function=='OpenConnection' else ','+addr+',port' if args.function=='EstablishConnection' else ','+dat+',length,'+out+',flags' if args.function in ['SendData','ReceiveData'] else ',timeout';return 'error_t error='+fn+'('+ctx+tail+');\n'
for lo,hi in [(0,0),(5,2147483647),(2147483648,4294967295)]:
 for nullargs in [False,True]:
  tag=str(lo)+'_'+str(int(nullargs));body+='{MqttClientContext c;MqttTransportProtocol protocol=(MqttTransportProtocol)Frama_C_unsigned_int_interval('+str(lo)+'U,'+str(hi)+'U);c.settings.transportProtocol=protocol;size_t output=0x5aa5;'+call('&c',dat='NULL' if nullargs else '&data',out='&output' if receive or not nullargs else 'NULL',addr='NULL' if nullargs else '&address');terms=['error==ERROR_INVALID_PROTOCOL','c.settings.transportProtocol==protocol','output=='+('0' if receive else '0x5aa5')]+[r'!\initialized(&'+x+')' for x in ['c.state','c.socket','c.tlsContext','c.webSocket','c.packet','c.settings.timeout','data','address']];body+=asserts('unsupported_'+tag,terms)+'}\n'
if receive:
 for out in ['&c.packetLen','&c.packetPos']:
  tag='alias_'+out.split('.')[-1];body+='{MqttClientContext c;c.settings.transportProtocol=0;'+call('&c',dat='(void*)'+out,out=out)+asserts(tag,['error==ERROR_INVALID_PROTOCOL','c.settings.transportProtocol==0','*('+out+')==0',r'\initialized('+out+')',r'!\initialized(&c.socket)'])+'}\n'
for protocol in [0,5,2147483647,2147483648,4294967295]:
 body+='{static const MqttClientContext c={.settings.transportProtocol=(MqttTransportProtocol)'+str(protocol)+'U};'+('size_t output;' if receive else 'static const size_t output=0x5aa5;')+call('(MqttClientContext*)&c',out='&output' if receive else '(size_t*)&output')+asserts('readonly_'+str(protocol),['error==ERROR_INVALID_PROTOCOL','c.settings.transportProtocol=='+str(protocol)+'U','output=='+('0' if receive else '0x5aa5')])+'}\n'
if wait:
 for protocol,nested in [(2,False),(3,False),(4,False),(4,True)]:
  tag=str(protocol)+'_'+str(int(nested));body+='{MqttClientContext c;WebSocket ws;c.settings.transportProtocol=(MqttTransportProtocol)'+str(protocol)+'U;'
  body+=('c.tlsContext=NULL;' if protocol==2 else 'ws.tlsContext=NULL;c.webSocket=&ws;' if nested else 'c.webSocket=NULL;');body+=call('&c');terms=['error==ERROR_FAILURE','c.settings.transportProtocol=='+str(protocol)+'U',r'!\initialized(&c.state)',r'!\initialized(&c.socket)',r'!\initialized(&c.settings.timeout)',r'!\initialized(&ws.socket)']
  if protocol==2:terms+=['c.tlsContext==NULL',r'!\initialized(&c.webSocket)']
  elif nested:terms+=['c.webSocket==&ws','ws.tlsContext==NULL',r'!\initialized(&c.tlsContext)']
  else:terms+=['c.webSocket==NULL',r'!\initialized(&c.tlsContext)',r'!\initialized(&ws.tlsContext)']
  body+=asserts('empty_'+tag,terms)+'}\n'
 for protocol in [2,3,4]:body+='{static const MqttClientContext c={.settings.transportProtocol=(MqttTransportProtocol)'+str(protocol)+'U};'+call('(MqttClientContext*)&c')+asserts('readonly_empty_'+str(protocol),['error==ERROR_FAILURE','c.settings.transportProtocol=='+str(protocol)+'U','c.socket==NULL','c.webSocket==NULL','c.tlsContext==NULL'])+'}\n'
 body+='{static const WebSocket ws={.tlsContext=NULL};const MqttClientContext c={.settings.transportProtocol=MQTT_TRANSPORT_PROTOCOL_WSS,.webSocket=(WebSocket*)&ws};'+call('(MqttClientContext*)&c')+asserts('readonly_nested',['error==ERROR_FAILURE','c.webSocket==&ws','ws.tlsContext==NULL','ws.socket==NULL'])+'}\n'
body+=r'/*@ assert deliberately_false: \false; */'+'\n';entry=w/'entry.c';entry.write_text('#include "'+str(view/source)+'"\n#include <__fc_builtin.h>\nvoid proofEvaGeneratedEntry(void){\n'+body+'}\n')
wp_src=target/'command.txt';a=shlex.split(wp_src.read_text());a[a.index(source)]=str(view/source);a=[x for x in a if not x.endswith('/interfaces/callee-contracts.c') and x!='-wp-split'];a[a.index('-wp-prover')+1]='alt-ergo,z3,cvc5';i=a.index('-wp-strategy');del a[i:i+2];a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(w/'independent/report.json');a[a.index('-wp-session')+1]=str(w/'independent/session');a[a.index('-wp-no-pruning')]='-wp-pruning';a[a.index('-wp-fct')+1]=fn;a[a.index('-rte-initialized')+1]=fn;a+=['-wp-no-filter-init','-wp-print','-wp-no-split-switch','-wp-model','Typed']
eva_src=target/('eva/'+fn+'/command.txt');ev=shlex.split(eva_src.read_text());ev=[str(entry) if x.endswith('/entry.c') else x for x in ev];ev=[x for x in ev if not x.endswith('/interfaces/callee-contracts.c')];ev[ev.index('-report-csv')+1]=str(w/'eva/properties.csv');ev[ev.index('-save')+1]=str(w/'eva/eva.sav');ev[ev.index('-rte-select')+1]=fn;ev[ev.index('-rte-initialized')+1]=fn;i=ev.index('-eva');ev[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns','-eva-domains','cvalue,equality','-eva-equality-through-calls','all'];a=[x+' -include '+str(view/'profile.h') if x.startswith('-cpp-extra-args=') else x for x in a];ev=[x+' -include '+str(view/'profile.h') if x.startswith('-cpp-extra-args=') else x for x in ev]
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
