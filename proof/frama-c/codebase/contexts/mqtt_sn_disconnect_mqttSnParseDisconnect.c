#include "mqtt_sn/mqtt_sn_message.c"
#include <__fc_builtin.h>
#include <stdint.h>
_Static_assert(sizeof(MqttSnDisconnect)==2 && sizeof(size_t)==8 && sizeof(uint16_t)==2,"Reviewed packed message and scalar layout");
void proofEvaGeneratedEntry(void) {
 MqttSnMessage message;uint16_t out, untouched;error_t result;
 message.pos=0;message.length=0;result=mqttSnParseDisconnect(&message,&out);
 /*@ assert absent: result==NO_ERROR && out==0; */
 /*@ assert absent_initialized: \initialized(&out); */
 /*@ assert empty_input_unwritten: !\initialized(&message.buffer[0]); */
 message.pos=sizeof message.buffer;message.length=message.pos;out=123;
 result=mqttSnParseDisconnect(&message,&out);
 /*@ assert end_pointer: result==NO_ERROR && out==0; */
 /*@ assert end_frame: message.pos==sizeof(message.buffer) && message.length==sizeof(message.buffer); */
 message.length=message.pos+1;result=mqttSnParseDisconnect(&message,NULL);
 /*@ assert truncated_null: result==ERROR_INVALID_LENGTH; */
 result=mqttSnParseDisconnect(&message,&untouched+1);
 /*@ assert truncated_one_past: result==ERROR_INVALID_LENGTH; */
 /*@ assert untouched_output: !\initialized(&untouched); */
 message.pos=sizeof message.buffer-1;message.length=message.pos+1;
 result=mqttSnParseDisconnect(&message,&out);
 /*@ assert single_byte: result==ERROR_INVALID_LENGTH && out==0; */
 /*@ assert input_unwritten: !\initialized(&message.buffer[message.pos]); */
 uint8_t high=Frama_C_interval(0,255),low=Frama_C_interval(0,255);
 message.pos=1;message.length=3;message.buffer[1]=high;message.buffer[2]=low;
 result=mqttSnParseDisconnect(&message,&untouched);
 /*@ assert successful: result==NO_ERROR; */
 /*@ assert decoded: untouched==256*high+low; */
 /*@ assert output_initialized: \initialized(&untouched); */
 /*@ assert frame: message.pos==1 && message.length==3 && message.buffer[1]==high && message.buffer[2]==low; */
 message.length=0;result=mqttSnParseDisconnect(&message,&out);
 /*@ assert wrapped_length: result==NO_ERROR && out==256*high+low; */
 message.length=SIZE_MAX;result=mqttSnParseDisconnect(&message,&out);
 /*@ assert huge_length: result==NO_ERROR && out==256*high+low; */
 message.length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX);
 size_t length=message.length;out=0x5aa5;
 if(length==0) result=mqttSnParseDisconnect(&message,&out);
 else if(length==1) result=mqttSnParseDisconnect(&message,&out);
 else if(length==2) result=mqttSnParseDisconnect(&message,&out);
 else result=mqttSnParseDisconnect(&message,&out);
 /*@ assert arbitrary_status: result==(length==2 ? ERROR_INVALID_LENGTH : NO_ERROR); */
 /*@ assert arbitrary_output: out==(length==1 ? 0 : length==2 ? 0x5aa5 : 256*high+low); */
 /*@ assert suffix_unwritten: !\initialized(&message.buffer[3]); */
}
