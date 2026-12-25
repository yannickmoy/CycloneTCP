#include "coap/coap_client.c"
#include <__fc_builtin.h>
#include <stdint.h>
error_t proofCallbackA(CoapClientContext *context,TlsContext *tlsContext);
error_t proofCallbackB(CoapClientContext *context,TlsContext *tlsContext);
void proofEvaGeneratedEntry(void) {
 CoapClientContext context;
 uint16_t saved=Frama_C_interval(0,65535);context.mid=saved;
 CoapClientDtlsInitCallback callback=Frama_C_interval(0,1)?proofCallbackA:proofCallbackB;
 error_t error=coapClientRegisterDtlsInitCallback(NULL,callback);
 /*@ assert null_context_rejected: error == ERROR_INVALID_PARAMETER; */
 error=coapClientRegisterDtlsInitCallback(&context+1,NULL);
 /*@ assert one_past_null_callback: error == ERROR_INVALID_PARAMETER; */
 error=coapClientRegisterDtlsInitCallback(&context,NULL);
 /*@ assert null_callback_rejected: error == ERROR_INVALID_PARAMETER; */
 /*@ assert rejected_storage_unwritten: !\initialized(&context.dtlsInitCallback); */
 error=coapClientRegisterDtlsInitCallback(&context,callback);
 /*@ assert callback_stored: error == NO_ERROR && context.dtlsInitCallback == callback; */
 /*@ assert callback_initialized: \initialized(&context.dtlsInitCallback); */
 error=coapClientRegisterDtlsInitCallback(&context,proofCallbackB);
 /*@ assert replacement_stored: error == NO_ERROR && context.dtlsInitCallback == proofCallbackB; */
 /*@ assert marker_preserved: context.mid == saved; */
 /*@ assert buffer_unwritten: !\initialized(&context.response.buffer[0]); */
 /*@ assert mutex_unwritten: !\initialized(&context.mutex); */
 /*@ assert network_pointer_unwritten: !\initialized(&context.netContext); */
}
