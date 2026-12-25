#include "coap/coap_client_request.c"
#include <__fc_builtin.h>
#include <stdint.h>
_Static_assert(sizeof(systime_t)==4 && (systime_t)-1>0 && sizeof(CoapRequestState)==4 && (CoapRequestState)-1>0 && COAP_CLIENT_NSTART>=1,"Reviewed CoAP request profile");
void proofEvaGeneratedEntry(void) {
 CoapClientContext context; CoapClientRequest request; request.context=&context;
 uint16_t mid=Frama_C_interval(0,65535);context.mid=mid;
 systime_t timeout=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);request.timeout=timeout;
 coapClientDeleteRequest(NULL);
 /*@ assert null_leaves_state_unwritten: !\initialized(&request.state); */
 coapClientDeleteRequest(&request);
 /*@ assert state_cleared: request.state == COAP_REQ_STATE_UNUSED; */
 /*@ assert state_initialized: \initialized(&request.state); */
 coapClientDeleteRequest(&request);
 /*@ assert repeated_clear: request.state == COAP_REQ_STATE_UNUSED; */
 context.request[0].context=&context;
 context.request[0].state=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 coapClientDeleteRequest(&context.request[0]);
 /*@ assert embedded_state_cleared: context.request[0].state == COAP_REQ_STATE_UNUSED; */
 /*@ assert embedded_timeout_unwritten: !\initialized(&context.request[0].timeout); */
 /*@ assert timeout_preserved: request.timeout == timeout; */
 /*@ assert parent_pointer_preserved: request.context==&context; */
 /*@ assert embedded_parent_pointer_preserved: context.request[0].context==&context; */
 /*@ assert mid_preserved: context.mid==mid; */
 /*@ assert mutex_unwritten: !\initialized(&context.mutex); */
 /*@ assert response_buffer_unwritten: !\initialized(&context.response.buffer[0]); */
 /*@ assert response_length_unwritten: !\initialized(&context.response.length); */
}
