#include "nts/nts_client.c"
#include <__fc_builtin.h>
#include <stdint.h>
_Static_assert(sizeof(systime_t)==4 && (systime_t)-1>0 && sizeof(uint_t)==4 && (uint_t)-1>0,"Reviewed unsigned scalar domains");
void proofEvaGeneratedEntry(void) {
 NtsClientContext context;systime_t value=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 uint_t marker=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);context.kissCode=marker;
 error_t result=ntsClientSetTimeout(NULL,value);
 /*@ assert absent: result==ERROR_INVALID_PARAMETER; */
 result=ntsClientSetTimeout(&context,value);
 /*@ assert exact: result==NO_ERROR && context.timeout==value; */
 /*@ assert initialized: \initialized(&context.timeout); */
 result=ntsClientSetTimeout(&context,0);
 /*@ assert zero: result==NO_ERROR && context.timeout==0; */
 result=ntsClientSetTimeout(&context,UINT32_MAX);
 /*@ assert maximum: result==NO_ERROR && context.timeout==UINT32_MAX; */
 /*@ assert marker: context.kissCode==marker; */
 /*@ assert unread: !\initialized(&context.state); */
 /*@ assert socket_unread: !\initialized(&context.ntpSocket); */
}
