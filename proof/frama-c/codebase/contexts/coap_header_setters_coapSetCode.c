#include "coap/coap_message.c"
#include <__fc_builtin.h>
#include <stdint.h>
_Static_assert(sizeof(CoapMessageHeader)==4 && sizeof(size_t)==8 && sizeof(CoapCode)==4 && (CoapCode)-1>0,"Reviewed CoAP layout and unsigned enum representation");
void proofEvaGeneratedEntry(void) {
 CoapMessage message;error_t result;CoapCode value=(CoapCode)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 message.length=(size_t)Frama_C_interval(0,3);
 result=coapSetCode(&message,value);
 /*@ assert short_error: result==ERROR_INVALID_MESSAGE; */
 /*@ assert unused_header: !\initialized(&message.buffer[1]); */
 message.length=(size_t)Frama_C_unsigned_long_long_interval(4,SIZE_MAX);
 message.buffer[0]=(uint8_t)Frama_C_interval(0,255);
 message.buffer[1]=123;message.buffer[2]=89;message.buffer[3]=45;
 uint8_t old=message.buffer[0];
 result=coapSetCode(&message,value);
 /*@ assert success: result==NO_ERROR; */
 /*@ assert exact_byte: message.buffer[1]==(uint8_t)value; */
 /*@ assert initialized_byte: \initialized(&message.buffer[1]); */
 /*@ assert neighbors: message.buffer[2]==89 && message.buffer[3]==45; */
 /*@ assert first_preserved: message.buffer[0]==old; */
 result=coapSetCode(&message,(CoapCode)0);
 /*@ assert zero_success: result==NO_ERROR; */
 /*@ assert zero_byte: message.buffer[1]==0; */
 result=coapSetCode(&message,(CoapCode)UINT32_MAX);
 /*@ assert maximum_success: result==NO_ERROR; */
 /*@ assert maximum_byte: message.buffer[1]==255; */
 message.length=SIZE_MAX;result=coapSetCode(&message,(CoapCode)256);
 /*@ assert huge_length: result==NO_ERROR; */
 /*@ assert metadata_unchanged: message.length==SIZE_MAX; */
}
