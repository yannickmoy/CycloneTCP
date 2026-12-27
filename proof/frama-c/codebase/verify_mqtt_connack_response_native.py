"""Original CONNACK handler: partial reads, all flags/codes and callback refusal ordering."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();profile=run/'mqtt__mqtt_client_packet.c';src=profile/'native-command.txt';control=w/'control.c';control.write_text(r'''#include "core/net.h"
#include "mqtt/mqtt_client_packet.h"
#include <assert.h>
#include <stdint.h>
#include <limits.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef struct{uint64_t before[2];MqttClientContext c;uint64_t after[2];}Frame;
static unsigned calls,observed_ack,observed_code;static size_t observed_pos;static MqttClientState oldstate;
static void observe(MqttClientContext *c,uint8_t ack,uint8_t code){calls++;observed_ack=ack;observed_code=code;observed_pos=c->packetPos;oldstate=c->state;}
static void match(MqttClientContext *c,uint8_t ack,uint8_t code){observe(c,ack,code);c->packetType=MQTT_PACKET_TYPE_CONNECT;c->state=MQTT_CLIENT_STATE_DISCONNECTED;c->callbacks.connAckCallback=NULL;}
static void mismatch(MqttClientContext *c,uint8_t ack,uint8_t code){observe(c,ack,code);c->packetType=MQTT_PACKET_TYPE_PUBLISH;c->state=MQTT_CLIENT_STATE_DISCONNECTED;}
static void marker(MqttClientContext *c,uint8_t ack,uint8_t code){observe(c,ack,code);c->packet[c->packetPos-1]=code^255;c->packetPos=0x1234;c->packetLen=0xbeef;}
static void oracle(Frame *f,unsigned code,size_t pos,size_t width,unsigned mode,size_t remaining){
 Frame expected;memcpy(&expected,f,sizeof expected);int status;
 if(width==0)status=ERROR_BUFFER_OVERFLOW;
 else if(width==1){status=ERROR_BUFFER_OVERFLOW;expected.c.packetPos=pos+1;}
 else{expected.c.packetPos=pos+2;status=code?ERROR_CONNECTION_REFUSED:NO_ERROR;if(!code&&mode==0)expected.c.state=MQTT_CLIENT_STATE_PACKET_RECEIVED;}
 assert(mqttClientProcessConnAck(&f->c,0,MQTT_QOS_LEVEL_0,0,remaining)==status);assert(!memcmp(f,&expected,sizeof expected));
}
int main(void){
 unsigned long regular=0,prefixes=0,invalid=0,readonly=0,partial=0,callbacks=0;Frame f;uint8_t bytes[16],oldbytes[16];size_t remains[]={0,1,SIZE_MAX};
 for(unsigned ack=0;ack<256;ack++)for(unsigned code=0;code<256;code++)for(unsigned mode=0;mode<2;mode++)for(unsigned internal=0;internal<2;internal++)for(unsigned trailing=0;trailing<2;trailing++){
  size_t pos=ack%8;memset(&f,ack,sizeof f);memset(bytes,0x5a,sizeof bytes);f.c.packet=internal?f.c.buffer:bytes;f.c.packet[pos]=ack;f.c.packet[pos+1]=code;f.c.packetPos=pos;f.c.packetLen=pos+2+trailing;f.c.callbacks.connAckCallback=NULL;f.c.packetType=mode?MQTT_PACKET_TYPE_PUBLISH:MQTT_PACKET_TYPE_CONNECT;f.c.state=(MqttClientState)ack;memcpy(oldbytes,bytes,sizeof bytes);
  oracle(&f,code,pos,2+trailing,mode,remains[code%3]);assert(!memcmp(bytes,oldbytes,sizeof bytes));regular++;
 }
 for(unsigned code=0;code<256;code++)for(unsigned pos=0;pos<8;pos++)for(unsigned width=0;width<=4;width++){
  memset(&f,0xa5,sizeof f);uint8_t *p=NULL;if(width){p=malloc(pos+width);assert(p);memset(p,0x5a,pos+width);p[pos]=255;if(width>=2)p[pos+1]=code;}
  f.c.packet=p;f.c.packetPos=pos;f.c.packetLen=pos+width;if(width>=2){f.c.callbacks.connAckCallback=NULL;if(!code)f.c.packetType=MQTT_PACKET_TYPE_CONNECT;}
  oracle(&f,code,pos,width,0,code&1?0:SIZE_MAX);free(p);prefixes++;
 }
 int bad[]={1,-1,INT_MIN,INT_MAX};
 for(unsigned mask=1;mask<8;mask++)for(unsigned a=0;a<4;a++)for(unsigned j=0;j<3;j++){
  int dup=mask&1?bad[a]:0;MqttQosLevel qos=(MqttQosLevel)(mask&2?bad[a]:0);int retain=mask&4?bad[a]:0;Frame expected;memset(&f,0xa5,sizeof f);memcpy(&expected,&f,sizeof f);calls=0;
  assert(mqttClientProcessConnAck(&f.c,dup,qos,retain,remains[j])==ERROR_INVALID_PACKET);assert(!memcmp(&f,&expected,sizeof f)&&calls==0);invalid++;
  assert(mqttClientProcessConnAck(NULL,dup,qos,retain,remains[j])==ERROR_INVALID_PACKET);invalid++;
 }
 static const MqttClientContext ro[]={{.packet=NULL,.packetPos=0,.packetLen=0},{.packet=NULL,.packetPos=4,.packetLen=3},{.packet=NULL,.packetPos=SIZE_MAX-1,.packetLen=SIZE_MAX-1}};
 for(unsigned a=0;a<3;a++)for(unsigned j=0;j<3;j++){assert(mqttClientProcessConnAck((MqttClientContext*)&ro[a],0,MQTT_QOS_LEVEL_0,0,remains[j])==ERROR_BUFFER_OVERFLOW);readonly++;}
 for(unsigned code=0;code<256;code++)for(unsigned width=0;width<=4;width++)for(unsigned mode=0;mode<2;mode++){
  MqttClientContext c;uint8_t b[4];b[0]=255;if(width>=2)b[1]=code;c.packet=width?b:NULL;c.packetPos=0;c.packetLen=width;
  if(width>=2){c.callbacks.connAckCallback=NULL;if(!code)c.packetType=mode?MQTT_PACKET_TYPE_PUBLISH:MQTT_PACKET_TYPE_CONNECT;}
  int status=width<2?ERROR_BUFFER_OVERFLOW:code?ERROR_CONNECTION_REFUSED:NO_ERROR;
  assert(mqttClientProcessConnAck(&c,0,MQTT_QOS_LEVEL_0,0,SIZE_MAX)==status);assert(c.packetPos==(width<2?width:2));if(!code&&width>=2&&mode==0)assert(c.state==MQTT_CLIENT_STATE_PACKET_RECEIVED);partial++;
 }
 MqttClientConnAckCallback cb[]={observe,match,mismatch,marker};
 for(unsigned ack=0;ack<256;ack++)for(unsigned code=0;code<256;code++)for(unsigned type=0;type<2;type++)for(unsigned mode=0;mode<4;mode++){
  size_t pos=ack%8;memset(&f,ack,sizeof f);memset(bytes,0x5a,sizeof bytes);bytes[pos]=ack;bytes[pos+1]=code;f.c.packet=bytes;f.c.packetPos=pos;f.c.packetLen=pos+2;f.c.callbacks.connAckCallback=cb[mode];f.c.packetType=type?MQTT_PACKET_TYPE_PUBLISH:MQTT_PACKET_TYPE_CONNECT;f.c.state=(MqttClientState)ack;MqttClientState initial=f.c.state;Frame expected;memcpy(&expected,&f,sizeof f);expected.c.packetPos=pos+2;memcpy(oldbytes,bytes,sizeof bytes);
  if(mode==1){expected.c.packetType=MQTT_PACKET_TYPE_CONNECT;expected.c.state=MQTT_CLIENT_STATE_DISCONNECTED;expected.c.callbacks.connAckCallback=NULL;}
  if(mode==2){expected.c.packetType=MQTT_PACKET_TYPE_PUBLISH;expected.c.state=MQTT_CLIENT_STATE_DISCONNECTED;}
  if(mode==3){expected.c.packetPos=0x1234;expected.c.packetLen=0xbeef;oldbytes[pos+1]=code^255;}
  if(!code&&expected.c.packetType==MQTT_PACKET_TYPE_CONNECT)expected.c.state=MQTT_CLIENT_STATE_PACKET_RECEIVED;
  calls=0;assert(mqttClientProcessConnAck(&f.c,0,MQTT_QOS_LEVEL_0,0,ack&1?SIZE_MAX:0)==(code?ERROR_CONNECTION_REFUSED:NO_ERROR));assert(calls==1&&observed_ack==ack&&observed_code==code&&observed_pos==pos+2&&oldstate==initial);assert(!memcmp(&f,&expected,sizeof f)&&!memcmp(bytes,oldbytes,sizeof bytes));callbacks++;
 }
 printf("regular=%lu; prefixes=%lu; invalid=%lu; readonly=%lu; partial=%lu; callbacks=%lu; original bodies, partial reads and callback refusal ordering passed\n",regular,prefixes,invalid,readonly,partial,callbacks);
}
''');extra={src,control,pathlib.Path(__file__),run/'run-inputs.json',profile/'config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['mqtt/mqtt_client_packet.c','mqtt/mqtt_client_misc.c','-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration','-Wl,--gc-sections','-o',str(w/'control')];v.command_run(a,w,'compile');v.command_run([str(w/'control')],w,'run');counts={k:int(n) for k,n in re.findall(r'(regular|prefixes|invalid|readonly|partial|callbacks)=(\d+);',(w/'run.log').read_text())};assert len(counts)==6;counts.update(actual_source_bodies=True,omitted_definitions=[]);v.write_json(w/'result.json',counts);print(counts,flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
