"""Original SUBACK handler: partial errors, all return codes and callback ordering."""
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
static unsigned calls;static uint16_t decoded;static size_t observed_pos;static MqttClientState oldstate;
static void observe(MqttClientContext *c,uint16_t id){calls++;decoded=id;observed_pos=c->packetPos;oldstate=c->state;}
static void match(MqttClientContext *c,uint16_t id){observe(c,id);c->packetType=MQTT_PACKET_TYPE_SUBSCRIBE;c->packetId=id;c->state=MQTT_CLIENT_STATE_DISCONNECTED;c->subAckReturnCode=0xe1;c->callbacks.subAckCallback=NULL;}
static void mismatch(MqttClientContext *c,uint16_t id){observe(c,id);c->packetType=MQTT_PACKET_TYPE_SUBSCRIBE;c->packetId=id^1;c->state=MQTT_CLIENT_STATE_DISCONNECTED;c->subAckReturnCode=0xe2;}
static void marker(MqttClientContext *c,uint16_t id){observe(c,id);c->packetPos=0x1234;c->packetLen=0xbeef;c->subAckReturnCode=0xe3;}
static int valid_code(unsigned code){return code==0||code==1||code==2||code==128;}
static void oracle(Frame *f,unsigned id,unsigned code,size_t pos,size_t width,unsigned mode,size_t remaining){
 Frame expected;memcpy(&expected,f,sizeof expected);int status;
 if(width<2)status=ERROR_BUFFER_OVERFLOW;
 else if(width<3){status=ERROR_BUFFER_OVERFLOW;expected.c.packetPos=pos+2;}
 else{expected.c.packetPos=pos+3;status=width==3&&valid_code(code)?NO_ERROR:ERROR_INVALID_PACKET;
  if(status==NO_ERROR&&mode==0){expected.c.state=MQTT_CLIENT_STATE_PACKET_RECEIVED;expected.c.subAckReturnCode=code;}}
 assert(mqttClientProcessSubAck(&f->c,0,MQTT_QOS_LEVEL_0,0,remaining)==status);assert(!memcmp(f,&expected,sizeof expected));
}
int main(void){
 unsigned long regular=0,codes=0,prefixes=0,invalid=0,readonly=0,partial=0,callbacks=0;Frame f;uint8_t bytes[16],oldbytes[16];unsigned accepted[]={0,1,2,128};size_t remains[]={0,1,SIZE_MAX};
 for(uint32_t id=0;id<65536;id++)for(unsigned rc=0;rc<4;rc++)for(unsigned mode=0;mode<3;mode++)for(unsigned internal=0;internal<2;internal++){
  unsigned code=accepted[rc];size_t pos=id%8;memset(&f,id%256,sizeof f);memset(bytes,0x5a,sizeof bytes);f.c.packet=internal?f.c.buffer:bytes;f.c.packet[pos]=id/256;f.c.packet[pos+1]=id%256;f.c.packet[pos+2]=code;f.c.packetPos=pos;f.c.packetLen=pos+3;f.c.callbacks.subAckCallback=NULL;f.c.packetType=mode==2?MQTT_PACKET_TYPE_CONNECT:MQTT_PACKET_TYPE_SUBSCRIBE;f.c.packetId=mode==1?id^1:id;f.c.state=(MqttClientState)(id/16);memcpy(oldbytes,bytes,sizeof bytes);
  oracle(&f,id,code,pos,3,mode,remains[id%3]);assert(!memcmp(bytes,oldbytes,sizeof bytes));regular++;
 }
 for(unsigned code=0;code<256;code++)for(unsigned sample=0;sample<256;sample++)for(unsigned internal=0;internal<2;internal++){
  unsigned id=sample*257;size_t pos=sample%8;memset(&f,sample,sizeof f);memset(bytes,0x5a,sizeof bytes);f.c.packet=internal?f.c.buffer:bytes;f.c.packet[pos]=id/256;f.c.packet[pos+1]=id%256;f.c.packet[pos+2]=code;f.c.packetPos=pos;f.c.packetLen=pos+3;
  if(valid_code(code)){f.c.callbacks.subAckCallback=NULL;f.c.packetType=MQTT_PACKET_TYPE_SUBSCRIBE;f.c.packetId=id;}oracle(&f,id,code,pos,3,0,SIZE_MAX);codes++;
 }
 for(unsigned code=0;code<256;code++)for(unsigned pos=0;pos<8;pos++)for(unsigned width=0;width<=8;width++){
  memset(&f,0xa5,sizeof f);uint8_t *p=NULL;if(width>=2){p=malloc(pos+width);assert(p);memset(p,0x5a,pos+width);p[pos]=0x12;p[pos+1]=0x34;if(width>=3)p[pos+2]=code;}
  f.c.packet=p;f.c.packetPos=pos;f.c.packetLen=pos+width;
  if(width==3&&valid_code(code)){f.c.callbacks.subAckCallback=NULL;f.c.packetType=MQTT_PACKET_TYPE_SUBSCRIBE;f.c.packetId=0x1234;}
  oracle(&f,0x1234,code,pos,width,0,code&1?0:SIZE_MAX);free(p);prefixes++;
 }
 int bad[]={1,-1,INT_MIN,INT_MAX};
 for(unsigned mask=1;mask<8;mask++)for(unsigned a=0;a<4;a++)for(unsigned j=0;j<3;j++){
  int dup=mask&1?bad[a]:0;MqttQosLevel qos=(MqttQosLevel)(mask&2?bad[a]:0);int retain=mask&4?bad[a]:0;Frame expected;memset(&f,0xa5,sizeof f);memcpy(&expected,&f,sizeof f);calls=0;
  assert(mqttClientProcessSubAck(&f.c,dup,qos,retain,remains[j])==ERROR_INVALID_PACKET);assert(!memcmp(&f,&expected,sizeof f)&&calls==0);invalid++;
  assert(mqttClientProcessSubAck(NULL,dup,qos,retain,remains[j])==ERROR_INVALID_PACKET);invalid++;
 }
 static const MqttClientContext ro[]={{.packet=NULL,.packetPos=0,.packetLen=0},{.packet=NULL,.packetPos=0,.packetLen=1},{.packet=NULL,.packetPos=SIZE_MAX-2,.packetLen=SIZE_MAX-2}};
 for(unsigned a=0;a<3;a++)for(unsigned j=0;j<3;j++){assert(mqttClientProcessSubAck((MqttClientContext*)&ro[a],0,MQTT_QOS_LEVEL_0,0,remains[j])==ERROR_BUFFER_OVERFLOW);readonly++;}
 for(unsigned code=0;code<256;code++)for(unsigned width=2;width<=4;width++)for(unsigned mode=0;mode<3;mode++){
  MqttClientContext c;uint8_t b[4]={0x12,0x34,code,0};c.packet=b;c.packetPos=0;c.packetLen=width;
  if(width==3&&valid_code(code)){c.callbacks.subAckCallback=NULL;c.packetType=mode==2?MQTT_PACKET_TYPE_CONNECT:MQTT_PACKET_TYPE_SUBSCRIBE;if(mode!=2)c.packetId=mode==1?0x1235:0x1234;}
  int status=width==2?ERROR_BUFFER_OVERFLOW:width==3&&valid_code(code)?NO_ERROR:ERROR_INVALID_PACKET;
  assert(mqttClientProcessSubAck(&c,0,MQTT_QOS_LEVEL_0,0,SIZE_MAX)==status);assert(c.packetPos==(width==2?2:3));if(status==NO_ERROR&&mode==0)assert(c.state==MQTT_CLIENT_STATE_PACKET_RECEIVED&&c.subAckReturnCode==code);partial++;
 }
 MqttClientSubAckCallback cb[]={observe,match,mismatch,marker};
 for(uint32_t id=0;id<65536;id++)for(unsigned rc=0;rc<4;rc++)for(unsigned mode=0;mode<4;mode++){
  unsigned code=accepted[rc];size_t pos=id%8;memset(&f,id%256,sizeof f);bytes[pos]=id/256;bytes[pos+1]=id%256;bytes[pos+2]=code;f.c.packet=bytes;f.c.packetPos=pos;f.c.packetLen=pos+3;f.c.callbacks.subAckCallback=cb[mode];f.c.packetType=id&1?MQTT_PACKET_TYPE_SUBSCRIBE:MQTT_PACKET_TYPE_CONNECT;f.c.packetId=id^((id>>1)&1);f.c.state=(MqttClientState)(id/16);MqttClientState initial=f.c.state;Frame expected;memcpy(&expected,&f,sizeof f);expected.c.packetPos=pos+3;
  if(mode==1){expected.c.packetType=MQTT_PACKET_TYPE_SUBSCRIBE;expected.c.packetId=id;expected.c.state=MQTT_CLIENT_STATE_DISCONNECTED;expected.c.subAckReturnCode=0xe1;expected.c.callbacks.subAckCallback=NULL;}
  if(mode==2){expected.c.packetType=MQTT_PACKET_TYPE_SUBSCRIBE;expected.c.packetId=id^1;expected.c.state=MQTT_CLIENT_STATE_DISCONNECTED;expected.c.subAckReturnCode=0xe2;}
  if(mode==3){expected.c.packetPos=0x1234;expected.c.packetLen=0xbeef;expected.c.subAckReturnCode=0xe3;}
  if(expected.c.packetType==MQTT_PACKET_TYPE_SUBSCRIBE&&expected.c.packetId==id){expected.c.subAckReturnCode=code;expected.c.state=MQTT_CLIENT_STATE_PACKET_RECEIVED;}
  calls=0;assert(mqttClientProcessSubAck(&f.c,0,MQTT_QOS_LEVEL_0,0,id&1?SIZE_MAX:0)==NO_ERROR);assert(calls==1&&decoded==id&&observed_pos==pos+3&&oldstate==initial);assert(!memcmp(&f,&expected,sizeof f));callbacks++;
 }
 printf("regular=%lu; codes=%lu; prefixes=%lu; invalid=%lu; readonly=%lu; partial=%lu; callbacks=%lu; original bodies, partial error writes and return-code semantics passed\n",regular,codes,prefixes,invalid,readonly,partial,callbacks);
}
''');extra={src,control,pathlib.Path(__file__),run/'run-inputs.json',profile/'config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['mqtt/mqtt_client_packet.c','mqtt/mqtt_client_misc.c','-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration','-Wl,--gc-sections','-o',str(w/'control')];v.command_run(a,w,'compile');v.command_run([str(w/'control')],w,'run');counts={k:int(n) for k,n in re.findall(r'(regular|codes|prefixes|invalid|readonly|partial|callbacks)=(\d+);',(w/'run.log').read_text())};assert len(counts)==7;counts.update(actual_source_bodies=True,omitted_definitions=[]);v.write_json(w/'result.json',counts);print(counts,flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
