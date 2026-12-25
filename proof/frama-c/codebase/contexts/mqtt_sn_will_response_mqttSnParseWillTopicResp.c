#include "mqtt_sn/mqtt_sn_message.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
_Static_assert(sizeof(MqttSnWillTopicResp)==1 && sizeof(size_t)==8 && sizeof(MqttSnReturnCode)==4,"Reviewed message and scalar layout");
void proofEvaGeneratedEntry(void) {
 MqttSnMessage message;MqttSnReturnCode code;error_t result;
 message.pos=0;message.length=0;result=mqttSnParseWillTopicResp(&message,NULL);
 /*@ assert empty_null: result==ERROR_INVALID_LENGTH; */
 message.pos=sizeof message.buffer;message.length=message.pos;result=mqttSnParseWillTopicResp(&message,&code+1);
 /*@ assert empty_end: result==ERROR_INVALID_LENGTH; */
 /*@ assert untouched_output: !\initialized(&code); */
 unsigned char byte=Frama_C_interval(0,255);
 message.pos=1;message.buffer[1]=byte;
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX);message.length=length;
 if(length<1)result=mqttSnParseWillTopicResp(&message,&code);
 else if(length==1)result=mqttSnParseWillTopicResp(&message,&code);
 else result=mqttSnParseWillTopicResp(&message,&code);
 /*@ assert exact_code: result==(length==1?ERROR_INVALID_LENGTH:NO_ERROR); */
 /*@ assert exact_value: length!=1 ==> code==byte && \initialized(&code); */
 /*@ assert prefix_unwritten: !\initialized(&message.buffer[0]); */
 /*@ assert suffix_unwritten: !\initialized(&message.buffer[2]); */
 /*@ assert metadata: message.pos==1 && message.length==length; */
 message.length=0;result=mqttSnParseWillTopicResp(&message,&code);
 /*@ assert wrapped_length: result==NO_ERROR && code==byte; */
 message.pos=sizeof message.buffer-1;message.buffer[message.pos]=255;message.length=SIZE_MAX;
 result=mqttSnParseWillTopicResp(&message,&code);
 /*@ assert final_byte: result==NO_ERROR && code==255; */
 message.length=message.pos;result=mqttSnParseWillTopicResp(&message,&code);
 /*@ assert error_preserves: result==ERROR_INVALID_LENGTH && code==255; */
}
