"""Concrete CONNACK callback ordering with target contracts and proof hints omitted."""
import argparse,pathlib,json,sys,re,csv,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v;import inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--candidate',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();parent=args.candidate.resolve();d=args.out.resolve();d.mkdir();view=d/'view';fn='mqttClientProcessConnAck'
for p in (parent/'view').rglob('*.[ch]'):
 dst=view/p.relative_to(parent/'view');dst.parent.mkdir(parents=True,exist_ok=True);old=p.read_text();s=old
 if p.name in ['mqtt_client_packet.c','mqtt_client_packet.h']:
  i=s.index('error_t '+fn+'(');a=s.rfind('/*@',0,i);z=s.index('*/',a)+2;assert not s[z:i].strip();s=s[:a]+s[i:]
  if p.suffix=='.c':
   f=next(x for x in inventory.definitions(s) if x['name']==fn);body=s[f['body_start']:f['end']];body=re.sub(r'/\*@.*?\*/','',body,flags=re.S);s=s[:f['body_start']]+body+s[f['end']:]
 assert v.verify.tokens(old)==v.verify.tokens(s);s=s.replace(str(parent/'view'),str(view));dst.write_text(s)
entry=d/'entry.c';callbacks='''static unsigned calls,observed_ack,observed_code;
static size_t observed_pos;
static MqttClientState oldstate;
static void observe(MqttClientContext *c,uint8_t ack,uint8_t code){calls++;observed_ack=ack;observed_code=code;observed_pos=c->packetPos;oldstate=c->state;}
static void match(MqttClientContext *c,uint8_t ack,uint8_t code){observe(c,ack,code);c->packetType=MQTT_PACKET_TYPE_CONNECT;c->state=MQTT_CLIENT_STATE_DISCONNECTED;c->callbacks.connAckCallback=NULL;}
static void mismatch(MqttClientContext *c,uint8_t ack,uint8_t code){observe(c,ack,code);c->packetType=MQTT_PACKET_TYPE_PUBLISH;c->state=MQTT_CLIENT_STATE_DISCONNECTED;}
static void marker(MqttClientContext *c,uint8_t ack,uint8_t code){observe(c,ack,code);c->packet[c->packetPos-1]=code^255;c->packetPos=0x1234;c->packetLen=0xbeef;}
''';body='';count=0
for matching_type in [False,True]:
 for ack in [0,255]:
  for code in [0,1,5,255]:
   for length in [0,18446744073709551615]:
    for cb in ['observe','match','mismatch','marker']:
     tag=f'{cb}_{int(matching_type)}_{ack}_{code}_{length}';newtype='MQTT_PACKET_TYPE_CONNECT' if cb=='match' or (matching_type and cb!='mismatch') else 'MQTT_PACKET_TYPE_PUBLISH'
     matched=code==0 and newtype=='MQTT_PACKET_TYPE_CONNECT'
     newstate='MQTT_CLIENT_STATE_PACKET_RECEIVED' if matched else 'MQTT_CLIENT_STATE_DISCONNECTED' if cb in ['match','mismatch'] else 'MQTT_CLIENT_STATE_CONNECTING'
     body+='{MqttClientContext context;uint8_t bytes[4];bytes[1]='+str(ack)+';bytes[2]='+str(code)+';context.packet=bytes;context.packetPos=1;context.packetLen=4;context.callbacks.connAckCallback='+cb+';context.packetType='+('MQTT_PACKET_TYPE_CONNECT' if matching_type else 'MQTT_PACKET_TYPE_PUBLISH')+';context.state=MQTT_CLIENT_STATE_CONNECTING;calls=0;\nerror_t error='+fn+'(&context,0,MQTT_QOS_LEVEL_0,0,'+str(length)+'ULL);\n'
     body+='/*@ assert '+tag+'_call: error=='+('NO_ERROR' if code==0 else 'ERROR_CONNECTION_REFUSED')+' && calls==1 && observed_ack=='+str(ack)+' && observed_code=='+str(code)+' && observed_pos==3 && oldstate==MQTT_CLIENT_STATE_CONNECTING; */\n'
     body+='/*@ assert '+tag+'_after: context.packetType=='+newtype+' && context.state=='+newstate+' && context.packetPos=='+('0x1234' if cb=='marker' else '3')+' && context.packetLen=='+('0xbeef' if cb=='marker' else '4')+' && context.callbacks.connAckCallback=='+('\\null' if cb=='match' else cb)+' && bytes[1]=='+str(ack)+' && bytes[2]=='+str(code^255 if cb=='marker' else code)+r' && !\initialized(&bytes[3]) && !\initialized(&context.packetId); */'+'\n}\n';count+=2
for mask in range(1,8):
 body+='{calls=0;error_t error='+fn+'(NULL,'+('1' if mask&1 else '0')+','+('MQTT_QOS_LEVEL_2' if mask&2 else 'MQTT_QOS_LEVEL_0')+','+('1' if mask&4 else '0')+',0);\n/*@ assert invalid_'+str(mask)+': error==ERROR_INVALID_PACKET && calls==0; */}\n';count+=1
for pos in [0,4]:
 for width in [0,1]:
  body+='{MqttClientContext context;uint8_t bytes[6];bytes['+str(pos)+']=255;context.packet=bytes;context.packetPos='+str(pos)+';context.packetLen='+str(pos+width)+';context.callbacks.connAckCallback=match;context.state=MQTT_CLIENT_STATE_CONNECTING;calls=0;error_t error='+fn+'(&context,0,MQTT_QOS_LEVEL_0,0,9);\n'
  body+='/*@ assert short_'+str(pos)+'_'+str(width)+': error==ERROR_BUFFER_OVERFLOW && calls==0 && context.packetPos=='+str(pos+width)+r' && context.state==MQTT_CLIENT_STATE_CONNECTING && !\initialized(&context.packetType); */'+'\n}\n';count+=1
body+=r'/*@ assert deliberately_false: \false; */'+'\n';assert count==267
entry.write_text('#include "'+str(view/'profile.h')+'"\n'+callbacks+'\n#include "'+str(view/'mqtt/mqtt_client_packet.c')+'"\nvoid proofEvaGeneratedEntry(void){\n'+body+'}\n')
a=json.loads((parent/'eva/command.json').read_text());a=[str(entry) if x==str(parent/'entry.c') else x.replace(str(parent/'view'),str(view)).replace(str(parent/'eva'),str(d)) for x in a]
extra={pathlib.Path(k) for k in json.loads((parent/'inputs-before.json').read_text())}|{pathlib.Path(__file__),entry,parent/'eva/command.json'}|set(view.rglob('*.[ch]'));before=v.inputs(extra);v.write_json(d/'inputs-before.json',before)
try:
 v.command_run(a,d,timeout=120);rows=[x for x in csv.DictReader((d/'properties.csv').open(),delimiter='\t') if x['function'] in [fn,'proofEvaGeneratedEntry','observe','match','mismatch','marker']];v.write_json(d/'properties.json',rows);asserts=[x for x in rows if x['function']=='proofEvaGeneratedEntry' and x['property kind']=='user assertion' and x['property']!=r'\false'];print(collections.Counter((x['property kind'],x['status']) for x in rows),flush=True);assert len(asserts)==count and all(x['status']=='Valid' for x in asserts);v.write_json(d/'result.json',{'assertions':asserts,'all_claims_valid':True,'actual_target_helper_callback_bodies':True,'target_contract_and_hints_omitted':True,'general_callback_proof':False})
finally:
 after=v.inputs(extra);v.write_json(d/'inputs-after.json',after);assert before==after
