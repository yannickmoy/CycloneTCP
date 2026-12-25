#include "mqtt_sn/mqtt_sn_client_message.c"
#include <__fc_builtin.h>
#include <stdint.h>
_Static_assert(sizeof(MqttSnClientState)==4 && (MqttSnClientState)-1>0 && sizeof(MqttSnDisconnect)==2 && sizeof(size_t)==8,"Reviewed enum and packed layouts");
void proofEvaGeneratedEntry(void) {
 MqttSnClientContext context;MqttSnMessage message;error_t result;
 message.pos=sizeof(message.buffer);message.length=message.pos+1;
 result=mqttSnClientProcessDisconnect(NULL,&message);
 /*@ assert truncated_null: result==ERROR_INVALID_LENGTH; */
 result=mqttSnClientProcessDisconnect(&context+1,&message);
 /*@ assert truncated_one_past: result==ERROR_INVALID_LENGTH; */
 result=mqttSnClientProcessDisconnect(&context,&message);
 /*@ assert truncated_fresh: result==ERROR_INVALID_LENGTH; */
 /*@ assert state_unwritten: !\initialized(&context.state); */
 message.length=message.pos;
 result=mqttSnClientProcessDisconnect(&context,&message);
 /*@ assert absent_success: result==NO_ERROR && context.state==MQTT_SN_CLIENT_STATE_DISCONNECTING; */
 /*@ assert state_initialized: \initialized(&context.state); */
 /*@ assert input_unwritten: !\initialized(&message.buffer[0]); */
 /*@ assert unused_type: !\initialized(&context.msgType); */
 uint8_t high=Frama_C_interval(0,255),low=Frama_C_interval(0,255);
 message.pos=1;message.length=3;message.buffer[1]=high;message.buffer[2]=low;
 MqttSnClientState old=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 context.state=old;result=mqttSnClientProcessDisconnect(&context,&message);
 /*@ assert pair_success: result==NO_ERROR && context.state==MQTT_SN_CLIENT_STATE_DISCONNECTING; */
 /*@ assert input_preserved: message.pos==1 && message.length==3 && message.buffer[1]==high && message.buffer[2]==low; */
 message.length=0;context.state=old;result=mqttSnClientProcessDisconnect(&context,&message);
 /*@ assert wrap_success: result==NO_ERROR && context.state==MQTT_SN_CLIENT_STATE_DISCONNECTING; */
 message.length=SIZE_MAX;context.state=old;result=mqttSnClientProcessDisconnect(&context,&message);
 /*@ assert huge_success: result==NO_ERROR && context.state==MQTT_SN_CLIENT_STATE_DISCONNECTING; */
 message.length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX);size_t length=message.length;context.state=old;
 if(length==0)result=mqttSnClientProcessDisconnect(&context,&message);
 else if(length==1)result=mqttSnClientProcessDisconnect(&context,&message);
 else if(length==2)result=mqttSnClientProcessDisconnect(&context,&message);
 else result=mqttSnClientProcessDisconnect(&context,&message);
 /*@ assert arbitrary_status: result==(length==2 ? ERROR_INVALID_LENGTH : NO_ERROR); */
 /*@ assert arbitrary_state: context.state==(length==2 ? old : MQTT_SN_CLIENT_STATE_DISCONNECTING); */
 context.message.pos=1;context.message.length=3;context.message.buffer[1]=high;context.message.buffer[2]=low;
 result=mqttSnClientProcessDisconnect(&context,&context.message);
 /*@ assert embedded_success: result==NO_ERROR && context.state==MQTT_SN_CLIENT_STATE_DISCONNECTING; */
 /*@ assert embedded_preserved: context.message.pos==1 && context.message.length==3 && context.message.buffer[1]==high && context.message.buffer[2]==low; */
 /*@ assert unused_counter: !\initialized(&context.keepAliveCounter); */
 /*@ assert unused_id: !\initialized(&context.msgId); */
 /*@ assert unused_socket: !\initialized(&context.socket); */
 /*@ assert unused_buffer: !\initialized(&context.message.buffer[0]); */
}
