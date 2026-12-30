"""Check acknowledgement deserialization and state changes without callbacks."""
import argparse,pathlib,json,sys,shlex,re,subprocess,hashlib,csv,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v;import inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--implementation',choices=['modular','inlined'],required=True);p.add_argument('--function',choices=['PubAck','PubComp','UnsubAck'],required=True);p.add_argument('--scope',choices=['general','short'],default='general');args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();view=w/'view';(view/'mqtt').mkdir(parents=True);names=['mqttClientProcess'+args.function];fn=names[0];profile=run/'mqtt__mqtt_client_packet.c';target=profile/fn;helper='mqttClientChangeState'
kind,cb={'PubAck':('MQTT_PACKET_TYPE_PUBLISH','pubAckCallback'),'PubComp':('MQTT_PACKET_TYPE_PUBREL','pubCompCallback'),'UnsubAck':('MQTT_PACKET_TYPE_UNSUBSCRIBE','unsubAckCallback')}[args.function]
good='dup==FALSE && qos==MQTT_QOS_LEVEL_0 && retain==FALSE'
fit=good+' && context->packetPos+2<=context->packetLen'
value='((context->packet[context->packetPos]<<8)|context->packet[context->packetPos+1])'
match='context->packetType=='+kind+' && context->packetId=='+value
req=[]
for field in ['packet','packetLen','packetPos']:
 req.extend([(good,r'\valid_read(&context->'+field+')'),(good,r'\initialized(&context->'+field+')')])
req.extend([(good,r'context->packet==\null || \object_pointer(context->packet)'),(good,'context->packetPos<=SIZE_MAX-2'),(fit,r'\valid(&context->packetPos)'),(fit,r'\valid_read(context->packet+(context->packetPos .. context->packetPos+1))'),(fit,r'\initialized(context->packet+(context->packetPos .. context->packetPos+1))'),(fit,r'\separated(&context->packetPos,context->packet+(context->packetPos .. context->packetPos+1))')])
for prop in [r'\valid_read(&context->callbacks.'+cb+')',r'\initialized(&context->callbacks.'+cb+')','context->callbacks.'+cb+r'==\null',r'\valid_read(&context->packetType)',r'\initialized(&context->packetType)']:req.append((fit,prop))
for prop in [r'\valid_read(&context->packetId)',r'\initialized(&context->packetId)']:req.append((fit+' && context->packetType=='+kind,prop))
req.append((fit+' && '+match,r'\valid(&context->state)'))
spec='/*@\n'+''.join(' requires '+cond+' ==> '+prop+';\n' for cond,prop in req)
if args.scope=='short':spec+=' requires !('+good+') || context->packetPos+2>context->packetLen;\n'
spec+=r' terminates \true;'+'\n'+r' exits \false;'+'\n'
flags=r'indirect:dup,indirect:qos,indirect:retain'
ind=flags+r',indirect:context,indirect:context->packetPos,indirect:context->packetLen'
for behavior,condition,result in [('bad_flags','!('+good+')','ERROR_INVALID_PACKET'),('short_packet',good+' && context->packetPos+2>context->packetLen','ERROR_BUFFER_OVERFLOW'),('unmatched',fit+' && !('+match+')','NO_ERROR'),('received',fit+' && '+match,'NO_ERROR')]:
 spec+=' behavior '+behavior+':\n  assumes '+condition+';\n  assigns '+r'\result \from '+(flags if behavior=='bad_flags' else ind)+';\n'
 if behavior in ['unmatched','received']:
  spec+=r'  assigns context->packetPos \from context->packetPos,'+ind+';\n'
  spec+=r'  ensures context->packetPos==\old(context->packetPos)+2;'+'\n'+r'  ensures \initialized(&context->packetPos);'+'\n'
 if behavior=='received':
  spec+=r'  assigns context->state \from '+ind+r',indirect:context->packet,indirect:context->packet[context->packetPos .. context->packetPos+1],indirect:context->packetType,indirect:context->packetId,indirect:context->callbacks.'+cb+';\n'
  spec+=r'  ensures context->state==MQTT_CLIENT_STATE_PACKET_RECEIVED;'+'\n'+r'  ensures \initialized(&context->state);'+'\n'
 spec+=r'  ensures \result=='+result+';\n'
spec+=' complete behaviors;\n disjoint behaviors;\n*/\n'
for name in ['mqtt/mqtt_client_packet.c','mqtt/mqtt_client_packet.h','mqtt/mqtt_client_misc.c','mqtt/mqtt_client_misc.h']:
 old=(r/name).read_text();s=old
 if 'packet.' in name:
  i=s.index('error_t '+fn+'(');a=s.rfind('/*@',0,i);z=s.index('*/',a)+2;assert not s[z:i].strip();s=s[:a]+spec+s[i:]
 elif args.implementation=='inlined':
  for declaration in ['void mqttClientChangeState(','error_t mqttDeserializeShort(']:
   i=s.index(declaration);a=s.rfind('/*@',0,i);z=s.index('*/',a)+2;assert not s[z:i].strip();s=s[:a]+s[i:]
 if name.endswith('mqtt_client_packet.c'):
  f=next(x for x in inventory.definitions(s) if x['name']==fn);body=s[f['body_start']:f['end']]
  oldword=r'\at((context->packet[context->packetPos]<<8)|context->packet[context->packetPos+1],Pre)'
  oldfit=r'\at(context->packetPos,Pre)+2<=\at(context->packetLen,Pre)'
  before=r'   /*@ assert incoming_word_range: context->packetPos+2<=context->packetLen ==> 0<='+value+r'<=65535; */'+'\n'
  mark='   error = mqttDeserializeShort(';assert body.count(mark)==1;body=body.replace(mark,before+mark)
  cuts='   /*@ assert decoded_status: error==('+oldfit+'?NO_ERROR:ERROR_BUFFER_OVERFLOW); */\n'
  cuts+='   /*@ assert decoded_position: error==NO_ERROR ==> context->packetPos=='+r'\at(context->packetPos,Pre)+2; */'+'\n'
  cuts+='   /*@ assert decoded_id: error==NO_ERROR ==> packetId=='+oldword+'; */\n'
  mark='   //Failed to deserialize Packet Identifier field?';assert body.count(mark)==1;body=body.replace(mark,cuts+mark)
  s=s[:f['body_start']]+body+s[f['end']:]
 assert v.verify.tokens(old)==v.verify.tokens(s)
 for h in ['mqtt_client_packet.h','mqtt_client_misc.h']:s=s.replace('#include "mqtt/'+h+'"','#include "'+str(view/'mqtt'/h)+'"')
 (view/name).write_text(s)
(view/'profile.h').write_text('#include "core/net.h"\n#include "mqtt/mqtt_client.h"\n#include "'+str(view/'mqtt/mqtt_client_misc.h')+'"\n#include "'+str(view/'mqtt/mqtt_client_packet.h')+'"\n')
checks={}
for name in ['mqtt/mqtt_client_packet.c','mqtt/mqtt_client_misc.c']:
 a=shlex.split((profile/'native-command.txt').read_text());a.remove('-fsyntax-only');a[1:1]=['-E','-P'];a[-1]=name;old=subprocess.check_output(a);a[-1]=str(view/name);new=subprocess.check_output(a);assert old==new;checks[name]={'preprocessing_identical':True,'sha256':hashlib.sha256(new).hexdigest()}
v.write_json(w/'native.json',checks);a.remove('-P');a.insert(1,'-dM');macros=subprocess.check_output(a,text=True);(w/'native-macros.txt').write_text(macros);assert '#define MQTT_CLIENT_SUPPORT ENABLED' in macros and '#define MQTT_MAX_HEADER_SIZE 5' in macros and '#define MQTT_CLIENT_BUFFER_SIZE 1024' in macros
entry=w/'entry.c';body=''
if args.scope=='general':
 for number in [0,1,255,256,32767,32768,65535]:
  pos=number%8
  for mode in ['match','id','type']:
   tag=str(number)+'_'+mode
   body+='{MqttClientContext context;uint8_t bytes[10];bytes['+str(pos)+']='+str(number//256)+';bytes['+str(pos+1)+']='+str(number%256)+';context.packet=bytes;context.packetPos='+str(pos)+';context.packetLen='+str(pos+3)+';context.callbacks.'+cb+'=NULL;context.packetType='+('MQTT_PACKET_TYPE_CONNECT' if mode=='type' else kind)+';\n'
   if mode!='type':body+='context.packetId='+str(number^1 if mode=='id' else number)+';\n'
   body+='error_t error='+fn+'(&context,0,MQTT_QOS_LEVEL_0,0,18446744073709551615ULL);\n'
   body+='/*@ assert success_'+tag+': error==NO_ERROR && context.packetPos=='+str(pos+2)+'; */\n'
   if mode=='match':body+='/*@ assert matched_'+tag+r': context.state==MQTT_CLIENT_STATE_PACKET_RECEIVED && \initialized(&context.state); */'+'\n'
   else:body+='/*@ assert unmatched_'+tag+r': !\initialized(&context.state); */'+'\n'
   body+='/*@ assert frame_'+tag+': bytes['+str(pos)+']=='+str(number//256)+' && bytes['+str(pos+1)+']=='+str(number%256)+' && context.packetLen=='+str(pos+3)+'; */\n}\n'
for pos,length in [(0,0),(0,1),(1,1),(1,2),(18446744073709551613,18446744073709551613)]:
 tag=str(pos)+'_'+str(length)
 body+='{MqttClientContext context;context.packet=NULL;context.packetPos='+str(pos)+'ULL;context.packetLen='+str(length)+'ULL;\nerror_t error='+fn+'(&context,0,MQTT_QOS_LEVEL_0,0,0);\n'
 body+='/*@ assert short_'+tag+': error==ERROR_BUFFER_OVERFLOW && context.packetPos=='+str(pos)+r' && !\initialized(&context.state) && !\initialized(&context.callbacks.'+cb+'); */\n}\n'
for mask in range(1,8):
 body+='{error_t error='+fn+'(NULL,'+('1' if mask&1 else '0')+','+('MQTT_QOS_LEVEL_2' if mask&2 else 'MQTT_QOS_LEVEL_0')+','+('1' if mask&4 else '0')+',18446744073709551615ULL);\n/*@ assert invalid_'+str(mask)+': error==ERROR_INVALID_PACKET; */}\n'
body+='{static const MqttClientContext readonly_context={.packet=NULL,.packetPos=0,.packetLen=1};error_t error='+fn+'((MqttClientContext*)&readonly_context,0,MQTT_QOS_LEVEL_0,0,0);\n/*@ assert readonly_short: error==ERROR_BUFFER_OVERFLOW && readonly_context.packetPos==0; */}\n'
body+=r'/*@ assert deliberately_false: \false; */'+'\n';entry.write_text('#include "'+str(view/'mqtt/mqtt_client_packet.c')+'"\n#include <__fc_builtin.h>\nvoid proofEvaGeneratedEntry(void) {\n'+body+'}\n')
wp_src=target/'command.txt';a=shlex.split(wp_src.read_text());a[a.index('mqtt/mqtt_client_packet.c')]=str(view/'mqtt/mqtt_client_packet.c');a=[x for x in a if not x.endswith('/interfaces/callee-contracts.c') and x!='-wp-split'];a[a.index('-wp-prover')+1]='tip,alt-ergo,z3,cvc5';a[a.index('-wp-par')+1]='4';i=a.index('-wp-strategy');del a[i:i+2];a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(w/'independent/report.json');a[a.index('-wp-session')+1]=str(w/'independent/session');a[a.index('-wp-no-pruning')]='-wp-pruning';a[a.index('-wp-fct')+1]=','.join(names);a[a.index('-rte-initialized')+1]=','.join(names);a+=['-wp-strategy','CoreShift','-wp-no-filter-init','-wp-print','-wp-no-split-switch','-wp-model','Typed']
eva_src=target/('eva/'+fn+'/command.txt');ev=shlex.split(eva_src.read_text());ev=[str(entry) if x.endswith('/entry.c') else x for x in ev];ev=[x for x in ev if not x.endswith('/interfaces/callee-contracts.c')];ev[ev.index('-report-csv')+1]=str(w/'eva/properties.csv');ev[ev.index('-save')+1]=str(w/'eva/eva.sav');i=ev.index('-eva');ev[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns','-eva-domains','cvalue,equality','-eva-equality-through-calls','all'];a=[x+' -include '+str(view/'profile.h') if x.startswith('-cpp-extra-args=') else x for x in a];ev=[x+' -include '+str(view/'profile.h') if x.startswith('-cpp-extra-args=') else x for x in ev]
# Supply the original helper body in both modes; only actual-body mode transforms calls.
a[a.index('-then'):a.index('-then')]=[str(view/'mqtt/mqtt_client_misc.c')];ev[ev.index('-main'):ev.index('-main')]=[str(view/'mqtt/mqtt_client_misc.c')]
if args.implementation=='inlined':a[a.index('-then'):a.index('-then')]=['-inline-calls',helper+',mqttDeserializeShort'];ev[ev.index('-main'):ev.index('-main')]=['-inline-calls',helper+',mqttDeserializeShort']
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
