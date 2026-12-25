#include "mqtt_sn/mqtt_sn_message.c"
#include <__fc_builtin.h>
#include <stdint.h>
_Static_assert(sizeof(MqttSnUnsubAck)==2 && sizeof(size_t)==8 && sizeof(uint16_t)==2,"Reviewed packed message and scalar layout");
void proofEvaGeneratedEntry(void) {
 MqttSnMessage message;uint16_t out;error_t result;
 message.pos=0;message.length=0;result=mqttSnParseUnsubAck(&message,NULL);
 /*@ assert zero_null: result==ERROR_INVALID_LENGTH; */
 message.pos=sizeof message.buffer;message.length=message.pos;result=mqttSnParseUnsubAck(&message,&out+1);
 /*@ assert end_pointer: result==ERROR_INVALID_LENGTH; */
 /*@ assert untouched_output: !\initialized(&out); */
 message.pos=sizeof message.buffer-1;message.length=message.pos+1;result=mqttSnParseUnsubAck(&message,NULL);
 /*@ assert single_byte: result==ERROR_INVALID_LENGTH; */
 /*@ assert input_unwritten: !\initialized(&message.buffer[message.pos]); */
 uint8_t high=Frama_C_interval(0,255),low=Frama_C_interval(0,255);
 message.pos=1;message.length=3;message.buffer[1]=high;message.buffer[2]=low;
 result=mqttSnParseUnsubAck(&message,&out);
 /*@ assert successful: result==NO_ERROR; */
 /*@ assert decoded: out==256*high+low; */
 /*@ assert output_initialized: \initialized(&out); */
 /*@ assert frame: message.pos==1 && message.length==3 && message.buffer[1]==high && message.buffer[2]==low; */
 message.length=0;result=mqttSnParseUnsubAck(&message,&out);
 /*@ assert wrapped_length: result==NO_ERROR && out==256*high+low; */
 message.length=SIZE_MAX;result=mqttSnParseUnsubAck(&message,&out);
 /*@ assert huge_length: result==NO_ERROR && out==256*high+low; */
 message.length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX);
 size_t length=message.length;
 if(length==0) result=mqttSnParseUnsubAck(&message,&out);
 else if(length<3) result=mqttSnParseUnsubAck(&message,&out);
 else result=mqttSnParseUnsubAck(&message,&out);
 /*@ assert arbitrary_status: result==((size_t)(length-1)<2 ? ERROR_INVALID_LENGTH : NO_ERROR); */
 /*@ assert arbitrary_output: out==256*high+low; */
 /*@ assert suffix_unwritten: !\initialized(&message.buffer[3]); */
}
