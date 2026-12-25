#include "smtp/smtp_client.c"
#include <__fc_builtin.h>
#include <stdint.h>
_Static_assert(sizeof(systime_t)==4 && (systime_t)-1>0,"Reviewed timeout domain");
extern error_t proofCallbackA(SmtpClientContext *,TlsContext *);
extern error_t proofCallbackB(SmtpClientContext *,TlsContext *);
void proofEvaGeneratedEntry(void) {
 SmtpClientContext obj;
 systime_t marker=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);obj.timeout=marker;
 SmtpClientTlsInitCallback callback=Frama_C_interval(0,1)?proofCallbackA:proofCallbackB;
 error_t e=smtpClientRegisterTlsInitCallback(NULL,NULL);
 /*@ assert both_null: e==ERROR_INVALID_PARAMETER; */
 e=smtpClientRegisterTlsInitCallback(NULL,callback);
 /*@ assert null_object: e==ERROR_INVALID_PARAMETER; */
 e=smtpClientRegisterTlsInitCallback(&obj,NULL);
 /*@ assert null_callback: e==ERROR_INVALID_PARAMETER; */
 /*@ assert destination_unwritten: !\initialized(&obj.tlsInitCallback); */
 e=smtpClientRegisterTlsInitCallback(&obj+1,NULL);
 /*@ assert one_past_null_callback: e==ERROR_INVALID_PARAMETER; */
 e=smtpClientRegisterTlsInitCallback(&obj,callback);
 /*@ assert exact_store: e==NO_ERROR && obj.tlsInitCallback==callback; */
 /*@ assert destination_initialized: \initialized(&obj.tlsInitCallback); */
 e=smtpClientRegisterTlsInitCallback(&obj,proofCallbackB);
 /*@ assert replacement: e==NO_ERROR && obj.tlsInitCallback==proofCallbackB; */
 e=smtpClientRegisterTlsInitCallback(&obj,NULL);
 /*@ assert rejected_preserves: e==ERROR_INVALID_PARAMETER && obj.tlsInitCallback==proofCallbackB; */
 /*@ assert timeout_preserved: obj.timeout==marker; */
 /*@ assert socket_unwritten: !\initialized(&obj.socket); */
}
