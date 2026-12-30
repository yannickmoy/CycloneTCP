"""Evaluate concrete callback order with actual target, state helper and callback bodies."""
import argparse,pathlib,json,sys,re,csv,collections,shlex
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v;import inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--candidate',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();parent=args.candidate.resolve();d=args.out.resolve();d.mkdir();view=d/'view';fn='mqttClientProcessPingResp'
for p in (parent/'view').rglob('*.[ch]'):
 dst=view/p.relative_to(parent/'view');dst.parent.mkdir(parents=True,exist_ok=True);old=p.read_text();s=old
 if p.name in ['mqtt_client_packet.c','mqtt_client_packet.h']:
  i=s.index('error_t '+fn+'(');a=s.rfind('/*@',0,i);z=s.index('*/',a)+2;assert not s[z:i].strip();s=s[:a]+s[i:]
 assert v.verify.tokens(old)==v.verify.tokens(s);s=s.replace(str(parent/'view'),str(view));dst.write_text(s)
entry=d/'entry.c';callbacks=r'''static unsigned calls;
static MqttClientContext *seen;
static MqttClientState oldstate;
static MqttPacketType oldtype;
static void observe(MqttClientContext *c){calls++;seen=c;oldstate=c->state;oldtype=c->packetType;}
static void to_ping(MqttClientContext *c){observe(c);c->packetType=MQTT_PACKET_TYPE_PINGREQ;c->state=MQTT_CLIENT_STATE_DISCONNECTED;c->callbacks.pingRespCallback=NULL;}
static void away(MqttClientContext *c){observe(c);c->packetType=MQTT_PACKET_TYPE_CONNECT;c->state=MQTT_CLIENT_STATE_DISCONNECTED;}
static void marker(MqttClientContext *c){observe(c);c->packetPos=0x1234;}
''';body=''
for packet in [1,12]:
 for length in [0,1,18446744073709551615]:
  for cb in ['observe','to_ping','away','marker']:
   tag=f'{cb}_{packet}_{length}';newpacket=12 if cb=='to_ping' else 1 if cb=='away' else packet;newstate='MQTT_CLIENT_STATE_PACKET_RECEIVED' if newpacket==12 else 'MQTT_CLIENT_STATE_DISCONNECTED' if cb=='away' else 'MQTT_CLIENT_STATE_CONNECTING'
   body+='{MqttClientContext context;context.callbacks.pingRespCallback='+cb+';context.packetType=(MqttPacketType)'+str(packet)+';context.state=MQTT_CLIENT_STATE_CONNECTING;context.packetPos=7;context.packetLen=99;calls=0;\nerror_t error='+fn+'(&context,0,MQTT_QOS_LEVEL_0,0,'+str(length)+'ULL);\n'
   body+='/*@ assert '+tag+'_call: error==NO_ERROR && calls==1 && seen==&context && oldstate==MQTT_CLIENT_STATE_CONNECTING && oldtype=='+str(packet)+'; */\n'
   body+='/*@ assert '+tag+'_after: context.packetType=='+str(newpacket)+' && context.state=='+newstate+' && context.packetPos=='+('0x1234' if cb=='marker' else '7')+' && context.packetLen==99 && context.callbacks.pingRespCallback=='+('\\null' if cb=='to_ping' else cb)+'; */\n}\n'
for mask in range(1,8):
 body+='{calls=0;error_t error='+fn+'(NULL,'+('1' if mask&1 else '0')+','+('MQTT_QOS_LEVEL_2' if mask&2 else 'MQTT_QOS_LEVEL_0')+','+('1' if mask&4 else '0')+',0);\n/*@ assert invalid_'+str(mask)+': error==ERROR_INVALID_PACKET && calls==0; */}\n'
body+=r'/*@ assert deliberately_false: \false; */'+'\n'
entry.write_text('#include "'+str(view/'profile.h')+'"\n'+callbacks+'\n#include "'+str(view/'mqtt/mqtt_client_packet.c')+'"\nvoid proofEvaGeneratedEntry(void){\n'+body+'}\n')
a=json.loads((parent/'eva/command.json').read_text());a=[str(entry) if x==str(parent/'entry.c') else x.replace(str(parent/'view'),str(view)).replace(str(parent/'eva'),str(d)) for x in a]
# Direct and indirect callback bodies remain real C; only state helper was inlined by the parent.
extra={pathlib.Path(k) for k in json.loads((parent/'inputs-before.json').read_text())}|{pathlib.Path(__file__),entry,parent/'eva/command.json'}|set(view.rglob('*.[ch]'));before=v.inputs(extra);v.write_json(d/'inputs-before.json',before)
try:
 v.command_run(a,d,timeout=120);rows=[x for x in csv.DictReader((d/'properties.csv').open(),delimiter='\t') if x['function'] in [fn,'proofEvaGeneratedEntry','observe','to_ping','away','marker']];v.write_json(d/'properties.json',rows);asserts=[x for x in rows if x['function']=='proofEvaGeneratedEntry' and x['property kind']=='user assertion' and x['property']!=r'\false'];print(collections.Counter((x['property kind'],x['status']) for x in rows),flush=True);assert len(asserts)==55 and all(x['status']=='Valid' for x in asserts);v.write_json(d/'result.json',{'assertions':asserts,'all_claims_valid':True,'actual_target_helper_callback_bodies':True,'target_contract_omitted':True,'general_callback_proof':False})
finally:
 after=v.inputs(extra);v.write_json(d/'inputs-after.json',after);assert before==after
