"""Concrete PUBREC/PUBREL callbacks with actual formatter bodies and target contracts omitted."""
import argparse,pathlib,json,sys,re,csv,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v;import inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--candidate',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--function',choices=['PubRec','PubRel'],required=True);p.add_argument('--buffer-size',type=int,choices=[1,6,7,1024],default=1024);args=p.parse_args();parent=args.candidate.resolve();d=args.out.resolve();d.mkdir();view=d/'view';fn='mqttClientProcess'+args.function;cbfield='pubRecCallback' if args.function=='PubRec' else 'pubRelCallback';qos='MQTT_QOS_LEVEL_0' if args.function=='PubRec' else 'MQTT_QOS_LEVEL_1';byte=98 if args.function=='PubRec' else 112
for p in (parent/'view').rglob('*.[ch]'):
 dst=view/p.relative_to(parent/'view');dst.parent.mkdir(parents=True,exist_ok=True);old=p.read_text();s=old
 if p.name in ['mqtt_client_packet.c','mqtt_client_packet.h']:
  i=s.index('error_t '+fn+'(');a=s.rfind('/*@',0,i);z=s.index('*/',a)+2;assert not s[z:i].strip();s=s[:a]+s[i:]
  if p.suffix=='.c':
   f=next(x for x in inventory.definitions(s) if x['name']==fn);body=s[f['body_start']:f['end']];body=re.sub(r'/\*@.*?\*/','',body,flags=re.S);s=s[:f['body_start']]+body+s[f['end']:]
 assert v.verify.tokens(old)==v.verify.tokens(s);s=s.replace(str(parent/'view'),str(view));dst.write_text(s)
entry=d/'entry.c';callbacks='''static unsigned calls,decoded;
static size_t observed_pos;
static MqttClientState oldstate;
static void observe(MqttClientContext *c,uint16_t id){calls++;decoded=id;observed_pos=c->packetPos;oldstate=c->state;}
static void mutate(MqttClientContext *c,uint16_t id){observe(c,id);c->packet[c->packetPos-2]^=255;c->packet[c->packetPos-1]^=255;c->packetType=MQTT_PACKET_TYPE_CONNECT;}
static void redirect(MqttClientContext *c,uint16_t id){observe(c,id);c->packet=NULL;c->packetPos=0x1234;c->packetLen=0xbeef;c->state=MQTT_CLIENT_STATE_DISCONNECTED;}
static void clear(MqttClientContext *c,uint16_t id){observe(c,id);c->callbacks.pubRecCallback=NULL;c->callbacks.pubRelCallback=NULL;c->packetId=id^1;}
''';body='';count=0
for id in [0,1,4660,65535]:
 for length in [0,18446744073709551615]:
  for cb in ['observe','mutate','redirect','clear']:
   for internal,pos in [(False,1),(True,0),(True,2),(True,4)]:
    if internal and pos+2>args.buffer_size:continue
    tag=f'{cb}_{id}_{length}_{internal}_{pos}';src='context.buffer' if internal else 'bytes';good=args.buffer_size>=7
    body+='{MqttClientContext context;uint8_t bytes[8];context.packet='+src+';context.packet['+str(pos)+']='+str(id//256)+';context.packet['+str(pos+1)+']='+str(id%256)+';context.packetPos='+str(pos)+';context.packetLen='+str(pos+2)+';context.callbacks.pubRecCallback='+cb+';context.callbacks.pubRelCallback='+cb+';context.packetType=MQTT_PACKET_TYPE_PUBLISH;context.state=MQTT_CLIENT_STATE_CONNECTING;calls=0;\nerror_t error='+fn+'(&context,0,'+qos+',0,'+str(length)+'ULL);\n'
    body+='/*@ assert '+tag+'_call: error=='+('NO_ERROR' if good else 'ERROR_BUFFER_OVERFLOW')+' && calls==1 && decoded=='+str(id)+' && observed_pos=='+str(pos+2)+' && oldstate==MQTT_CLIENT_STATE_CONNECTING; */\n'
    newtype='MQTT_PACKET_TYPE_PUBREL' if good and args.function=='PubRec' else 'MQTT_PACKET_TYPE_CONNECT' if cb=='mutate' else 'MQTT_PACKET_TYPE_PUBLISH';newstate='MQTT_CLIENT_STATE_SENDING_PACKET' if good else 'MQTT_CLIENT_STATE_DISCONNECTED' if cb=='redirect' else 'MQTT_CLIENT_STATE_CONNECTING'
    newpos=0 if good else 0x1234 if cb=='redirect' else pos+2;newlen=4 if good else 0xbeef if cb=='redirect' else pos+2;newptr='context.buffer+3' if good else r'\null' if cb=='redirect' else src
    claim='context.packetType=='+newtype+' && context.state=='+newstate+' && context.packetPos=='+str(newpos)+' && context.packetLen=='+str(newlen)+' && context.packet=='+newptr+' && context.callbacks.'+cbfield+'=='+(r'\null' if cb=='clear' else cb)
    claim+=' && '+('context.packetId=='+str(id^1) if cb=='clear' else r'!\initialized(&context.packetId)')
    if good:claim+=' && context.buffer[3]=='+str(byte)+' && context.buffer[4]==2 && context.buffer[5]=='+str(id//256)+' && context.buffer[6]=='+str(id%256)
    if not internal or not good:claim+=' && '+src+'['+str(pos)+']=='+str((id//256)^255 if cb=='mutate' else id//256)+' && '+src+'['+str(pos+1)+']=='+str((id%256)^255 if cb=='mutate' else id%256)
    body+='/*@ assert '+tag+'_after: '+claim+'; */\n}\n';count+=2
for mask in range(1,8):
 body+='{calls=0;error_t error='+fn+'(NULL,'+('1' if mask&1 else '0')+','+('MQTT_QOS_LEVEL_2' if mask&2 else qos)+','+('1' if mask&4 else '0')+',0);\n/*@ assert invalid_'+str(mask)+': error==ERROR_INVALID_PACKET && calls==0; */}\n';count+=1
for pos in [0,4]:
 for width in [0,1]:
  body+='{MqttClientContext context;context.packet=NULL;context.packetPos='+str(pos)+';context.packetLen='+str(pos+width)+';context.callbacks.'+cbfield+'=redirect;context.state=MQTT_CLIENT_STATE_CONNECTING;calls=0;error_t error='+fn+'(&context,0,'+qos+',0,9);\n'
  body+='/*@ assert short_'+str(pos)+'_'+str(width)+': error==ERROR_BUFFER_OVERFLOW && calls==0 && context.packetPos=='+str(pos)+r' && context.state==MQTT_CLIENT_STATE_CONNECTING && !\initialized(&context.packetType); */'+'\n}\n';count+=1
body+=r'/*@ assert deliberately_false: \false; */'+'\n';assert count==2*4*2*4*(1+sum(pos+2<=args.buffer_size for pos in [0,2,4]))+11
entry.write_text('#include "'+str(view/'profile.h')+'"\n'+callbacks+'\n#include "'+str(view/'mqtt/mqtt_client_packet.c')+'"\nvoid proofEvaGeneratedEntry(void){\n'+body+'}\n')
assert '#define MQTT_CLIENT_BUFFER_SIZE '+str(args.buffer_size)+'\n' in (parent/'native-macros.txt').read_text();a=json.loads((parent/'eva/command.json').read_text());a=[str(entry) if x==str(parent/'entry.c') else x.replace(str(parent/'view'),str(view)).replace(str(parent/'eva'),str(d)) for x in a]
extra={pathlib.Path(k) for k in json.loads((parent/'inputs-before.json').read_text())}|{pathlib.Path(__file__),entry,parent/'eva/command.json'}|set(view.rglob('*.[ch]'));before=v.inputs(extra);v.write_json(d/'inputs-before.json',before)
try:
 v.command_run(a,d,timeout=120);rows=[x for x in csv.DictReader((d/'properties.csv').open(),delimiter='\t') if x['function'] in [fn,'proofEvaGeneratedEntry','observe','mutate','redirect','clear']];v.write_json(d/'properties.json',rows);asserts=[x for x in rows if x['function']=='proofEvaGeneratedEntry' and x['property kind']=='user assertion' and x['property']!=r'\false'];print(collections.Counter((x['property kind'],x['status']) for x in rows),flush=True);assert len(asserts)==count and all(x['status']=='Valid' for x in asserts);v.write_json(d/'result.json',{'assertions':asserts,'all_claims_valid':True,'actual_target_helper_callback_bodies':True,'target_contract_and_hints_omitted':True,'general_callback_proof':False})
finally:
 after=v.inputs(extra);v.write_json(d/'inputs-after.json',after);assert before==after
