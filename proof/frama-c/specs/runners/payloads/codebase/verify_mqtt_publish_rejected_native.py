"""Native early-topic-overflow PUBLISH cases, including read-only and partially initialized inputs."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--buffer-size',type=int,choices=[1,6,1024],default=1024);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();src=run/'mqtt__mqtt_client_packet.c/native-command.txt';control=w/'control.c';control.write_text(r'''#include "core/net.h"
#include "mqtt/mqtt_client_packet.h"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
typedef struct{uint64_t before[2];MqttClientContext c;uint64_t after[2];}Frame;
static const MqttClientContext ro_context={0};
int main(void){
 char topic[65537],saved[65537];Frame f,old;MqttPublishInfo info,oldinfo;unsigned long regular=0,partial=0,readonly=0,large=0;
 for(size_t n=0;n<=2048;n++){
  if(n+7<=MQTT_CLIENT_BUFFER_SIZE)continue;memset(topic,'T',n);topic[n]=0;memcpy(saved,topic,n+1);
  for(unsigned seed=0;seed<256;seed++){
   memset(&f,seed,sizeof f);memcpy(&old,&f,sizeof old);memset(&info,seed,sizeof info);info.topicName=topic;memcpy(&oldinfo,&info,sizeof info);
   assert(mqttClientFormatPublish(&f.c,&info)==ERROR_BUFFER_OVERFLOW);assert(!memcmp(&f,&old,sizeof f));assert(!memcmp(&info,&oldinfo,sizeof info));assert(!memcmp(topic,saved,n+1));regular++;
  }
  {MqttClientContext c;MqttPublishInfo p;p.topicName=topic;assert(mqttClientFormatPublish(&c,&p)==ERROR_BUFFER_OVERFLOW&&p.topicName==topic);partial++;}
  {const MqttPublishInfo p={.topicName=topic};assert(mqttClientFormatPublish((MqttClientContext*)&ro_context,(MqttPublishInfo*)&p)==ERROR_BUFFER_OVERFLOW&&p.topicName==topic);assert(ro_context.packet==NULL&&ro_context.packetId==0&&ro_context.packetLen==0&&ro_context.payloadPos==0&&ro_context.fragPos==0);readonly++;}
 }
 size_t sizes[]={65534,65535,65536};for(unsigned k=0;k<3;k++)for(unsigned seed=0;seed<256;seed++){
  size_t n=sizes[k];memset(topic,'L',n);topic[n]=0;memcpy(saved,topic,n+1);memset(&f,seed,sizeof f);memcpy(&old,&f,sizeof old);memset(&info,seed,sizeof info);info.topicName=topic;memcpy(&oldinfo,&info,sizeof info);
  assert(mqttClientFormatPublish(&f.c,&info)==ERROR_BUFFER_OVERFLOW);assert(!memcmp(&f,&old,sizeof f));assert(!memcmp(&info,&oldinfo,sizeof info));assert(!memcmp(topic,saved,n+1));large++;
 }
 printf("regular=%lu; partial=%lu; readonly=%lu; large=%lu; buffer=%u; original bodies passed\n",regular,partial,readonly,large,MQTT_CLIENT_BUFFER_SIZE);
}
''');extra={src,control,pathlib.Path(__file__),run/'run-inputs.json',run/'mqtt__mqtt_client_packet.c/config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[1:1]=['-DMQTT_CLIENT_BUFFER_SIZE='+str(args.buffer_size)];a[-1]=str(control);a+=['mqtt/mqtt_client_packet.c','mqtt/mqtt_client_misc.c','-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration','-Wl,--gc-sections','-o',str(w/'control')];v.command_run(a,w,'compile');v.command_run([str(w/'control')],w,'run');counts={k:int(n) for k,n in re.findall(r'(regular|partial|readonly|large|buffer)=(\d+);',(w/'run.log').read_text())};assert len(counts)==5;num=2049 if args.buffer_size<7 else 1031;assert counts['regular']==num*256 and counts['partial']==num and counts['readonly']==num and counts['large']==768;counts.update(actual_source_bodies=True,omitted_definitions=[]);v.write_json(w/'result.json',counts);print(counts,flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
