#include "coap/coap_client_request.c"
#include <__fc_builtin.h>
#include <stdint.h>
_Static_assert(sizeof(systime_t)==4 && (systime_t)-1>0 && sizeof(CoapRequestState)==4 && (CoapRequestState)-1>0 && COAP_CLIENT_NSTART>=1,"Reviewed CoAP request profile");
void proofEvaGeneratedEntry(void) {
 CoapClientContext context; CoapClientRequest request; request.context=&context;
 uint16_t mid=Frama_C_interval(0,65535);context.mid=mid;
 CoapRequestState state=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);request.state=state;
 systime_t timeout=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);request.timeout=timeout;
 CoapMessage *message=coapClientGetResponseMessage(&request);
 /*@ assert exact_response_choice: message == ((state==COAP_REQ_STATE_INIT || state==COAP_REQ_STATE_OBSERVE || state==COAP_REQ_STATE_DONE) ? &context.response : (CoapMessage *)\null); */
 /*@ assert response_readable: message==\null || \valid_read(message); */
 /*@ assert state_preserved: request.state == state; */
 /*@ assert timeout_preserved: request.timeout == timeout; */
 request.state=COAP_REQ_STATE_INIT;
 message=coapClientGetResponseMessage(&request);
 /*@ assert init_response: message==&context.response; */
 request.state=COAP_REQ_STATE_OBSERVE;
 message=coapClientGetResponseMessage(&request);
 /*@ assert observing_response: message==&context.response; */
 request.state=COAP_REQ_STATE_DONE;
 message=coapClientGetResponseMessage(&request);
 /*@ assert done_response: message==&context.response; */
 request.state=COAP_REQ_STATE_UNUSED;
 message=coapClientGetResponseMessage(&request);
 /*@ assert unused_has_no_response: message==\null; */
 request.state=UINT32_MAX;
 message=coapClientGetResponseMessage(&request);
 /*@ assert unnamed_state_has_no_response: message==\null; */
 context.request[0].context=&context;context.request[0].state=state;
 message=coapClientGetResponseMessage(&context.request[0]);
 /*@ assert embedded_response_choice: message == ((state==COAP_REQ_STATE_INIT || state==COAP_REQ_STATE_OBSERVE || state==COAP_REQ_STATE_DONE) ? &context.response : (CoapMessage *)\null); */
 /*@ assert embedded_timeout_unwritten: !\initialized(&context.request[0].timeout); */
 /*@ assert parent_pointer_preserved: request.context==&context; */
 /*@ assert embedded_parent_pointer_preserved: context.request[0].context==&context; */
 /*@ assert mid_preserved: context.mid==mid; */
 /*@ assert mutex_unwritten: !\initialized(&context.mutex); */
 /*@ assert response_buffer_unwritten: !\initialized(&context.response.buffer[0]); */
 /*@ assert response_length_unwritten: !\initialized(&context.response.length); */
}
