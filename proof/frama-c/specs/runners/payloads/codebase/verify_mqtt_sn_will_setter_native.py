"""Original Will setter: ordered byte oracle, errors, empty payloads and aliases."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();src=run/'mqtt_sn__mqtt_sn_client.c/native-command.txt';control=w/'control.c';control.write_text(r'''#include "core/net.h"
#include "mqtt_sn/mqtt_sn_client.h"
#include <assert.h>
#include <stdint.h>
#include <limits.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
_Static_assert(MQTT_SN_CLIENT_MAX_WILL_TOPIC_LEN==32 && MQTT_SN_CLIENT_MAX_WILL_PAYLOAD_LEN==32,"Reviewed bounds");
typedef struct {uint64_t before;MqttSnClientContext c;uint64_t after;} Frame;
static unsigned long regular,errors,changed,consumed,metadata,null_cases,readonly_cases,partial,wide_flags,flag_witness,flags_changed;
static void fill(char *s,unsigned n,unsigned seed){for(unsigned k=0;k<n;k++)s[k]=(char)(1+(k*37+seed)%255);s[n]=0;}
static void check(Frame *f,const char *topic,const void *message,size_t length,MqttSnQosLevel qos,bool_t retain){
 Frame expected;memcpy(&expected,f,sizeof expected);size_t n=0;if(topic)while(topic[n])n++;
 int status=topic==NULL?ERROR_INVALID_PARAMETER:n>32?ERROR_INVALID_LENGTH:length>0 && message==NULL?ERROR_INVALID_PARAMETER:length>32?ERROR_INVALID_LENGTH:NO_ERROR;
 if(topic && n<=32){
  char snapshot[33];for(size_t k=0;k<=n;k++)snapshot[k]=topic[k];
  for(size_t k=0;k<=n;k++)expected.c.willMessage.topic[k]=snapshot[k];
  if(status==NO_ERROR){
   for(size_t k=0;k<length;k++){
    const unsigned char *p=(const unsigned char*)message+k;
    uintptr_t offset=(uintptr_t)p-(uintptr_t)f;
    unsigned char byte=offset<sizeof *f?((unsigned char*)&expected)[offset]:*p;
    expected.c.willMessage.payload[k]=byte;
   }
   expected.c.willMessage.length=length;expected.c.willMessage.flags.all=(expected.c.willMessage.flags.all&0x8F)|(((uint32_t)qos&3)<<5)|(((uint32_t)retain&1)<<4);if(expected.c.willMessage.flags.all!=f->c.willMessage.flags.all)flags_changed++;
  }
 }
 assert(mqttSnClientSetWillMessage(&f->c,topic,message,length,qos,retain)==status);
 assert(!memcmp(f,&expected,sizeof expected));
}
int main(void){
 char topic[128],message[64],topic_old[128],message_old[64];Frame f;
 for(unsigned seed=0;seed<256;seed++)for(unsigned n=0;n<=64;n++)for(size_t length=0;length<=64;length++){
  fill(topic,n,seed);for(unsigned k=0;k<64;k++)message[k]=(char)(seed+k*33);memcpy(topic_old,topic,n+1);memcpy(message_old,message,64);memset(&f,0xa5,sizeof f);f.c.willMessage.flags.all=(uint8_t)seed;
  check(&f,topic,message,length,(MqttSnQosLevel)(seed%4),(bool_t)(seed-128));assert(!memcmp(topic,topic_old,n+1)&&!memcmp(message,message_old,64));regular++;
 }
 size_t sizes[]={0,1,32,33,UINT_MAX,SIZE_MAX};
 for(unsigned seed=0;seed<256;seed++)for(unsigned n=0;n<=33;n++)for(unsigned j=0;j<6;j++){
  fill(topic,n,seed);memset(&f,0xa5,sizeof f);f.c.willMessage.flags.all=(uint8_t)seed;check(&f,topic,NULL,sizes[j],(MqttSnQosLevel)UINT_MAX,INT_MIN);errors++;
  if(sizes[j]>32){char *byte=malloc(1);assert(byte);*byte=(char)seed;memset(&f,0xa5,sizeof f);f.c.willMessage.flags.all=(uint8_t)seed;check(&f,topic,byte,sizes[j],(MqttSnQosLevel)INT_MAX,INT_MAX);free(byte);errors++;}
 }
 for(unsigned seed=0;seed<256;seed++)for(unsigned n=0;n<=32;n++)for(unsigned off=0;off<=32;off++)for(unsigned len=0;len<=32 && off+len<=33;len++){
  fill(topic,n,seed);memset(&f,0xa5,sizeof f);f.c.willMessage.flags.all=(uint8_t)seed;check(&f,topic,f.c.willMessage.topic+off,len,MQTT_SN_QOS_LEVEL_2,seed);changed++;
 }
 for(unsigned seed=0;seed<256;seed++)for(unsigned n=0;n<=31;n++)for(unsigned len=0;len<=32;len++){
  memset(&f,0xa5,sizeof f);f.c.willMessage.flags.all=(uint8_t)seed;fill((char*)f.c.willMessage.payload,n,seed);for(unsigned k=0;k<64;k++)message[k]=(char)(seed+k*33);
  check(&f,(char*)f.c.willMessage.payload,message,len,MQTT_SN_QOS_LEVEL_1,seed);consumed++;
 }
 for(unsigned seed=0;seed<256;seed++)for(unsigned len=0;len<=sizeof(size_t);len++){
  memset(&f,0xa5,sizeof f);f.c.willMessage.flags.all=(uint8_t)seed;f.c.willMessage.length=(size_t)seed*65537;fill(topic,seed%33,seed);
  check(&f,topic,&f.c.willMessage.length,len,MQTT_SN_QOS_LEVEL_0,seed);metadata++;
 }
 static const MqttSnClientContext ro={0};
 for(unsigned seed=0;seed<256;seed++)for(unsigned mask=0;mask<3;mask++){
  char *byte=malloc(1);assert(byte);*byte=(char)seed;
  assert(mqttSnClientSetWillMessage(mask&1?(MqttSnClientContext*)&ro:NULL,mask&2?byte:NULL,NULL,SIZE_MAX,MQTT_SN_QOS_LEVEL_0,0)==ERROR_INVALID_PARAMETER);free(byte);null_cases++;
 }
 for(unsigned seed=0;seed<256;seed++)for(unsigned n=33;n<128;n++){
  fill(topic,n,seed);assert(mqttSnClientSetWillMessage((MqttSnClientContext*)&ro,topic,NULL,SIZE_MAX,MQTT_SN_QOS_LEVEL_0,0)==ERROR_INVALID_LENGTH);readonly_cases++;
 }
 for(unsigned n=0;n<=32;n++)for(unsigned len=0;len<=32;len++){
  MqttSnClientContext c;c.willMessage.flags.all=(uint8_t)n;fill(topic,n,n);for(unsigned k=0;k<64;k++)message[k]=(char)k;
  assert(mqttSnClientSetWillMessage(&c,topic,len?message:NULL,len,MQTT_SN_QOS_LEVEL_2,7)==NO_ERROR);
  for(unsigned k=0;k<=n;k++)assert(c.willMessage.topic[k]==topic[k]);for(unsigned k=0;k<len;k++)assert(c.willMessage.payload[k]==(unsigned char)message[k]);
  assert(c.willMessage.length==len&&c.willMessage.flags.qos==MQTT_SN_QOS_LEVEL_2&&c.willMessage.flags.retain==1);partial++;
 }
 for(unsigned x=0;x<65536;x++){
  memset(&f,0xa5,sizeof f);f.c.willMessage.flags.all=x&255;fill(topic,x%33,x);for(unsigned k=0;k<64;k++)message[k]=(char)(x+k);
  check(&f,topic,message,(x>>8)%33,(MqttSnQosLevel)(((uint32_t)x<<16)|((~x)&65535)),(int)x-32768);wide_flags++;
 }
 {MqttSnClientContext c;memset(&c,0xa5,sizeof c);c.willMessage.flags.all=0;assert(mqttSnClientSetWillMessage(&c,"",NULL,0,MQTT_SN_QOS_LEVEL_1,1)==NO_ERROR);assert(c.willMessage.flags.all==0x30);flag_witness++;}
 assert(flags_changed>0);printf("wide_flags=%lu; flag_witness=%lu; flags_changed=%lu; ",wide_flags,flag_witness,flags_changed);
 printf("regular=%lu; errors=%lu; changed=%lu; consumed=%lu; metadata=%lu; null=%lu; readonly=%lu; partial=%lu; original setter, ordered frame oracle and ASan/UBSan passed\n",regular,errors,changed,consumed,metadata,null_cases,readonly_cases,partial);
}
''');extra={src,control,pathlib.Path(__file__),run/'run-inputs.json',run/'mqtt_sn__mqtt_sn_client.c/config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['mqtt_sn/mqtt_sn_client.c','-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration','-Wl,--gc-sections','-o',str(w/'control')];v.command_run(a,w,'compile');v.command_run([str(w/'control')],w,'run',timeout=240);counts={k:int(n) for k,n in re.findall(r'(regular|errors|changed|consumed|metadata|null|readonly|partial|wide_flags|flag_witness|flags_changed)=(\d+);',(w/'run.log').read_text())};assert len(counts)==11;counts.update(actual_source_bodies=True,omitted_definitions=[]);v.write_json(w/'result.json',counts);print(counts,flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
