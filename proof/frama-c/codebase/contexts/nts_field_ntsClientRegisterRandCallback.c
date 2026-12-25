#include "nts/nts_client.c"
#include <__fc_builtin.h>
#include <stdint.h>
_Static_assert(sizeof(systime_t)==4 && (systime_t)-1>0 && sizeof(uint_t)==4 && (uint_t)-1>0,"Reviewed unsigned scalar domains");
static uint_t callbackCalls;
static error_t cbA(uint8_t *data,size_t length){(void)data;(void)length; callbackCalls++;return NO_ERROR;}
static error_t cbB(uint8_t *data,size_t length){(void)data;(void)length; callbackCalls++;return ERROR_FAILURE;}
void proofEvaGeneratedEntry(void) {
 NtsClientContext context;callbackCalls=0;
 NtsClientRandCallback value=Frama_C_interval(0,1)?cbA:cbB;
 error_t result=ntsClientRegisterRandCallback(NULL,value);
 /*@ assert absent: result==ERROR_INVALID_PARAMETER; */
 result=ntsClientRegisterRandCallback(&context,NULL);
 /*@ assert null_callback: result==NO_ERROR && context.randCallback==\null; */
 /*@ assert initialized: \initialized(&context.randCallback); */
 result=ntsClientRegisterRandCallback(&context,value);
 /*@ assert exact: result==NO_ERROR && context.randCallback==value; */
 result=ntsClientRegisterRandCallback(&context,cbA);
 /*@ assert replace: result==NO_ERROR && context.randCallback==cbA; */
 /*@ assert never_called: callbackCalls==0; */
 /*@ assert state_unread: !\initialized(&context.state); */
 /*@ assert timeout_unread: !\initialized(&context.timeout); */
}
