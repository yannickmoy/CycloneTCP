#include "coap/coap_server_request.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <stddef.h>
_Static_assert(sizeof(size_t)==8 && sizeof(CoapCode)==4 && (CoapCode)-1>0 && sizeof(CoapMessageHeader)==4 && offsetof(CoapMessageHeader,code)==1 && COAP_MAX_MSG_SIZE>=4,"Reviewed CoAP code layout");
void proofEvaGeneratedEntry(void) {
 struct {uint32_t left;CoapServerContext object;uint32_t right;} envelope;
 uint32_t marker=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);envelope.left=marker;envelope.right=marker;
 CoapCode code;error_t error;
 error=coapServerGetMethodCode(NULL,&code);
 /*@ assert null_parent: error==ERROR_INVALID_PARAMETER; */
 error=coapServerGetMethodCode(&envelope.object+1,NULL);
 /*@ assert null_output_before_parent: error==ERROR_INVALID_PARAMETER; */
 /*@ assert length_unwritten: !\initialized(&envelope.object.request.length); */
 envelope.object.request.length=0;error=coapServerGetMethodCode(&envelope.object,&code+1);
 /*@ assert malformed_0: error==ERROR_INVALID_MESSAGE; */
 envelope.object.request.length=1;error=coapServerGetMethodCode(&envelope.object,&code+1);
 /*@ assert malformed_1: error==ERROR_INVALID_MESSAGE; */
 envelope.object.request.length=2;error=coapServerGetMethodCode(&envelope.object,&code+1);
 /*@ assert malformed_2: error==ERROR_INVALID_MESSAGE; */
 envelope.object.request.length=3;error=coapServerGetMethodCode(&envelope.object,&code+1);
 /*@ assert malformed_3: error==ERROR_INVALID_MESSAGE; */
 /*@ assert byte_unwritten: !\initialized(&envelope.object.request.buffer[1]); */
 /*@ assert output_unwritten: !\initialized(&code); */
 uint8_t input=Frama_C_interval(0,255);envelope.object.request.buffer[1]=input;
 size_t length=Frama_C_unsigned_long_long_interval(0,UINT64_MAX);envelope.object.request.length=length;
 error=coapServerGetMethodCode(&envelope.object,&code);
 /*@ assert exact_result: error==(length<4 ? ERROR_INVALID_MESSAGE : NO_ERROR); */
 /*@ assert exact_code: length>=4 ==> code==(CoapCode)input; */
 /*@ assert output_initialized: length>=4 ==> \initialized(&code); */
 /*@ assert failed_output_unwritten: length<4 ==> !\initialized(&code); */
 envelope.object.request.length=SIZE_MAX;error=coapServerGetMethodCode(&envelope.object,&code);
 /*@ assert maximum_length: error==NO_ERROR && code==(CoapCode)input; */
 /*@ assert byte_preserved: envelope.object.request.buffer[1]==input; */
 /*@ assert length_preserved: envelope.object.request.length==SIZE_MAX; */
 /*@ assert untouched_pos: !\initialized(&envelope.object.request.pos); */
 /*@ assert untouched_buffer_0: !\initialized(&envelope.object.request.buffer[0]); */
 /*@ assert untouched_buffer_2: !\initialized(&envelope.object.request.buffer[2]); */
 /*@ assert untouched_buffer_3: !\initialized(&envelope.object.request.buffer[3]); */
 /*@ assert left_preserved: envelope.left==marker; */
 /*@ assert right_preserved: envelope.right==marker; */
}
