"""Original PUBLISH formatting: QoS IDs, buffered/streamed payloads, flags, length boundaries and partial errors."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();src=run/'mqtt__mqtt_client_packet.c/native-command.txt';control=w/'control.c';control.write_text(r'''#include "core/net.h"
#include "mqtt/mqtt_client_packet.h"
#include <assert.h>
#include <stdint.h>
#include <stddef.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef struct{uint64_t before[2];MqttClientContext c;uint64_t after[2];}Frame;
static void check(Frame *f,MqttPublishInfo *info){
 Frame expected;MqttPublishInfo oldinfo;memcpy(&expected,f,sizeof expected);memcpy(&oldinfo,info,sizeof oldinfo);unsigned char topic[2049],payload[1024];size_t len=strlen(info->topicName);assert(len<=2048);memcpy(topic,info->topicName,len+1);int status=ERROR_BUFFER_OVERFLOW;size_t n=5;int copied=0;
 if(7+len<=MQTT_CLIENT_BUFFER_SIZE){
  expected.c.buffer[5]=len/256;expected.c.buffer[6]=len%256;memcpy(expected.c.buffer+7,topic,len);n=7+len;int idok=1;
  if(info->qos){unsigned id=expected.c.packetId==65535?1:expected.c.packetId+1;expected.c.packetId=id;if(n+2>MQTT_CLIENT_BUFFER_SIZE)idok=0;else{expected.c.buffer[n++]=id/256;expected.c.buffer[n++]=id%256;}}
  if(idok){
   size_t remaining;if(!info->fragLen&&info->payloadLen<=MQTT_CLIENT_BUFFER_SIZE-n){copied=1;assert(info->payloadLen<=sizeof payload);memcpy(payload,info->payload,info->payloadLen);memcpy(expected.c.buffer+n,payload,info->payloadLen);n+=info->payloadLen;expected.c.packetLen=n-5;remaining=n-5;}
   else{expected.c.packetLen=n-5;remaining=expected.c.packetLen+info->payloadLen;}
   if(remaining>=268435456)status=ERROR_INVALID_LENGTH;
   else{size_t width=1,value=remaining;while(value>=128){width++;value/=128;}size_t start=4-width;expected.c.buffer[start]=0x30|(((unsigned)info->dup%2)<<3)|(((unsigned)info->qos%4)<<1)|((unsigned)info->retain%2);value=remaining;for(size_t k=0;k<width;k++){unsigned byte=value%128;value/=128;expected.c.buffer[start+1+k]=byte+(value?128:0);}expected.c.payloadPos=copied?info->payloadLen:0;expected.c.fragPos=0;expected.c.packet=f->c.buffer+start;expected.c.packetLen=n-start;status=NO_ERROR;}
  }
 }
 assert(mqttClientFormatPublish(&f->c,info)==status);assert(!memcmp(f,&expected,sizeof expected));assert(!memcmp(info,&oldinfo,sizeof oldinfo));assert(!memcmp(info->topicName,topic,len+1));if(copied)assert(!memcmp(info->payload,payload,info->payloadLen));
}
int main(void){
 _Static_assert(MQTT_CLIENT_BUFFER_SIZE==1024,"default profile");unsigned long regular=0,lengths=0,streamed=0,flags=0;Frame frame;char topic[2049];unsigned char payload[1024];memset(payload,0x6d,sizeof payload);MqttPublishInfo info;unsigned qos[]={0,1,2,3,4,0xffffffffu};size_t lens[]={0,1,120,121,122,123,1015,1016,1017,1018};
 for(unsigned li=0;li<10;li++){size_t len=lens[li];memset(topic,'T',len);topic[len]=0;
  for(uint32_t id=0;id<65536;id++)for(unsigned qi=0;qi<6;qi++){
   memset(&frame,id%256,sizeof frame);frame.c.packetId=id;memset(&info,0,sizeof info);info.topicName=topic;info.qos=(MqttQosLevel)qos[qi];info.payload=payload;info.payloadLen=id%8;info.fragLen=(id%4==0)?1:0;info.fragOffset=SIZE_MAX;info.packetId=NULL;info.dup=id%2;info.retain=id/2%2;check(&frame,&info);regular++;
  }
 }
 for(size_t len=0;len<=1024;len++){memset(topic,'L',len);topic[len]=0;for(unsigned sample=0;sample<256;sample++)for(unsigned qi=0;qi<3;qi++){
  memset(&frame,sample,sizeof frame);frame.c.packetId=sample*257;memset(&info,0,sizeof info);info.topicName=topic;info.qos=qi;info.payload=payload;info.payloadLen=sample*4;info.dup=1;info.retain=1;check(&frame,&info);lengths++;
 }}
 size_t sizes[]={0,1,127,128,16383,16384,2097151,2097152,268435455,268435456,SIZE_MAX,SIZE_MAX-1,SIZE_MAX-2,SIZE_MAX-3,SIZE_MAX-1024};
 for(unsigned li=0;li<5;li++){size_t len=lens[li];memset(topic,'S',len);topic[len]=0;for(unsigned qi=0;qi<6;qi++)for(unsigned id=0;id<8;id++)for(unsigned pi=0;pi<15;pi++)for(unsigned frag=1;frag<=2;frag++){
  memset(&frame,id*31,sizeof frame);frame.c.packetId=id*9362;memset(&info,0,sizeof info);info.topicName=topic;info.qos=(MqttQosLevel)qos[qi];info.payload=NULL;info.payloadLen=sizes[pi];info.fragLen=frag==1?1:SIZE_MAX;info.dup=1;check(&frame,&info);streamed++;
 }}
 topic[0]=0;for(unsigned dup=0;dup<256;dup++)for(unsigned retain=0;retain<256;retain++)for(unsigned qi=0;qi<6;qi++){
  memset(&frame,dup,sizeof frame);frame.c.packetId=65535;memset(&info,0,sizeof info);info.topicName=topic;info.qos=(MqttQosLevel)qos[qi];info.payload=payload;info.payloadLen=0;info.dup=(bool_t)(dup*0x01010101u);info.retain=(bool_t)(retain*0x01010101u);check(&frame,&info);flags++;
 }
 printf("regular=%lu; lengths=%lu; streamed=%lu; flags=%lu; original bodies and initialized frames passed\n",regular,lengths,streamed,flags);
}
''');extra={src,control,pathlib.Path(__file__),run/'run-inputs.json',run/'mqtt__mqtt_client_packet.c/config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['mqtt/mqtt_client_packet.c','mqtt/mqtt_client_misc.c','-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration','-Wl,--gc-sections','-o',str(w/'control')];v.command_run(a,w,'compile');v.command_run([str(w/'control')],w,'run');counts={k:int(n) for k,n in re.findall(r'(regular|lengths|streamed|flags)=(\d+);',(w/'run.log').read_text())};assert counts=={'regular':3932160,'lengths':787200,'streamed':7200,'flags':393216};counts.update(actual_source_bodies=True,omitted_definitions=[],scope='External nonoverlapping topic/payload and publish-info; original unsigned size_t wrapping retained for streamed header length');v.write_json(w/'result.json',counts);print(counts,flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
