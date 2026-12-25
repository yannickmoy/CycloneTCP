#include "sntp/sntp_client.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
_Static_assert(sizeof(systime_t)==4 && (systime_t)-1>0,"Reviewed timeout layout");
void proofEvaGeneratedEntry(void) {
 SntpClientContext context;systime_t value=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 uint32_t marker=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);context.kissCode=marker;
 error_t result=sntpClientSetTimeout(NULL,value);
 /*@ assert null_error: result==ERROR_INVALID_PARAMETER; */
 result=sntpClientSetTimeout(&context,value);
 /*@ assert exact_value: result==NO_ERROR && context.timeout==value; */
 /*@ assert initialized: \initialized(&context.timeout); */
 result=sntpClientSetTimeout(&context,0);
 /*@ assert zero: result==NO_ERROR && context.timeout==0; */
 result=sntpClientSetTimeout(&context,UINT32_MAX);
 /*@ assert maximum: result==NO_ERROR && context.timeout==UINT32_MAX; */
 /*@ assert marker: context.kissCode==marker; */
 /*@ assert socket_unwritten: !\initialized(&context.socket); */
 /*@ assert version_unwritten: !\initialized(&context.version); */
 /*@ assert message_unwritten: !\initialized(&context.message[0]); */
}
