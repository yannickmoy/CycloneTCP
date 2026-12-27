"""Original PUBACK/PUBCOMP/UNSUBACK handlers: IDs, early errors and ordered callbacks."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();profile=run/'mqtt__mqtt_client_packet.c';src=profile/'native-command.txt';control=w/'control.c';control.write_text(r'''#include "core/net.h"
#include "mqtt/mqtt_client_packet.h"
#include <assert.h>
#include <stdint.h>
#include <limits.h>
#include <stdio.h>
#include <string.h>
typedef struct{uint64_t before[2];MqttClientContext c;uint64_t after[2];}Frame;
typedef void (*Callback)(MqttClientContext*,uint16_t);
static unsigned calls,which_now;static MqttClientContext *seen;static uint16_t decoded;static size_t observed_pos;static MqttClientState oldstate;
static const MqttPacketType kinds[]={MQTT_PACKET_TYPE_PUBLISH,MQTT_PACKET_TYPE_PUBREL,MQTT_PACKET_TYPE_UNSUBSCRIBE};
static void set_cb(MqttClientContext *c,unsigned which,Callback cb){if(which==0)c->callbacks.pubAckCallback=cb;else if(which==1)c->callbacks.pubCompCallback=cb;else c->callbacks.unsubAckCallback=cb;}
static error_t call(MqttClientContext *c,unsigned which,bool_t dup,MqttQosLevel qos,bool_t retain,size_t remaining){if(which==0)return mqttClientProcessPubAck(c,dup,qos,retain,remaining);if(which==1)return mqttClientProcessPubComp(c,dup,qos,retain,remaining);return mqttClientProcessUnsubAck(c,dup,qos,retain,remaining);}
static void observe(MqttClientContext *c,uint16_t id){calls++;seen=c;decoded=id;observed_pos=c->packetPos;oldstate=c->state;}
static void match(MqttClientContext *c,uint16_t id){observe(c,id);c->packetType=kinds[which_now];c->packetId=id;c->state=MQTT_CLIENT_STATE_DISCONNECTED;set_cb(c,which_now,NULL);}
static void mismatch(MqttClientContext *c,uint16_t id){observe(c,id);c->packetType=kinds[which_now];c->packetId=id^1;c->state=MQTT_CLIENT_STATE_DISCONNECTED;}
static void marker(MqttClientContext *c,uint16_t id){observe(c,id);c->packetPos=0x1234;}
int main(void){
 unsigned long regular=0,shorts=0,invalid=0,readonly=0,partial=0,callbacks=0;Frame f,expected;uint8_t bytes[16],oldbytes[16];size_t remains[]={0,1,SIZE_MAX};
 for(uint32_t id=0;id<65536;id++)for(unsigned which=0;which<3;which++)for(unsigned mode=0;mode<3;mode++)for(unsigned internal=0;internal<2;internal++){
  memset(&f,id%256,sizeof f);memset(bytes,0x5a,sizeof bytes);size_t pos=id%8;f.c.packet=internal?f.c.buffer:bytes;f.c.packet[pos]=id/256;f.c.packet[pos+1]=id%256;f.c.packetPos=pos;f.c.packetLen=pos+2+(id&1);set_cb(&f.c,which,NULL);f.c.packetType=mode==2?MQTT_PACKET_TYPE_CONNECT:kinds[which];f.c.packetId=mode==1?id^1:id;f.c.state=(MqttClientState)(id/16);memcpy(&expected,&f,sizeof f);memcpy(oldbytes,bytes,sizeof bytes);expected.c.packetPos=pos+2;if(mode==0)expected.c.state=MQTT_CLIENT_STATE_PACKET_RECEIVED;
  assert(call(&f.c,which,0,MQTT_QOS_LEVEL_0,0,remains[id%3])==NO_ERROR);assert(!memcmp(&f,&expected,sizeof f)&&!memcmp(bytes,oldbytes,sizeof bytes));regular++;
 }
 for(unsigned pos=0;pos<256;pos++)for(unsigned missing=0;missing<2;missing++)for(unsigned which=0;which<3;which++)for(unsigned j=0;j<3;j++){
  memset(&f,0xa5,sizeof f);f.c.packet=NULL;f.c.packetPos=pos;f.c.packetLen=pos+missing;memcpy(&expected,&f,sizeof f);
  assert(call(&f.c,which,0,MQTT_QOS_LEVEL_0,0,remains[j])==ERROR_BUFFER_OVERFLOW);assert(!memcmp(&f,&expected,sizeof f));shorts++;
 }
 for(unsigned which=0;which<3;which++)for(unsigned j=0;j<3;j++){
  memset(&f,0xa5,sizeof f);f.c.packet=NULL;f.c.packetPos=SIZE_MAX-2;f.c.packetLen=SIZE_MAX-2;memcpy(&expected,&f,sizeof f);assert(call(&f.c,which,0,MQTT_QOS_LEVEL_0,0,remains[j])==ERROR_BUFFER_OVERFLOW);assert(!memcmp(&f,&expected,sizeof f));shorts++;
 }
 int bad[]={1,-1,INT_MIN,INT_MAX};
 for(unsigned mask=1;mask<8;mask++)for(unsigned a=0;a<4;a++)for(unsigned j=0;j<3;j++)for(unsigned which=0;which<3;which++){
  int dup=mask&1?bad[a]:0;MqttQosLevel qos=(MqttQosLevel)(mask&2?bad[a]:0);int retain=mask&4?bad[a]:0;memset(&f,0xa5,sizeof f);memcpy(&expected,&f,sizeof f);calls=0;
  assert(call(&f.c,which,dup,qos,retain,remains[j])==ERROR_INVALID_PACKET);assert(!memcmp(&f,&expected,sizeof f)&&calls==0);invalid++;
  assert(call(NULL,which,dup,qos,retain,remains[j])==ERROR_INVALID_PACKET);invalid++;
 }
 static const MqttClientContext ro[]={{.packet=NULL,.packetPos=0,.packetLen=0},{.packet=NULL,.packetPos=0,.packetLen=1},{.packet=NULL,.packetPos=SIZE_MAX-2,.packetLen=SIZE_MAX-2}};
 for(unsigned which=0;which<3;which++)for(unsigned a=0;a<3;a++)for(unsigned j=0;j<3;j++){assert(call((MqttClientContext*)&ro[a],which,0,MQTT_QOS_LEVEL_0,0,remains[j])==ERROR_BUFFER_OVERFLOW);readonly++;}
 for(unsigned id=0;id<256;id++)for(unsigned which=0;which<3;which++)for(unsigned mode=0;mode<3;mode++){
  MqttClientContext c;size_t pos=id%8;bytes[pos]=0;bytes[pos+1]=id;c.packet=bytes;c.packetPos=pos;c.packetLen=pos+2;set_cb(&c,which,NULL);c.packetType=mode==2?MQTT_PACKET_TYPE_CONNECT:kinds[which];if(mode!=2)c.packetId=mode==1?id^1:id;
  assert(call(&c,which,0,MQTT_QOS_LEVEL_0,0,SIZE_MAX)==NO_ERROR);assert(c.packetPos==pos+2);if(mode==0)assert(c.state==MQTT_CLIENT_STATE_PACKET_RECEIVED);partial++;
 }
 Callback cb[]={observe,match,mismatch,marker};
 for(uint32_t id=0;id<65536;id++)for(unsigned which=0;which<3;which++)for(unsigned mode=0;mode<4;mode++){
  memset(&f,id%256,sizeof f);size_t pos=id%8;bytes[pos]=id/256;bytes[pos+1]=id%256;f.c.packet=bytes;f.c.packetPos=pos;f.c.packetLen=pos+2;set_cb(&f.c,which,cb[mode]);f.c.packetType=id&1?kinds[which]:MQTT_PACKET_TYPE_CONNECT;f.c.packetId=id^((id>>1)&1);f.c.state=(MqttClientState)(id/16);MqttClientState initial=f.c.state;memcpy(&expected,&f,sizeof f);expected.c.packetPos=pos+2;
  if(mode==1){expected.c.packetType=kinds[which];expected.c.packetId=id;expected.c.state=MQTT_CLIENT_STATE_DISCONNECTED;set_cb(&expected.c,which,NULL);}
  if(mode==2){expected.c.packetType=kinds[which];expected.c.packetId=id^1;expected.c.state=MQTT_CLIENT_STATE_DISCONNECTED;}
  if(mode==3)expected.c.packetPos=0x1234;
  if(expected.c.packetType==kinds[which]&&expected.c.packetId==id)expected.c.state=MQTT_CLIENT_STATE_PACKET_RECEIVED;
  which_now=which;calls=0;assert(call(&f.c,which,0,MQTT_QOS_LEVEL_0,0,id&1?SIZE_MAX:0)==NO_ERROR);assert(calls==1&&seen==&f.c&&decoded==id&&observed_pos==pos+2&&oldstate==initial);assert(!memcmp(&f,&expected,sizeof f));callbacks++;
 }
 printf("regular=%lu; shorts=%lu; invalid=%lu; readonly=%lu; partial=%lu; callbacks=%lu; original bodies, post-deserialization callback ordering and whole frames passed\n",regular,shorts,invalid,readonly,partial,callbacks);
}
''');extra={src,control,pathlib.Path(__file__),run/'run-inputs.json',profile/'config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['mqtt/mqtt_client_packet.c','mqtt/mqtt_client_misc.c','-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration','-Wl,--gc-sections','-o',str(w/'control')];v.command_run(a,w,'compile');v.command_run([str(w/'control')],w,'run');counts={k:int(n) for k,n in re.findall(r'(regular|shorts|invalid|readonly|partial|callbacks)=(\d+);',(w/'run.log').read_text())};assert len(counts)==6;counts.update(actual_source_bodies=True,omitted_definitions=[]);v.write_json(w/'result.json',counts);print(counts,flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
