"""Exercise original PUBREC/PUBREL decoding and response generation, including overlapping input/output buffers."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--buffer-size',type=int,choices=[1,6,7,1024],default=1024);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();src=run/'mqtt__mqtt_client_packet.c/native-command.txt';control=w/'control.c';control.write_text(r'''#include "core/net.h"
#include "mqtt/mqtt_client_packet.h"
#include <assert.h>
#include <stdint.h>
#include <limits.h>
#include <stdio.h>
#include <string.h>
typedef struct{uint64_t before[2];MqttClientContext c;uint64_t after[2];}Frame;
typedef error_t (*Handler)(MqttClientContext *,bool_t,MqttQosLevel,bool_t,size_t);
static unsigned calls,decoded;static size_t observed_pos;static MqttClientState oldstate;
static void observe(MqttClientContext *c,uint16_t id){calls++;decoded=id;observed_pos=c->packetPos;oldstate=c->state;}
static void mutate(MqttClientContext *c,uint16_t id){observe(c,id);c->packet[c->packetPos-2]^=255;c->packet[c->packetPos-1]^=255;c->packetType=MQTT_PACKET_TYPE_CONNECT;}
static void redirect(MqttClientContext *c,uint16_t id){observe(c,id);c->packet=NULL;c->packetPos=0x1234;c->packetLen=0xbeef;c->state=MQTT_CLIENT_STATE_DISCONNECTED;}
static void clear(MqttClientContext *c,uint16_t id){observe(c,id);c->callbacks.pubRecCallback=NULL;c->callbacks.pubRelCallback=NULL;c->packetId=id^1;}
static void expected_response(Frame *expected,MqttClientContext *actual,unsigned f,unsigned id){
#if MQTT_CLIENT_BUFFER_SIZE >= 7
 expected->c.buffer[3]=f?112:98;expected->c.buffer[4]=2;expected->c.buffer[5]=id/256;expected->c.buffer[6]=id%256;expected->c.packet=actual->buffer+3;expected->c.packetLen=4;expected->c.packetPos=0;expected->c.state=MQTT_CLIENT_STATE_SENDING_PACKET;if(!f)expected->c.packetType=MQTT_PACKET_TYPE_PUBREL;
#endif
}
int main(void){
 unsigned long regular=0,shorts=0,invalid=0,readonly=0,partial=0,callbacks=0;Frame frame,expected;uint8_t bytes[16],oldbytes[16];Handler fn[]={mqttClientProcessPubRec,mqttClientProcessPubRel};size_t remains[]={0,1,SIZE_MAX};
 for(unsigned f=0;f<2;f++)for(uint32_t id=0;id<65536;id++)for(unsigned internal=0;internal<2;internal++)for(unsigned pos=0;pos<8;pos++){
  if(internal&&pos+2>MQTT_CLIENT_BUFFER_SIZE)continue;
  memset(&frame,id%256,sizeof frame);memset(bytes,0x5a,sizeof bytes);frame.c.packet=internal?frame.c.buffer:bytes;frame.c.packet[pos]=id/256;frame.c.packet[pos+1]=id%256;frame.c.packetPos=pos;frame.c.packetLen=pos+2+(id&1);frame.c.callbacks.pubRecCallback=NULL;frame.c.callbacks.pubRelCallback=NULL;frame.c.state=(MqttClientState)id;frame.c.packetType=(MqttPacketType)(id/256);memcpy(&expected,&frame,sizeof frame);memcpy(oldbytes,bytes,sizeof bytes);expected.c.packetPos=pos+2;expected_response(&expected,&frame.c,f,id);
  assert(fn[f](&frame.c,0,(MqttQosLevel)f,0,remains[id%3])==(MQTT_CLIENT_BUFFER_SIZE>=7?NO_ERROR:ERROR_BUFFER_OVERFLOW));assert(!memcmp(&frame,&expected,sizeof frame)&&!memcmp(bytes,oldbytes,sizeof bytes));regular++;
 }
 for(unsigned f=0;f<2;f++)for(unsigned pos=0;pos<8;pos++)for(unsigned width=0;width<2;width++)for(unsigned j=0;j<3;j++){
  memset(&frame,0xa5,sizeof frame);frame.c.packet=NULL;frame.c.packetPos=pos;frame.c.packetLen=pos+width;memcpy(&expected,&frame,sizeof frame);calls=0;
  assert(fn[f](&frame.c,0,(MqttQosLevel)f,0,remains[j])==ERROR_BUFFER_OVERFLOW);assert(!memcmp(&frame,&expected,sizeof frame)&&calls==0);shorts++;
 }
 int bad[]={-1,2,INT_MIN,INT_MAX};
 for(unsigned f=0;f<2;f++)for(unsigned mask=1;mask<8;mask++)for(unsigned a=0;a<4;a++)for(unsigned j=0;j<3;j++){
  int dup=mask&1?bad[a]:0;MqttQosLevel qos=(MqttQosLevel)(mask&2?bad[a]:(int)f);int retain=mask&4?bad[a]:0;memset(&frame,0xa5,sizeof frame);memcpy(&expected,&frame,sizeof frame);calls=0;
  assert(fn[f](&frame.c,dup,qos,retain,remains[j])==ERROR_INVALID_PACKET);assert(!memcmp(&frame,&expected,sizeof frame)&&calls==0);invalid++;
  assert(fn[f](NULL,dup,qos,retain,remains[j])==ERROR_INVALID_PACKET);invalid++;
 }
 static const MqttClientContext ro[]={{.packet=NULL,.packetPos=0,.packetLen=0},{.packet=NULL,.packetPos=0,.packetLen=1},{.packet=NULL,.packetPos=SIZE_MAX-2,.packetLen=SIZE_MAX-2}};
 for(unsigned f=0;f<2;f++)for(unsigned a=0;a<3;a++)for(unsigned j=0;j<3;j++){assert(fn[f]((MqttClientContext*)&ro[a],0,(MqttQosLevel)f,0,remains[j])==ERROR_BUFFER_OVERFLOW);readonly++;}
 for(unsigned f=0;f<2;f++)for(unsigned sample=0;sample<256;sample++)for(unsigned pos=0;pos<8;pos++){
  MqttClientContext c;uint8_t b[10];b[pos]=sample;b[pos+1]=sample;c.packet=b;c.packetPos=pos;c.packetLen=pos+2;c.callbacks.pubRecCallback=NULL;c.callbacks.pubRelCallback=NULL;
  assert(fn[f](&c,0,(MqttQosLevel)f,0,SIZE_MAX)==(MQTT_CLIENT_BUFFER_SIZE>=7?NO_ERROR:ERROR_BUFFER_OVERFLOW));
#if MQTT_CLIENT_BUFFER_SIZE >= 7
  assert(c.packet==c.buffer+3&&c.packetPos==0&&c.packetLen==4&&c.state==MQTT_CLIENT_STATE_SENDING_PACKET);assert(c.buffer[3]==(f?112:98)&&c.buffer[4]==2&&c.buffer[5]==sample&&c.buffer[6]==sample);if(!f)assert(c.packetType==MQTT_PACKET_TYPE_PUBREL);
#else
  assert(c.packet==b&&c.packetPos==pos+2&&c.packetLen==pos+2);
#endif
  partial++;
 }
 MqttClientPubRecCallback cb[]={observe,mutate,redirect,clear};
 for(unsigned f=0;f<2;f++)for(uint32_t id=0;id<65536;id++)for(unsigned mode=0;mode<4;mode++){
  size_t pos=id%8;memset(&frame,id%256,sizeof frame);memset(bytes,0x5a,sizeof bytes);bytes[pos]=id/256;bytes[pos+1]=id%256;frame.c.packet=bytes;frame.c.packetPos=pos;frame.c.packetLen=pos+2;frame.c.callbacks.pubRecCallback=cb[mode];frame.c.callbacks.pubRelCallback=cb[mode];frame.c.state=(MqttClientState)(id/16);frame.c.packetType=MQTT_PACKET_TYPE_PUBLISH;MqttClientState initial=frame.c.state;memcpy(&expected,&frame,sizeof frame);expected.c.packetPos=pos+2;memcpy(oldbytes,bytes,sizeof bytes);
  if(mode==1){expected.c.packetType=MQTT_PACKET_TYPE_CONNECT;oldbytes[pos]^=255;oldbytes[pos+1]^=255;}
  if(mode==2){expected.c.packet=NULL;expected.c.packetPos=0x1234;expected.c.packetLen=0xbeef;expected.c.state=MQTT_CLIENT_STATE_DISCONNECTED;}
  if(mode==3){expected.c.callbacks.pubRecCallback=NULL;expected.c.callbacks.pubRelCallback=NULL;expected.c.packetId=id^1;}
  expected_response(&expected,&frame.c,f,id);calls=0;assert(fn[f](&frame.c,0,(MqttQosLevel)f,0,id&1?SIZE_MAX:0)==(MQTT_CLIENT_BUFFER_SIZE>=7?NO_ERROR:ERROR_BUFFER_OVERFLOW));assert(calls==1&&decoded==id&&observed_pos==pos+2&&oldstate==initial);assert(!memcmp(&frame,&expected,sizeof frame)&&!memcmp(bytes,oldbytes,sizeof bytes));callbacks++;
 }
 printf("regular=%lu; shorts=%lu; invalid=%lu; readonly=%lu; partial=%lu; callbacks=%lu; buffer=%u; original bodies and overlapping input/output frames passed\n",regular,shorts,invalid,readonly,partial,callbacks,MQTT_CLIENT_BUFFER_SIZE);
}
''');extra={src,control,pathlib.Path(__file__),run/'run-inputs.json',run/'mqtt__mqtt_client_packet.c/config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[1:1]=['-DMQTT_CLIENT_BUFFER_SIZE='+str(args.buffer_size)];a[-1]=str(control);a+=['mqtt/mqtt_client_packet.c','mqtt/mqtt_client_misc.c','-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration','-Wl,--gc-sections','-o',str(w/'control')];v.command_run(a,w,'compile');v.command_run([str(w/'control')],w,'run');counts={k:int(n) for k,n in re.findall(r'(regular|shorts|invalid|readonly|partial|callbacks|buffer)=(\d+);',(w/'run.log').read_text())};assert len(counts)==7;assert counts['regular']==2*65536*(8+min(8,max(0,args.buffer_size-1)));assert counts['shorts']==96 and counts['invalid']==336 and counts['readonly']==18 and counts['partial']==4096 and counts['callbacks']==524288;counts.update(actual_source_bodies=True,omitted_definitions=[]);v.write_json(w/'result.json',counts);print(counts,flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
