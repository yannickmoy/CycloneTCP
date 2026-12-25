#include "http/http_client.c"
#include <__fc_builtin.h>
#include <stdint.h>
_Static_assert(sizeof(systime_t)==4 && (systime_t)-1>0 && sizeof(uint_t)==4 && (uint_t)-1>0,"Reviewed unsigned scalar layout");
extern error_t proofCallbackA(HttpClientContext *,TlsContext *,void *);
extern error_t proofCallbackB(HttpClientContext *,TlsContext *,void *);
void proofEvaGeneratedEntry(void) {
 HttpClientContext context;
 systime_t marker=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);context.timestamp=marker;
 HttpClientTlsInitCallback callback=Frama_C_interval(0,1) ? proofCallbackA : proofCallbackB;
 error_t error=httpClientRegisterTlsInitCallback(NULL,callback,NULL);
 /*@ assert null_context_rejected: error==ERROR_INVALID_PARAMETER; */
 error=httpClientRegisterTlsInitCallback(&context,NULL,NULL);
 /*@ assert null_callback_stored: error==NO_ERROR && context.tlsInitCallback==\null && context.tlsInitParam==\null; */
 error=httpClientRegisterTlsInitCallback(&context,callback,NULL);
 /*@ assert callback_stored: error==NO_ERROR && context.tlsInitCallback==callback; */
 /*@ assert callback_initialized: \initialized(&context.tlsInitCallback); */
 error=httpClientRegisterTlsInitCallback(&context,proofCallbackB,NULL);
 /*@ assert callback_replaced: error==NO_ERROR && context.tlsInitCallback==proofCallbackB; */
 int payload;void *param=Frama_C_interval(0,1) ? (void *)&payload : (void *)(&payload+1);
 error=httpClientRegisterTlsInitCallback(&context,callback,param);
 /*@ assert opaque_pointer_stored: error==NO_ERROR && context.tlsInitParam==param; */
 /*@ assert param_initialized: \initialized(&context.tlsInitParam); */
 /*@ assert payload_unwritten: !\initialized(&payload); */
 error=httpClientRegisterTlsInitCallback(&context,callback,&context.timeout);
 /*@ assert self_pointer_stored: error==NO_ERROR && context.tlsInitParam==&context.timeout; */
 /*@ assert timeout_unwritten: !\initialized(&context.timeout); */
 /*@ assert timestamp_preserved: context.timestamp==marker; */
 /*@ assert buffer_unwritten: !\initialized(&context.buffer[0]); */
 /*@ assert network_pointer_unwritten: !\initialized(&context.netContext); */
}
