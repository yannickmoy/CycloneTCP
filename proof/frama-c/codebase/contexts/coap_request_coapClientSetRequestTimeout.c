#include "coap/coap_client_request.c"
#include <__fc_builtin.h>
#include <stdint.h>
_Static_assert(sizeof(systime_t)==4 && (systime_t)-1>0 && sizeof(CoapRequestState)==4 && (CoapRequestState)-1>0 && COAP_CLIENT_NSTART>=1,"Reviewed CoAP request profile");
void proofEvaGeneratedEntry(void) {
 CoapClientContext context; CoapClientRequest request; request.context=&context;
 uint16_t mid=Frama_C_interval(0,65535);context.mid=mid;
 uint32_t value=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 CoapRequestState state=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);request.state=state;
 error_t error=coapClientSetRequestTimeout(NULL,value);
 /*@ assert null_rejected: error == ERROR_INVALID_PARAMETER; */
 /*@ assert timeout_unwritten: !\initialized(&request.timeout); */
 error=coapClientSetRequestTimeout(&request,value);
 /*@ assert arbitrary_timeout_stored: error == NO_ERROR && request.timeout == value; */
 /*@ assert timeout_initialized: \initialized(&request.timeout); */
 error=coapClientSetRequestTimeout(&request,0);
 /*@ assert zero_stored: error == NO_ERROR && request.timeout == 0; */
 error=coapClientSetRequestTimeout(&request,UINT32_MAX);
 /*@ assert maximum_stored: error == NO_ERROR && request.timeout == UINT32_MAX; */
 context.request[0].context=&context;
 error=coapClientSetRequestTimeout(&context.request[0],value);
 /*@ assert embedded_timeout_stored: error == NO_ERROR && context.request[0].timeout == value; */
 /*@ assert embedded_state_unwritten: !\initialized(&context.request[0].state); */
 /*@ assert state_preserved: request.state == state; */
 /*@ assert parent_pointer_preserved: request.context==&context; */
 /*@ assert embedded_parent_pointer_preserved: context.request[0].context==&context; */
 /*@ assert mid_preserved: context.mid==mid; */
 /*@ assert mutex_unwritten: !\initialized(&context.mutex); */
 /*@ assert response_buffer_unwritten: !\initialized(&context.response.buffer[0]); */
 /*@ assert response_length_unwritten: !\initialized(&context.response.length); */
}
