"""Original Will setter: ordered byte oracle, errors, empty payloads and aliases."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();src=run/'mqtt__mqtt_client.c/native-command.txt';control=w/'control.c';control.write_text(r'''#include "core/net.h"
#include "mqtt/mqtt_client.h"
#include <assert.h>
#include <stdint.h>
#include <limits.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
_Static_assert(MQTT_CLIENT_MAX_WILL_TOPIC_LEN==16 && MQTT_CLIENT_MAX_WILL_PAYLOAD_LEN==16,"Reviewed bounds");
typedef struct {uint64_t before;MqttClientContext c;uint64_t after;} Frame;
static unsigned long regular,errors,changed,consumed,metadata,null_cases,readonly_cases,partial;
static void fill(char *s,unsigned n,unsigned seed){for(unsigned k=0;k<n;k++)s[k]=(char)(1+(k*37+seed)%255);s[n]=0;}
static void check(Frame *f,const char *topic,const void *message,size_t length,MqttQosLevel qos,bool_t retain){
 Frame expected;memcpy(&expected,f,sizeof expected);size_t n=0;if(topic)while(topic[n])n++;
 int status=topic==NULL?ERROR_INVALID_PARAMETER:n>16?ERROR_INVALID_LENGTH:length>0 && message==NULL?ERROR_INVALID_PARAMETER:length>16?ERROR_INVALID_LENGTH:NO_ERROR;
 if(topic && n<=16){
  char snapshot[17];for(size_t k=0;k<=n;k++)snapshot[k]=topic[k];
  for(size_t k=0;k<=n;k++)expected.c.settings.willMessage.topic[k]=snapshot[k];
  if(status==NO_ERROR){
   for(size_t k=0;k<length;k++){
    const unsigned char *p=(const unsigned char*)message+k;
    uintptr_t offset=(uintptr_t)p-(uintptr_t)f;
    unsigned char byte=offset<sizeof *f?((unsigned char*)&expected)[offset]:*p;
    expected.c.settings.willMessage.payload[k]=byte;
   }
   expected.c.settings.willMessage.length=length;expected.c.settings.willMessage.qos=qos;expected.c.settings.willMessage.retain=retain;
  }
 }
 assert(mqttClientSetWillMessage(&f->c,topic,message,length,qos,retain)==status);
 assert(!memcmp(f,&expected,sizeof expected));
}
int main(void){
 char topic[128],message[64],topic_old[128],message_old[64];Frame f;
 for(unsigned seed=0;seed<256;seed++)for(unsigned n=0;n<=32;n++)for(size_t length=0;length<=32;length++){
  fill(topic,n,seed);for(unsigned k=0;k<64;k++)message[k]=(char)(seed+k*17);memcpy(topic_old,topic,n+1);memcpy(message_old,message,64);memset(&f,0xa5,sizeof f);
  check(&f,topic,message,length,(MqttQosLevel)(seed%4),(bool_t)(seed-128));assert(!memcmp(topic,topic_old,n+1)&&!memcmp(message,message_old,64));regular++;
 }
 size_t sizes[]={0,1,16,17,UINT_MAX,SIZE_MAX};
 for(unsigned seed=0;seed<256;seed++)for(unsigned n=0;n<=17;n++)for(unsigned j=0;j<6;j++){
  fill(topic,n,seed);memset(&f,0xa5,sizeof f);check(&f,topic,NULL,sizes[j],(MqttQosLevel)UINT_MAX,INT_MIN);errors++;
  if(sizes[j]>16){char *byte=malloc(1);assert(byte);*byte=(char)seed;memset(&f,0xa5,sizeof f);check(&f,topic,byte,sizes[j],(MqttQosLevel)INT_MAX,INT_MAX);free(byte);errors++;}
 }
 for(unsigned seed=0;seed<256;seed++)for(unsigned n=0;n<=16;n++)for(unsigned off=0;off<=16;off++)for(unsigned len=0;len<=16 && off+len<=17;len++){
  fill(topic,n,seed);memset(&f,0xa5,sizeof f);check(&f,topic,f.c.settings.willMessage.topic+off,len,MQTT_QOS_LEVEL_2,seed);changed++;
 }
 for(unsigned seed=0;seed<256;seed++)for(unsigned n=0;n<=15;n++)for(unsigned len=0;len<=16;len++){
  memset(&f,0xa5,sizeof f);fill((char*)f.c.settings.willMessage.payload,n,seed);for(unsigned k=0;k<64;k++)message[k]=(char)(seed+k*17);
  check(&f,(char*)f.c.settings.willMessage.payload,message,len,MQTT_QOS_LEVEL_1,seed);consumed++;
 }
 for(unsigned seed=0;seed<256;seed++)for(unsigned len=0;len<=sizeof(size_t);len++){
  memset(&f,0xa5,sizeof f);f.c.settings.willMessage.length=(size_t)seed*65537;fill(topic,seed%17,seed);
  check(&f,topic,&f.c.settings.willMessage.length,len,MQTT_QOS_LEVEL_0,seed);metadata++;
 }
 static const MqttClientContext ro={0};
 for(unsigned seed=0;seed<256;seed++)for(unsigned mask=0;mask<3;mask++){
  char *byte=malloc(1);assert(byte);*byte=(char)seed;
  assert(mqttClientSetWillMessage(mask&1?(MqttClientContext*)&ro:NULL,mask&2?byte:NULL,NULL,SIZE_MAX,MQTT_QOS_LEVEL_0,0)==ERROR_INVALID_PARAMETER);free(byte);null_cases++;
 }
 for(unsigned seed=0;seed<256;seed++)for(unsigned n=17;n<128;n++){
  fill(topic,n,seed);assert(mqttClientSetWillMessage((MqttClientContext*)&ro,topic,NULL,SIZE_MAX,MQTT_QOS_LEVEL_0,0)==ERROR_INVALID_LENGTH);readonly_cases++;
 }
 for(unsigned n=0;n<=16;n++)for(unsigned len=0;len<=16;len++){
  MqttClientContext c;fill(topic,n,n);for(unsigned k=0;k<64;k++)message[k]=(char)k;
  assert(mqttClientSetWillMessage(&c,topic,len?message:NULL,len,MQTT_QOS_LEVEL_2,7)==NO_ERROR);
  for(unsigned k=0;k<=n;k++)assert(c.settings.willMessage.topic[k]==topic[k]);for(unsigned k=0;k<len;k++)assert(c.settings.willMessage.payload[k]==(unsigned char)message[k]);
  assert(c.settings.willMessage.length==len&&c.settings.willMessage.qos==MQTT_QOS_LEVEL_2&&c.settings.willMessage.retain==7);partial++;
 }
 printf("regular=%lu; errors=%lu; changed=%lu; consumed=%lu; metadata=%lu; null=%lu; readonly=%lu; partial=%lu; original setter, ordered frame oracle and ASan/UBSan passed\n",regular,errors,changed,consumed,metadata,null_cases,readonly_cases,partial);
}
''');extra={src,control,pathlib.Path(__file__),run/'run-inputs.json',run/'mqtt__mqtt_client.c/config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['mqtt/mqtt_client.c','-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration','-Wl,--gc-sections','-o',str(w/'control')];v.command_run(a,w,'compile');v.command_run([str(w/'control')],w,'run');counts={k:int(n) for k,n in re.findall(r'(regular|errors|changed|consumed|metadata|null|readonly|partial)=(\d+);',(w/'run.log').read_text())};assert len(counts)==8;counts.update(actual_source_bodies=True,omitted_definitions=[]);v.write_json(w/'result.json',counts);print(counts,flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
