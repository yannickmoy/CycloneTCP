"""Original PINGRESP body: no-callback contract and separate ordered-callback diagnostics."""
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
static unsigned calls;static MqttClientContext *seen;static MqttClientState oldstate;static MqttPacketType oldtype;
static void observe(MqttClientContext *c){calls++;seen=c;oldstate=c->state;oldtype=c->packetType;}
static void to_ping(MqttClientContext *c){observe(c);c->packetType=MQTT_PACKET_TYPE_PINGREQ;c->state=MQTT_CLIENT_STATE_DISCONNECTED;c->callbacks.pingRespCallback=NULL;}
static void away(MqttClientContext *c){observe(c);c->packetType=MQTT_PACKET_TYPE_CONNECT;c->state=MQTT_CLIENT_STATE_DISCONNECTED;}
static void marker(MqttClientContext *c){observe(c);c->packetPos=0x1234;}
static unsigned long regular,invalid,qos_cases,readonly_cases,partial,callbacks;
int main(void){
 size_t lengths[]={0,1,SIZE_MAX};Frame f,expected;
 for(unsigned sample=0;sample<65536;sample++)for(unsigned j=0;j<3;j++){
  memset(&f,sample%256,sizeof f);f.c.callbacks.pingRespCallback=NULL;f.c.packetType=(MqttPacketType)(sample%256);f.c.state=(MqttClientState)(sample/256);memcpy(&expected,&f,sizeof f);
  if(f.c.packetType==MQTT_PACKET_TYPE_PINGREQ)expected.c.state=MQTT_CLIENT_STATE_PACKET_RECEIVED;
  assert(mqttClientProcessPingResp(&f.c,0,MQTT_QOS_LEVEL_0,0,lengths[j])==NO_ERROR);assert(!memcmp(&f,&expected,sizeof f));regular++;
 }
 int bad[]={1,-1,INT_MIN,INT_MAX};
 for(unsigned mask=1;mask<8;mask++)for(unsigned a=0;a<4;a++)for(unsigned j=0;j<3;j++){
  int dup=mask&1?bad[a]:0;MqttQosLevel qos=(MqttQosLevel)(mask&2?bad[a]:0);int retain=mask&4?bad[a]:0;
  memset(&f,0xa5,sizeof f);memcpy(&expected,&f,sizeof f);calls=0;
  assert(mqttClientProcessPingResp(&f.c,dup,qos,retain,lengths[j])==ERROR_INVALID_PACKET);assert(!memcmp(&f,&expected,sizeof f)&&calls==0);invalid++;
  assert(mqttClientProcessPingResp(NULL,dup,qos,retain,lengths[j])==ERROR_INVALID_PACKET);invalid++;
 }
 for(unsigned q=1;q<65536;q++)for(unsigned j=0;j<3;j++){assert(mqttClientProcessPingResp(NULL,0,(MqttQosLevel)q,0,lengths[j])==ERROR_INVALID_PACKET);qos_cases++;}
 static const MqttClientContext ro={.callbacks={.pingRespCallback=NULL},.packetType=MQTT_PACKET_TYPE_CONNECT,.state=MQTT_CLIENT_STATE_DISCONNECTED};
 for(unsigned n=0;n<65536;n++){assert(mqttClientProcessPingResp((MqttClientContext*)&ro,0,MQTT_QOS_LEVEL_0,0,n)==NO_ERROR);readonly_cases++;}
 for(unsigned type=0;type<256;type++)for(unsigned j=0;j<3;j++){
  MqttClientContext c;c.callbacks.pingRespCallback=NULL;c.packetType=(MqttPacketType)type;
  assert(mqttClientProcessPingResp(&c,0,MQTT_QOS_LEVEL_0,0,lengths[j])==NO_ERROR);
  if(type==MQTT_PACKET_TYPE_PINGREQ)assert(c.state==MQTT_CLIENT_STATE_PACKET_RECEIVED);partial++;
 }
 MqttClientPingRespCallback cb[]={observe,to_ping,away,marker};
 for(unsigned sample=0;sample<65536;sample++)for(unsigned mode=0;mode<4;mode++)for(unsigned j=0;j<3;j++){
  memset(&f,sample%256,sizeof f);f.c.callbacks.pingRespCallback=cb[mode];f.c.packetType=(MqttPacketType)(sample%16);f.c.state=(MqttClientState)(sample/16);memcpy(&expected,&f,sizeof f);MqttPacketType initial_type=f.c.packetType;MqttClientState initial_state=f.c.state;
  if(mode==1){expected.c.packetType=MQTT_PACKET_TYPE_PINGREQ;expected.c.state=MQTT_CLIENT_STATE_DISCONNECTED;expected.c.callbacks.pingRespCallback=NULL;}
  if(mode==2){expected.c.packetType=MQTT_PACKET_TYPE_CONNECT;expected.c.state=MQTT_CLIENT_STATE_DISCONNECTED;}
  if(mode==3)expected.c.packetPos=0x1234;
  if(expected.c.packetType==MQTT_PACKET_TYPE_PINGREQ)expected.c.state=MQTT_CLIENT_STATE_PACKET_RECEIVED;
  calls=0;assert(mqttClientProcessPingResp(&f.c,0,MQTT_QOS_LEVEL_0,0,lengths[j])==NO_ERROR);assert(calls==1&&seen==&f.c&&oldstate==initial_state&&oldtype==initial_type);assert(!memcmp(&f,&expected,sizeof f));callbacks++;
 }
 printf("regular=%lu; invalid=%lu; qos=%lu; readonly=%lu; partial=%lu; callbacks=%lu; original body; callback cases are separate from no-callback contract\n",regular,invalid,qos_cases,readonly_cases,partial,callbacks);
}
''');extra={src,control,pathlib.Path(__file__),run/'run-inputs.json',profile/'config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['mqtt/mqtt_client_packet.c','mqtt/mqtt_client_misc.c','-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration','-Wl,--gc-sections','-o',str(w/'control')];v.command_run(a,w,'compile');v.command_run([str(w/'control')],w,'run');counts={k:int(n) for k,n in re.findall(r'(regular|invalid|qos|readonly|partial|callbacks)=(\d+);',(w/'run.log').read_text())};assert len(counts)==6;counts.update(actual_source_bodies=True,omitted_definitions=[]);v.write_json(w/'result.json',counts);print(counts,flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
