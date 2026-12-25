#include "mqtt_sn/mqtt_sn_client_message.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
_Static_assert(sizeof(MqttSnClientState)==4 && (MqttSnClientState)-1>0 && sizeof(MqttSnMsgType)==4 && (MqttSnMsgType)-1>0,"Full enum domains");
void proofEvaGeneratedEntry(void) {
 MqttSnClientContext context;MqttSnMessage message;error_t result;
 message.pos=sizeof message.buffer;message.length=message.pos;
 result=mqttSnClientProcessWillTopicResp(NULL,&message);
 /*@ assert empty_null: result==ERROR_INVALID_LENGTH; */
 result=mqttSnClientProcessWillTopicResp(&context+1,&message);
 /*@ assert empty_one_past: result==ERROR_INVALID_LENGTH; */
 /*@ assert state_unwritten: !\initialized(&context.state); */
 unsigned char byte=Frama_C_interval(0,255);message.pos=0;message.length=1;message.buffer[0]=byte;
 context.state=UINT32_MAX;result=mqttSnClientProcessWillTopicResp(&context,&message);
 /*@ assert ignored_state: result==NO_ERROR && context.state==UINT32_MAX; */
 /*@ assert type_unwritten: !\initialized(&context.msgType); */
 /*@ assert counter_unwritten: !\initialized(&context.keepAliveCounter); */
 context.state=MQTT_SN_CLIENT_STATE_SENDING_REQ;context.msgType=0;result=mqttSnClientProcessWillTopicResp(&context,&message);
 /*@ assert ignored_type: result==NO_ERROR && context.state==MQTT_SN_CLIENT_STATE_SENDING_REQ && context.msgType==0; */
 /*@ assert code_unwritten: !\initialized(&context.returnCode); */
 MqttSnClientState state=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 MqttSnMsgType type=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 context.state=state;context.msgType=type;
 if(state<MQTT_SN_CLIENT_STATE_SENDING_REQ)result=mqttSnClientProcessWillTopicResp(&context,&message);
 else if(state>MQTT_SN_CLIENT_STATE_SENDING_REQ)result=mqttSnClientProcessWillTopicResp(&context,&message);
 else if(type<MQTT_SN_MSG_TYPE_WILLTOPICUPD)result=mqttSnClientProcessWillTopicResp(&context,&message);
 else if(type>MQTT_SN_MSG_TYPE_WILLTOPICUPD)result=mqttSnClientProcessWillTopicResp(&context,&message);
 else result=mqttSnClientProcessWillTopicResp(&context,&message);
 /*@ assert exact_code: result==NO_ERROR; */
 /*@ assert exact_state: context.state==(state==MQTT_SN_CLIENT_STATE_SENDING_REQ && type==MQTT_SN_MSG_TYPE_WILLTOPICUPD?MQTT_SN_CLIENT_STATE_RESP_RECEIVED:state); */
 /*@ assert exact_type: context.msgType==(state==MQTT_SN_CLIENT_STATE_SENDING_REQ && type==MQTT_SN_MSG_TYPE_WILLTOPICUPD?MQTT_SN_MSG_TYPE_WILLTOPICRESP:type); */
 /*@ assert updated_fields: state==MQTT_SN_CLIENT_STATE_SENDING_REQ && type==MQTT_SN_MSG_TYPE_WILLTOPICUPD ==> context.returnCode==byte && context.keepAliveCounter==0 && \initialized(&context.returnCode) && \initialized(&context.keepAliveCounter); */
 context.state=MQTT_SN_CLIENT_STATE_SENDING_REQ;context.msgType=MQTT_SN_MSG_TYPE_WILLTOPICUPD;message.pos=1;message.length=0;message.buffer[1]=byte;
 result=mqttSnClientProcessWillTopicResp(&context,&message);
 /*@ assert wrapped_length: result==NO_ERROR && context.state==MQTT_SN_CLIENT_STATE_RESP_RECEIVED && context.msgType==MQTT_SN_MSG_TYPE_WILLTOPICRESP && context.returnCode==byte && context.keepAliveCounter==0; */
 context.state=MQTT_SN_CLIENT_STATE_SENDING_REQ;context.msgType=MQTT_SN_MSG_TYPE_WILLTOPICUPD;context.message.pos=0;context.message.length=SIZE_MAX;context.message.buffer[0]=byte;
 result=mqttSnClientProcessWillTopicResp(&context,&context.message);
 /*@ assert embedded_message: result==NO_ERROR && context.state==MQTT_SN_CLIENT_STATE_RESP_RECEIVED && context.msgType==MQTT_SN_MSG_TYPE_WILLTOPICRESP && context.returnCode==byte && context.keepAliveCounter==0; */
 /*@ assert embedded_preserved: context.message.pos==0 && context.message.length==SIZE_MAX && context.message.buffer[0]==byte; */
 message.length=message.pos;result=mqttSnClientProcessWillTopicResp(&context,&message);
 /*@ assert empty_preserves: result==ERROR_INVALID_LENGTH && context.returnCode==byte && context.state==MQTT_SN_CLIENT_STATE_RESP_RECEIVED; */
 /*@ assert unrelated_id: !\initialized(&context.msgId); */
 /*@ assert unrelated_socket: !\initialized(&context.socket); */
 /*@ assert unrelated_buffer: !\initialized(&context.message.buffer[1]); */
}
