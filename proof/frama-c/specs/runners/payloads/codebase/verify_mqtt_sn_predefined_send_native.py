"""Capture actual MQTT-SN send arguments; count and forward original formatter calls."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();native=run/'mqtt_sn__mqtt_sn_client.c/native-command.txt';src=w/'entry.c'
src.write_text(r'''#include "mqtt_sn/mqtt_sn_client.h"
#include "mqtt_sn/mqtt_sn_client_message.h"
#include "mqtt_sn/mqtt_sn_client_transport.h"
#include "mqtt_sn/mqtt_sn_message.h"
#include <assert.h>
#include <string.h>
#include <stdio.h>
static unsigned format_calls[2],send_calls;static error_t send_result;static size_t captured_length;static uint8_t captured[MQTT_SN_MAX_MSG_SIZE];
error_t __real_mqttSnFormatSubscribe(MqttSnMessage*,MqttSnFlags,uint16_t,uint16_t,const char_t*);
error_t __real_mqttSnFormatUnsubscribe(MqttSnMessage*,MqttSnFlags,uint16_t,uint16_t,const char_t*);
error_t __wrap_mqttSnFormatSubscribe(MqttSnMessage *m,MqttSnFlags f,uint16_t mid,uint16_t tid,const char_t *topic){format_calls[0]++;return __real_mqttSnFormatSubscribe(m,f,mid,tid,topic);}
error_t __wrap_mqttSnFormatUnsubscribe(MqttSnMessage *m,MqttSnFlags f,uint16_t mid,uint16_t tid,const char_t *topic){format_calls[1]++;return __real_mqttSnFormatUnsubscribe(m,f,mid,tid,topic);}
error_t __wrap_mqttSnClientSendDatagram(MqttSnClientContext *c,const void *data,size_t length){assert(data==c->message.buffer&&length<=sizeof captured);memcpy(captured,data,length);captured_length=length;send_calls++;return send_result;}
static unsigned long cases,predefined_cases,control_cases;
static void check(unsigned which,uint16_t predefinedId,error_t result,unsigned mode){
 MqttSnClientContext c,expected;memset(&c,0xCC,sizeof c);MqttSnPredefinedTopic table={.topicName=mode==1?"other":"sensor",.topicId=predefinedId};
 c.predefinedTopicTable=&table;c.predefinedTopicTableSize=1;c.msgId=0x1234;c.message.length=2;c.message.pos=71;c.message.buffer[0]=2;c.message.buffer[1]=MQTT_SN_MSG_TYPE_PINGRESP;
 c.state=MQTT_SN_CLIENT_STATE_ACTIVE;c.msgType=MQTT_SN_MSG_TYPE_PINGRESP;memcpy(&expected,&c,sizeof c);format_calls[0]=format_calls[1]=send_calls=0;send_result=result;systemTicks=0x87654321u;
 error_t e=which==0?mqttSnClientSendSubscribe(&c,"sensor",(MqttSnQosLevel)(((uint32_t)predefinedId<<16)|((~predefinedId)&65535))):mqttSnClientSendUnsubscribe(&c,"sensor");
 assert(e==result&&send_calls==1);unsigned requested=which==0?MQTT_SN_MSG_TYPE_SUBSCRIBE:MQTT_SN_MSG_TYPE_UNSUBSCRIBE;
 assert(c.state==MQTT_SN_CLIENT_STATE_SENDING_REQ&&c.msgType==requested&&c.msgId==0x1234&&c.retransmitStartTime==systemTicks&&c.keepAliveTimestamp==systemTicks);
 if(mode==0&&predefinedId!=0){
  assert(format_calls[0]==0&&format_calls[1]==0);assert(captured_length==2&&captured[0]==2&&captured[1]==MQTT_SN_MSG_TYPE_PINGRESP&&captured[1]!=requested);
  expected.state=MQTT_SN_CLIENT_STATE_SENDING_REQ;expected.msgType=requested;expected.retransmitStartTime=systemTicks;expected.keepAliveTimestamp=systemTicks;assert(memcmp(&c,&expected,sizeof c)==0);predefined_cases++;
  if(predefinedId==1&&result==NO_ERROR)printf("%s predefined_id=1 formats=0 sent=02%02x requested=%02x result=%d\n",which==0?"Subscribe":"Unsubscribe",captured[1],requested,e);
 }else{assert(format_calls[which]==1&&format_calls[!which]==0);assert(captured_length==11&&captured[0]==11&&captured[1]==requested&&memcmp(captured+5,"sensor",6)==0);control_cases++;}
 cases++;
}
int main(void){
 _Static_assert(MQTT_SN_CLIENT_SUPPORT==ENABLED&&MQTT_SN_CLIENT_DTLS_SUPPORT==ENABLED,"feature profile");
 const error_t errors[]={NO_ERROR,ERROR_WOULD_BLOCK,ERROR_FAILURE};for(unsigned w=0;w<2;w++)for(unsigned id=1;id<65536;id++)for(unsigned e=0;e<3;e++)check(w,id,errors[e],0);
 for(unsigned w=0;w<2;w++)for(unsigned e=0;e<3;e++){check(w,123,errors[e],1);check(w,0,errors[e],0);}
 assert(cases==393222&&predefined_cases==393210&&control_cases==12);printf("cases=%lu predefined=%lu controls=%lu\n",cases,predefined_cases,control_cases);return 0;}
''')
extra={pathlib.Path(__file__),native,src,run/'run-inputs.json',run/'mqtt_sn__mqtt_sn_client.c/config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(src);a+=['mqtt_sn/mqtt_sn_client_message.c','mqtt_sn/mqtt_sn_client_misc.c','mqtt_sn/mqtt_sn_message.c','mqtt_sn/mqtt_sn_debug.c',str(r.parent/'Common/cpu_endian.c'),str(r.parent/'Common/os_port_none.c'),'-O1','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration','-Wl,--gc-sections','-Wl,--wrap=mqttSnFormatSubscribe','-Wl,--wrap=mqttSnFormatUnsubscribe','-Wl,--wrap=mqttSnClientSendDatagram','-o',str(w/'native')];v.command_run(a,w,'compile',timeout=120);v.command_run([str(w/'native')],w,'run',timeout=180);log=(w/'run.log').read_text();assert 'cases=393222 predefined=393210 controls=12' in log;v.write_json(w/'result.json',{'all_checks_passed':True,'source_cases':393222,'predefined_counterexamples':393210,'formatting_controls':12,'finding':'Matching nonzero predefined topics skip formatting and pass the previous message buffer to the transport. State/message-type metadata nonetheless changes to Subscribe/Unsubscribe.','instrumentation':'Original target, lookup, formatter, header/swap, debug and bare-metal clock bodies. Network send captured without transmission; formatter linker wrappers count then forward to real bodies. Three send statuses, every nonzero uint16 predefined ID. O1/no-inline; no claim of an actual network transmission.','log':log});print(log,flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
