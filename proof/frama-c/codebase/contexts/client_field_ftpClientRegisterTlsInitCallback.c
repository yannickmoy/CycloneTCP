#include "ftp/ftp_client.c"
#include <__fc_builtin.h>
#include <stdint.h>
_Static_assert(sizeof(systime_t)==4 && (systime_t)-1>0 && sizeof(uint_t)==4 && (uint_t)-1>0,"Reviewed unsigned scalar layout");
extern error_t proofCallbackA(FtpClientContext *,TlsContext *);
extern error_t proofCallbackB(FtpClientContext *,TlsContext *);
void proofEvaGeneratedEntry(void) {
 FtpClientContext context;
 systime_t marker=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);context.timestamp=marker;
 FtpClientTlsInitCallback callback=Frama_C_interval(0,1) ? proofCallbackA : proofCallbackB;
 error_t error=ftpClientRegisterTlsInitCallback(NULL,callback);
 /*@ assert null_context_rejected: error==ERROR_INVALID_PARAMETER; */
 error=ftpClientRegisterTlsInitCallback(&context,NULL);
 /*@ assert null_callback_rejected: error==ERROR_INVALID_PARAMETER; */
 /*@ assert callback_unwritten: !\initialized(&context.tlsInitCallback); */
 error=ftpClientRegisterTlsInitCallback(&context+1,NULL);
 /*@ assert one_past_null_callback: error==ERROR_INVALID_PARAMETER; */
 error=ftpClientRegisterTlsInitCallback(&context,callback);
 /*@ assert callback_stored: error==NO_ERROR && context.tlsInitCallback==callback; */
 /*@ assert callback_initialized: \initialized(&context.tlsInitCallback); */
 error=ftpClientRegisterTlsInitCallback(&context,proofCallbackB);
 /*@ assert callback_replaced: error==NO_ERROR && context.tlsInitCallback==proofCallbackB; */
 /*@ assert timeout_unwritten: !\initialized(&context.timeout); */
 /*@ assert timestamp_preserved: context.timestamp==marker; */
 /*@ assert buffer_unwritten: !\initialized(&context.buffer[0]); */
 /*@ assert network_pointer_unwritten: !\initialized(&context.netContext); */
}
