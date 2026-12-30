"""Check actual MQTT-SN will-response processors and parsers, including embedded-message inputs."""
import argparse,pathlib,json,sys,shlex
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'mqtt_sn__mqtt_sn_client_message.c';native=profile/'native-command.txt';control=out/'control.c'
control.write_text(r'''#include "mqtt_sn/mqtt_sn_client_message.c"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
static unsigned calls;
static void check(unsigned mode,uint32_t state,uint32_t type,unsigned byte,size_t pos,size_t length) {
 MqttSnClientContext context,expected;MqttSnMessage message,before;
 memset(&context,byte+1,sizeof context);memset(&message,byte,sizeof message);
 context.state=(MqttSnClientState)state;context.msgType=(MqttSnMsgType)type;
 message.pos=pos;message.length=length;if(pos<sizeof message.buffer)message.buffer[pos]=(uint8_t)byte;
 memcpy(&before,&message,sizeof message);if(byte%2)memcpy(&context.message,&message,sizeof message);
 memcpy(&expected,&context,sizeof context);
 MqttSnMsgType request=mode==0?MQTT_SN_MSG_TYPE_WILLTOPICUPD:MQTT_SN_MSG_TYPE_WILLMSGUPD;
 MqttSnMsgType response=mode==0?MQTT_SN_MSG_TYPE_WILLTOPICRESP:MQTT_SN_MSG_TYPE_WILLMSGRESP;
 if(length!=pos && state==MQTT_SN_CLIENT_STATE_SENDING_REQ && type==request){expected.state=MQTT_SN_CLIENT_STATE_RESP_RECEIVED;expected.msgType=response;expected.returnCode=(MqttSnReturnCode)byte;expected.keepAliveCounter=0;}
 const MqttSnMessage *input=byte%2?&context.message:&message;
 error_t result=mode==0?mqttSnClientProcessWillTopicResp(&context,input):mqttSnClientProcessWillMsgResp(&context,input);calls++;
 assert(result==(length==pos?ERROR_INVALID_LENGTH:NO_ERROR));assert(memcmp(&context,&expected,sizeof context)==0);assert(memcmp(&message,&before,sizeof message)==0);
}
int main(void) {
 const uint32_t high[]={0,65536,UINT32_MAX-65535};const uint32_t states[]={0,MQTT_SN_CLIENT_STATE_SENDING_REQ,UINT32_MAX};
 for(unsigned mode=0;mode<2;mode++) {
  uint32_t types[]={0,mode==0?MQTT_SN_MSG_TYPE_WILLTOPICUPD:MQTT_SN_MSG_TYPE_WILLMSGUPD,UINT32_MAX};
  for(unsigned part=0;part<3;part++)for(unsigned low=0;low<65536;low++)for(unsigned k=0;k<3;k++)for(unsigned length=0;length<2;length++) {
   check(mode,high[part]+low,types[k],low%256,0,length);
   check(mode,states[k],high[part]+low,low%256,0,length);
  }
  check(mode,MQTT_SN_CLIENT_STATE_SENDING_REQ,types[1],255,1,0);
  check(mode,MQTT_SN_CLIENT_STATE_SENDING_REQ,types[1],254,MQTT_SN_MAX_MSG_SIZE,SIZE_MAX);
  MqttSnClientContext context;MqttSnMessage message;message.pos=sizeof message.buffer;message.length=message.pos;
  error_t result=mode==0?mqttSnClientProcessWillTopicResp(NULL,&message):mqttSnClientProcessWillMsgResp(NULL,&message);calls++;assert(result==ERROR_INVALID_LENGTH);
  result=mode==0?mqttSnClientProcessWillTopicResp(&context+1,&message):mqttSnClientProcessWillMsgResp(&context+1,&message);calls++;assert(result==ERROR_INVALID_LENGTH);
 }
 assert(calls==4718600);printf("calls=%u; uint32 state/type partitions, all byte codes, separate/embedded messages, wrapped lengths and full frames passed\n",calls);
}
''')
extra={native,control,profile/'config/net_config.h',pathlib.Path(__file__).resolve()};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['mqtt_sn/mqtt_sn_message.c','-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')]
try:v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run')
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after;v.write_json(out/'result.json',{'inputs_unchanged':True,'actual_calls':4718600,'scope':'Actual processors and parsers; uint32 state/type partitions, byte return codes, empty/normal/wrapped lengths and separate/embedded input messages, complete context/message frames.'});print((out/'run.log').read_text())
