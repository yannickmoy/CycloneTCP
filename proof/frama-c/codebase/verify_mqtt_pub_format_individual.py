"""Check four fixed-size MQTT publication acknowledgements and both serializers."""
import argparse,pathlib,json,sys,shlex,re,subprocess,hashlib,csv,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--implementation',choices=['modular','inlined'],required=True);p.add_argument('--buffer-size',type=int,choices=[1,2,3,4,5,6,7,1024],default=1024);p.add_argument('--function',choices=['all','PubAck','PubRec','PubRel','PubComp'],default='all');args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();view=w/'view';(view/'mqtt').mkdir(parents=True);names=['mqttClientFormatPubAck','mqttClientFormatPubRec','mqttClientFormatPubRel','mqttClientFormatPubComp'];names=[x for x in names if args.function=='all' or x=='mqttClientFormat'+args.function];fn=names[0];profile=run/'mqtt__mqtt_client_packet.c';target=profile/fn;helper='mqttSerializeHeader'
def spec(byte):
 if args.buffer_size<7:return r'''/*@
 requires \object_pointer(&context->buffer[0]);
 terminates \true;
 exits \false;
 assigns \result \from \nothing;
 ensures \result==ERROR_BUFFER_OVERFLOW;
*/
'''
 return r'''/*@
 requires \object_pointer(&context->buffer[0]);
 requires \valid(context->buffer+(MQTT_MAX_HEADER_SIZE-2 .. MQTT_MAX_HEADER_SIZE+1));
 requires \valid(&context->packet) && \valid(&context->packetLen);
 terminates \true;
 exits \false;
 assigns context->buffer[MQTT_MAX_HEADER_SIZE-2],context->packetLen \from indirect:context;
 assigns context->buffer[MQTT_MAX_HEADER_SIZE-1] \from indirect:context;
 assigns context->buffer[MQTT_MAX_HEADER_SIZE .. MQTT_MAX_HEADER_SIZE+1] \from packetId,indirect:context;
 assigns context->packet \from context,indirect:context;
 assigns \result \from \nothing;
 ensures \result==NO_ERROR;
 ensures context->packet==context->buffer+MQTT_MAX_HEADER_SIZE-2;
 ensures context->packetLen==4;
 ensures context->buffer[MQTT_MAX_HEADER_SIZE-2]=='''+str(byte)+r''' && context->buffer[MQTT_MAX_HEADER_SIZE-1]==2;
 ensures context->buffer[MQTT_MAX_HEADER_SIZE]==((packetId>>8)&255) && context->buffer[MQTT_MAX_HEADER_SIZE+1]==(packetId&255);
 ensures \initialized(&context->packet) && \initialized(&context->packetLen);
 ensures \initialized(context->buffer+(MQTT_MAX_HEADER_SIZE-2 .. MQTT_MAX_HEADER_SIZE+1));
*/
'''
for name in ['mqtt/mqtt_client_packet.c','mqtt/mqtt_client_packet.h','mqtt/mqtt_client_misc.c','mqtt/mqtt_client_misc.h']:
 old=(r/name).read_text();s=old
 if 'packet.' in name:
  for f,byte in [(f,{'mqttClientFormatPubAck':64,'mqttClientFormatPubRec':80,'mqttClientFormatPubRel':98,'mqttClientFormatPubComp':112}[f]) for f in names]:
   i=s.index('error_t '+f+'(');a=s.rfind('/*@',0,i);z=s.index('*/',a)+2;assert not s[z:i].strip();s=s[:a]+spec(byte)+s[i:]
 elif args.implementation=='inlined':
  for hfn in [helper,'mqttSerializeShort']:
   i=s.index('error_t '+hfn+'(');a=s.rfind('/*@',0,i);z=s.index('*/',a)+2;assert not s[z:i].strip();s=s[:a]+s[i:]
  if name.endswith('.c'):
   i=s.index('error_t '+helper+'(');j=s.index('   for(i = 0; i < k; i++)',i);a=s.rfind('/*@',i,j);z=s.index('*/',a)+2;loop=r'''/*@
 loop invariant 0<=i<=1 && k==1 && n==MQTT_MAX_HEADER_SIZE-2;
 loop invariant remainingLen==(i==0?2:0);
 loop invariant \initialized(&i) && \initialized(&n) && \initialized(&k) && \initialized(&remainingLen) && \initialized(&header);
 loop invariant header->type==type && header->dup==0 && header->qos==qos && header->retain==0;
 loop invariant i==0 || (header->length[0]==2 && \initialized(&header->length[0]));
 loop assigns i,remainingLen,header->length[0];
 loop variant 1-i;
 */''';s=s[:a]+loop+s[z:]
 assert v.verify.tokens(old)==v.verify.tokens(s)
 for h in ['mqtt_client_packet.h','mqtt_client_misc.h']:s=s.replace('#include "mqtt/'+h+'"','#include "'+str(view/'mqtt'/h)+'"')
 (view/name).write_text(s)
(view/'profile.h').write_text('#include "core/net.h"\n#include "mqtt/mqtt_client.h"\n#include "'+str(view/'mqtt/mqtt_client_misc.h')+'"\n#include "'+str(view/'mqtt/mqtt_client_packet.h')+'"\n')
checks={}
for name in ['mqtt/mqtt_client_packet.c','mqtt/mqtt_client_misc.c']:
 a=shlex.split((profile/'native-command.txt').read_text());a.remove('-fsyntax-only');a[1:1]=['-E','-P','-DMQTT_CLIENT_BUFFER_SIZE='+str(args.buffer_size)];a[-1]=name;old=subprocess.check_output(a);a[-1]=str(view/name);new=subprocess.check_output(a);assert old==new;checks[name]={'preprocessing_identical':True,'sha256':hashlib.sha256(new).hexdigest()}
v.write_json(w/'native.json',checks);a.remove('-P');a.insert(1,'-dM');macros=subprocess.check_output(a,text=True);(w/'native-macros.txt').write_text(macros);assert '#define MQTT_CLIENT_SUPPORT ENABLED' in macros and '#define MQTT_MAX_HEADER_SIZE 5' in macros and ('#define MQTT_CLIENT_BUFFER_SIZE '+str(args.buffer_size)) in macros
entry=w/'entry.c';body=''
for f,byte in [(f,{'mqttClientFormatPubAck':64,'mqttClientFormatPubRec':80,'mqttClientFormatPubRel':98,'mqttClientFormatPubComp':112}[f]) for f in names]:
 for value in [None,0,1,255,256,32767,32768,65535]:
  tag=f+'_'+str(value);expr='Frama_C_interval(0,65535)' if value is None else str(value)
  body+='{MqttClientContext context;uint16_t id='+expr+';error_t error='+f+'(&context,id);\n'
  if args.buffer_size>=7:
    body+='/*@ assert '+tag+'_status: error==NO_ERROR; */\n'
    body+='/*@ assert '+tag+'_packet: context.packet==context.buffer+3 && context.packetLen==4; */\n'
    body+='/*@ assert '+tag+'_bytes: context.buffer[3]=='+str(byte)+' && context.buffer[4]==2 && context.buffer[5]==((id>>8)&255) && context.buffer[6]==(id&255); */\n'
    body+=r'/*@ assert '+tag+r'_initialized: \initialized(&context.packet) && \initialized(&context.packetLen) && \initialized(context.buffer+(3 .. 6)); */'+'\n'
    body+=r'/*@ assert '+tag+r'_frame: !\initialized(&context.state) && !\initialized(&context.packetPos); */'+'\n}\n'
  else:
   body+='/*@ assert '+tag+'_error: error==ERROR_BUFFER_OVERFLOW; */\n'
   body+=r'/*@ assert '+tag+r'_frame: !\initialized(&context.packet) && !\initialized(&context.packetLen) && !\initialized(&context.buffer[0]); */'+'\n}\n'
body+=r'/*@ assert deliberately_false: \false; */'+'\n';entry.write_text('#include "'+str(view/'mqtt/mqtt_client_packet.c')+'"\n#include <__fc_builtin.h>\nvoid proofEvaGeneratedEntry(void) {\n'+body+'}\n')
wp_src=target/'command.txt';a=shlex.split(wp_src.read_text());a[a.index('mqtt/mqtt_client_packet.c')]=str(view/'mqtt/mqtt_client_packet.c');a=[x for x in a if not x.endswith('/interfaces/callee-contracts.c') and x!='-wp-split'];a[a.index('-wp-prover')+1]='alt-ergo,z3,cvc5';a[a.index('-wp-par')+1]='4';i=a.index('-wp-strategy');del a[i:i+2];a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(w/'independent/report.json');a[a.index('-wp-session')+1]=str(w/'independent/session');a[a.index('-wp-no-pruning')]='-wp-pruning';a[a.index('-wp-fct')+1]=','.join(names);a[a.index('-rte-initialized')+1]=','.join(names);a+=['-wp-no-filter-init','-wp-print','-wp-no-split-switch','-wp-model','Typed']
eva_src=target/('eva/'+fn+'/command.txt');ev=shlex.split(eva_src.read_text());ev=[str(entry) if x.endswith('/entry.c') else x for x in ev];ev=[x for x in ev if not x.endswith('/interfaces/callee-contracts.c')];ev[ev.index('-report-csv')+1]=str(w/'eva/properties.csv');ev[ev.index('-save')+1]=str(w/'eva/eva.sav');i=ev.index('-eva');ev[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns','-eva-domains','cvalue,equality','-eva-equality-through-calls','all'];a=[x+' -DMQTT_CLIENT_BUFFER_SIZE='+str(args.buffer_size)+' -include '+str(view/'profile.h') if x.startswith('-cpp-extra-args=') else x for x in a];ev=[x+' -DMQTT_CLIENT_BUFFER_SIZE='+str(args.buffer_size)+' -include '+str(view/'profile.h') if x.startswith('-cpp-extra-args=') else x for x in ev]
# Supply the original helper body in both modes; only actual-body mode transforms calls.
a[a.index('-then'):a.index('-then')]=[str(view/'mqtt/mqtt_client_misc.c')];ev[ev.index('-main'):ev.index('-main')]=[str(view/'mqtt/mqtt_client_misc.c')]
if args.implementation=='inlined':a[a.index('-then'):a.index('-then')]=['-inline-calls',helper+',mqttSerializeShort'];ev[ev.index('-main'):ev.index('-main')]=['-inline-calls',helper+',mqttSerializeShort']
extra={wp_src,eva_src,entry,pathlib.Path(__file__),run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h',profile/'native-command.txt'}|set(view.rglob('*.[ch]'))|set(pathlib.Path('/opt/frama-c/share/frama-c/share/libc').rglob('*.h'));before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);status={}
try:
 c=['-no-eva','-lib-entry','-wp-why3-config',str(run/'why3.conf')]+a[a.index('-wp'):];c.remove('-wp-rte');c.remove('-wp-print');c[c.index('-wp-fct')+1]=','.join(names+['proofEvaGeneratedEntry']);c[c.index('-wp-report-json')+1]=str(w/'combined/report.json');c[c.index('-wp-session')+1]=str(w/'combined/session');c+=['-then','-report','-report-csv',str(w/'combined/properties.csv')]
 for mode,cmd in [('eva',ev),('independent',a),('combined',ev+['-then']+c)]:
  try:v.command_run(cmd,w/mode,timeout=180)
  except (RuntimeError,subprocess.TimeoutExpired) as e:status[mode]=str(e)
  if (w/mode/'properties.csv').exists():
   rs=[x for x in csv.DictReader((w/mode/'properties.csv').open(),delimiter='\t') if x['function'] in names+[helper,'proofEvaGeneratedEntry']];v.write_json(w/mode/'properties.json',rs);print(mode,collections.Counter(x['status'] for x in rs),flush=True)
  if (w/mode/'report.json').exists():
   g=json.load((w/mode/'report.json').open());assert g;assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(w/mode/'command.log').read_text())==[str(len(g))];print(mode,sum(x['passed'] for x in g),len(g),flush=True)
   for x in g:
    if not x['passed']:print(x['goal'],flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);status['inputs_unchanged']=before==after;v.write_json(w/'status.json',status);assert before==after
