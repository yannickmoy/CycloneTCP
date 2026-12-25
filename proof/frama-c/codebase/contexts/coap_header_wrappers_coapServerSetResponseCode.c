#include "coap/coap_server_request.c"
#include <__fc_builtin.h>
#include <stdint.h>
_Static_assert(sizeof(CoapMessageHeader)==4 && sizeof(size_t)==8 && sizeof(CoapCode)==4 && (CoapCode)-1>0,"Reviewed CoAP layout and unsigned enum representation");
void proofEvaGeneratedEntry(void) {
 CoapServerContext container;error_t result;CoapCode value=(CoapCode)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 result=coapServerSetResponseCode(NULL,value);
 /*@ assert null_error: result==ERROR_INVALID_PARAMETER; */
 container.response.length=(size_t)Frama_C_interval(0,3);
 result=coapServerSetResponseCode(&container,value);
 /*@ assert short_error: result==ERROR_INVALID_MESSAGE; */
 /*@ assert unused_header: !\initialized(&container.response.buffer[1]); */
 container.response.length=(size_t)Frama_C_unsigned_long_long_interval(4,SIZE_MAX);
 container.response.buffer[0]=(uint8_t)Frama_C_interval(0,255);
 container.response.buffer[1]=123;container.response.buffer[2]=89;container.response.buffer[3]=45;
 uint8_t old=container.response.buffer[0];
 result=coapServerSetResponseCode(&container,value);
 /*@ assert success: result==NO_ERROR; */
 /*@ assert exact_byte: container.response.buffer[1]==(uint8_t)value; */
 /*@ assert initialized_byte: \initialized(&container.response.buffer[1]); */
 /*@ assert neighbors: container.response.buffer[2]==89 && container.response.buffer[3]==45; */
 /*@ assert first_preserved: container.response.buffer[0]==old; */
 result=coapServerSetResponseCode(&container,(CoapCode)0);
 /*@ assert zero_success: result==NO_ERROR; */
 /*@ assert zero_byte: container.response.buffer[1]==0; */
 result=coapServerSetResponseCode(&container,(CoapCode)UINT32_MAX);
 /*@ assert maximum_success: result==NO_ERROR; */
 /*@ assert maximum_byte: container.response.buffer[1]==255; */
 container.response.length=SIZE_MAX;result=coapServerSetResponseCode(&container,(CoapCode)256);
 /*@ assert huge_length: result==NO_ERROR; */
 /*@ assert metadata_unchanged: container.response.length==SIZE_MAX; */
 static const CoapServerContext readonly={.response={.length=3}};
 result=coapServerSetResponseCode((CoapServerContext *)&readonly,value);
 /*@ assert readonly_short: result==ERROR_INVALID_MESSAGE; */
 CoapServerContext fresh;fresh.response.length=4;
 result=coapServerSetResponseCode(&fresh,value);
 /*@ assert fresh_success: result==NO_ERROR; */
 /*@ assert fresh_init: \initialized(&fresh.response.buffer[1]); */
 /*@ assert other_unwritten: !\initialized(&fresh.response.buffer[0]); */
}
