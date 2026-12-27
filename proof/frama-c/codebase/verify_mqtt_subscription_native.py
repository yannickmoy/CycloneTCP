"""Original SUBSCRIBE/UNSUBSCRIBE formatting: rollover, partial errors, lengths, QoS and ordered aliases."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--buffer-size',type=int,choices=[1,6,7,9,10,1024],default=1024);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();src=run/'mqtt__mqtt_client_packet.c/native-command.txt';control=w/'control.c';control.write_text(r'''#include "core/net.h"
#include "mqtt/mqtt_client_packet.h"
#include <assert.h>
#include <stdint.h>
#include <stddef.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef struct{uint64_t before[2];MqttClientContext c;uint64_t after[2];}Frame;
static error_t call(unsigned f,MqttClientContext *c,const char *topic,MqttQosLevel qos){return f?mqttClientFormatUnsubscribe(c,topic):mqttClientFormatSubscribe(c,topic,qos);}
static size_t string_length(const unsigned char *p){size_t n=0;while(p[n]){assert(n<65536);n++;}return n;}
static void check(Frame *frame,unsigned f,const char *topic,MqttQosLevel qos,ptrdiff_t offset){
 Frame expected;memcpy(&expected,frame,sizeof expected);unsigned next=frame->c.packetId==65535?1:frame->c.packetId+1;expected.c.packetId=next;int status=ERROR_BUFFER_OVERFLOW;
#if MQTT_CLIENT_BUFFER_SIZE >= 7
 unsigned char saved[65537],payload[1024];size_t oldlen=0;if(offset<0){oldlen=string_length((const unsigned char*)topic);memcpy(saved,topic,oldlen+1);}
 expected.c.buffer[5]=next/256;expected.c.buffer[6]=next%256;
 const unsigned char *q=offset>=0?(const unsigned char*)&expected.c+offset:(const unsigned char*)topic;size_t len=string_length(q);
 if(9+len<=MQTT_CLIENT_BUFFER_SIZE){
  expected.c.buffer[7]=len/256;expected.c.buffer[8]=len%256;for(size_t k=0;k<len;k++)payload[k]=q[k];for(size_t k=0;k<len;k++)expected.c.buffer[9+k]=payload[k];size_t n=9+len;
  if(f||n+1<=MQTT_CLIENT_BUFFER_SIZE){
   if(!f)expected.c.buffer[n++]=(unsigned)qos%256;size_t remaining=n-5;assert(remaining<16384);size_t width=remaining<128?1:2;size_t start=4-width;expected.c.buffer[start]=f?0xa2:0x82;expected.c.buffer[start+1]=remaining%128+(width==2?128:0);if(width==2)expected.c.buffer[start+2]=remaining/128;expected.c.packet=frame->c.buffer+start;expected.c.packetLen=n-start;status=NO_ERROR;
  }
 }
#endif
 assert(call(f,&frame->c,topic,qos)==status);assert(!memcmp(frame,&expected,sizeof expected));
#if MQTT_CLIENT_BUFFER_SIZE >= 7
 if(offset<0)assert(!memcmp(topic,saved,oldlen+1));
#endif
}
int main(void){
 unsigned long regular=0,lengths=0,qos_cases=0,partial=0,null_short=0,aliases=0,metadata_alias=0,large=0;Frame frame;char topic[65537];size_t lens[]={0,1,122,123,124,1014,1015,1016};
 for(unsigned li=0;li<8;li++){size_t len=lens[li];memset(topic,'T',len);topic[len]=0;
  for(uint32_t id=0;id<65536;id++)for(unsigned f=0;f<2;f++){memset(&frame,id%256,sizeof frame);frame.c.packetId=id;check(&frame,f,topic,(MqttQosLevel)id,-1);regular++;}
 }
 for(size_t len=0;len<=1024;len++){memset(topic,'L',len);topic[len]=0;
  for(unsigned sample=0;sample<256;sample++)for(unsigned f=0;f<2;f++){memset(&frame,sample,sizeof frame);frame.c.packetId=sample*257;check(&frame,f,topic,(MqttQosLevel)(sample*257),-1);lengths++;}
 }
 for(unsigned li=0;li<2;li++){size_t len=li?123:0;memset(topic,'Q',len);topic[len]=0;
  for(uint32_t x=0;x<65536;x++)for(unsigned part=0;part<3;part++){uint32_t qos=part==0?x:part==1?x<<16:x*65537u;memset(&frame,x%256,sizeof frame);frame.c.packetId=x;check(&frame,0,topic,(MqttQosLevel)qos,-1);qos_cases++;}
 }
 for(unsigned f=0;f<2;f++)for(unsigned sample=0;sample<256;sample++)for(unsigned li=0;li<8;li++){
  size_t len=lens[li];memset(topic,'P',len);topic[len]=0;MqttClientContext c;unsigned id=sample*257,next=id==65535?1:id+1;c.packetId=id;
  int status=MQTT_CLIENT_BUFFER_SIZE<7||9+len+(f?0:1)>MQTT_CLIENT_BUFFER_SIZE?ERROR_BUFFER_OVERFLOW:NO_ERROR;
  assert(call(f,&c,topic,(MqttQosLevel)(sample*257))==status&&c.packetId==next);
#if MQTT_CLIENT_BUFFER_SIZE >= 7
  assert(c.buffer[5]==next/256&&c.buffer[6]==next%256);
  if(9+len<=MQTT_CLIENT_BUFFER_SIZE){assert(c.buffer[7]==len/256&&c.buffer[8]==len%256);for(size_t k=0;k<len;k++)assert(c.buffer[9+k]=='P');}
  if(status==NO_ERROR){size_t remaining=len+(f?4:5),start=remaining<128?3:2;assert(c.packet==c.buffer+start&&c.packetLen==9+len+(f?0:1)-start);}
#endif
  partial++;
 }
#if MQTT_CLIENT_BUFFER_SIZE < 7
 for(uint32_t id=0;id<65536;id++)for(unsigned f=0;f<2;f++){memset(&frame,id%256,sizeof frame);frame.c.packetId=id;check(&frame,f,NULL,(MqttQosLevel)0xdeadbeefu,-1);null_short++;}
#endif
 const unsigned positions[]={0,2,3,7,7,8,8},sizes[]={0,2,1,1,2,0,1};
 for(unsigned c=0;c<7;c++){
  size_t pos=positions[c],len=sizes[c];if(pos+len>=MQTT_CLIENT_BUFFER_SIZE)continue;
  for(uint32_t id=0;id<65536;id++)for(unsigned f=0;f<2;f++){
   memset(&frame,id%256,sizeof frame);frame.c.packetId=id;for(size_t k=0;k<len;k++)frame.c.buffer[pos+k]='A'+k;frame.c.buffer[pos+len]=0;check(&frame,f,(char*)frame.c.buffer+pos,(MqttQosLevel)id,offsetof(MqttClientContext,buffer)+pos);aliases++;
  }
 }
 _Static_assert(offsetof(MqttClientContext,subAckReturnCode)==offsetof(MqttClientContext,packetId)+2,"metadata string terminator");size_t one=1;assert(*(unsigned char*)&one==1);
 unsigned ids[]={0,1,254,255,256,257,32767,32768,65280,65534,65535};
 for(unsigned k=0;k<11;k++)for(unsigned f=0;f<2;f++){
  memset(&frame,0,sizeof frame);frame.c.packetId=ids[k];frame.c.subAckReturnCode=0;const char *p=(const char*)&frame.c.packetId;size_t before=string_length((const unsigned char*)p);check(&frame,f,p,MQTT_QOS_LEVEL_2,offsetof(MqttClientContext,packetId));size_t after=string_length((const unsigned char*)p);if(ids[k]==255)printf("metadata alias: initial ID255 string length%zu, new ID%u string length%zu\n",before,frame.c.packetId,after);metadata_alias++;
 }
 size_t large_lens[]={1024,1025,65535,65536};
 for(unsigned li=0;li<4;li++){size_t len=large_lens[li];memset(topic,'B',len);topic[len]=0;for(unsigned sample=0;sample<8;sample++)for(unsigned f=0;f<2;f++){memset(&frame,sample,sizeof frame);frame.c.packetId=sample*8191;check(&frame,f,topic,(MqttQosLevel)0xffffffffu,-1);large++;}}
 printf("regular=%lu; lengths=%lu; qos_cases=%lu; partial=%lu; null_short=%lu; aliases=%lu; metadata_alias=%lu; large=%lu; buffer=%u; original bodies and complete initialized frames passed\n",regular,lengths,qos_cases,partial,null_short,aliases,metadata_alias,large,MQTT_CLIENT_BUFFER_SIZE);
}
''');extra={src,control,pathlib.Path(__file__),run/'run-inputs.json',run/'mqtt__mqtt_client_packet.c/config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[1:1]=['-DMQTT_CLIENT_BUFFER_SIZE='+str(args.buffer_size)];a[-1]=str(control);a+=['mqtt/mqtt_client_packet.c','mqtt/mqtt_client_misc.c','-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration','-Wl,--gc-sections','-o',str(w/'control')];v.command_run(a,w,'compile');v.command_run([str(w/'control')],w,'run');counts={k:int(n) for k,n in re.findall(r'(regular|lengths|qos_cases|partial|null_short|aliases|metadata_alias|large|buffer)=(\d+);',(w/'run.log').read_text())};assert len(counts)==9;assert counts['regular']==1048576 and counts['lengths']==524800 and counts['qos_cases']==393216 and counts['partial']==4096 and counts['metadata_alias']==22 and counts['large']==64;assert counts['null_short']==(131072 if args.buffer_size<7 else 0);assert counts['aliases']==131072*sum(pos+n<args.buffer_size for pos,n in [(0,0),(2,2),(3,1),(7,1),(7,2),(8,0),(8,1)]);counts.update(actual_source_bodies=True,omitted_definitions=[],metadata_alias_scope='GCC x86_64 little-endian object representation; outside stable-topic precondition');v.write_json(w/'result.json',counts);print(counts,flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
