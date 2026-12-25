#include "nts/nts_client.c"
#include <__fc_builtin.h>
#include <stdint.h>
_Static_assert(sizeof(systime_t)==4 && (systime_t)-1>0 && sizeof(uint_t)==4 && (uint_t)-1>0,"Reviewed unsigned scalar domains");
static uint_t callbackCalls;
static error_t cbA(NtsClientContext *context,TlsContext *tlsContext){(void)context;(void)tlsContext; callbackCalls++;return NO_ERROR;}
static error_t cbB(NtsClientContext *context,TlsContext *tlsContext){(void)context;(void)tlsContext; callbackCalls++;return ERROR_FAILURE;}
void proofEvaGeneratedEntry(void) {
 NtsClientContext context;callbackCalls=0;
 NtsClientTlsInitCallback value=Frama_C_interval(0,1)?cbA:cbB;
 error_t result=ntsClientRegisterTlsInitCallback(NULL,value);
 /*@ assert absent: result==ERROR_INVALID_PARAMETER; */
 result=ntsClientRegisterTlsInitCallback(&context,NULL);
 /*@ assert null_callback: result==NO_ERROR && context.tlsInitCallback==\null; */
 /*@ assert initialized: \initialized(&context.tlsInitCallback); */
 result=ntsClientRegisterTlsInitCallback(&context,value);
 /*@ assert exact: result==NO_ERROR && context.tlsInitCallback==value; */
 result=ntsClientRegisterTlsInitCallback(&context,cbA);
 /*@ assert replace: result==NO_ERROR && context.tlsInitCallback==cbA; */
 /*@ assert never_called: callbackCalls==0; */
 /*@ assert state_unread: !\initialized(&context.state); */
 /*@ assert timeout_unread: !\initialized(&context.timeout); */
}
