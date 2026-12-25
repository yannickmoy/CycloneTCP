#include "coap/coap_client_request.c"
#include <__fc_builtin.h>
#include <stdint.h>
_Static_assert(sizeof(CoapRequestState)==4 && (CoapRequestState)-1>0 && COAP_CLIENT_NSTART>=1,"Reviewed request state layout");
extern error_t proofRequestCallback(CoapClientContext *, CoapClientRequest *, CoapRequestStatus, void *);
void proofEvaGeneratedEntry(void) {
 CoapClientContext context; CoapClientRequest request;
 request.context=&context;
 CoapRequestState state=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 request.state=state;
 request.callback=Frama_C_interval(0,1) ? proofRequestCallback : NULL;
 uint16_t mid=Frama_C_interval(0,65535);context.mid=mid;
 CoapMessage *message=coapClientGetRequestMessage(&request);
 /*@ assert exact_choice: message == ((state == COAP_REQ_STATE_INIT || state == COAP_REQ_STATE_OBSERVE || state == COAP_REQ_STATE_DONE || state == COAP_REQ_STATE_RESET || state == COAP_REQ_STATE_TIMEOUT || state == COAP_REQ_STATE_CANCELED) ? &request.message : (CoapMessage *)\null); */
 /*@ assert exact_state: request.state == ((state == COAP_REQ_STATE_INIT || state == COAP_REQ_STATE_OBSERVE || state == COAP_REQ_STATE_DONE || state == COAP_REQ_STATE_RESET || state == COAP_REQ_STATE_TIMEOUT || state == COAP_REQ_STATE_CANCELED) ? COAP_REQ_STATE_INIT : state); */
 /*@ assert message_readable: message==\null || \valid_read(message); */
 /*@ assert parent_pointer_preserved: request.context==&context; */
 /*@ assert message_buffer_unwritten: !\initialized(&request.message.buffer[0]); */
 /*@ assert message_length_unwritten: !\initialized(&request.message.length); */
 /*@ assert param_unwritten: !\initialized(&request.param); */
 /*@ assert timeout_unwritten: !\initialized(&request.timeout); */
 /*@ assert mid_preserved: context.mid==mid; */
 /*@ assert mutex_unwritten: !\initialized(&context.mutex); */
 /*@ assert response_unwritten: !\initialized(&context.response.buffer[0]); */
 context.request[0].context=&context; context.request[0].state=COAP_REQ_STATE_TRANSMIT;
 message=coapClientGetRequestMessage(&context.request[0]);
 /*@ assert busy_returns_null: message==\null; */
 /*@ assert busy_callback_unwritten: !\initialized(&context.request[0].callback); */
 context.request[0].callback=proofRequestCallback;
 context.request[0].state=COAP_REQ_STATE_CANCELED;
 message=coapClientGetRequestMessage(&context.request[0]);
 /*@ assert embedded_message: message==&context.request[0].message; */
 /*@ assert embedded_reset: context.request[0].state==COAP_REQ_STATE_INIT; */
 /*@ assert embedded_parent: context.request[0].context==&context; */
 /*@ assert embedded_param_unwritten: !\initialized(&context.request[0].param); */
 /*@ assert embedded_message_unwritten: !\initialized(&context.request[0].message.length); */
}
