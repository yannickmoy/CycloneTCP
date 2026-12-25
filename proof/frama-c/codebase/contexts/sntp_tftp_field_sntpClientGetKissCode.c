#include "sntp/sntp_client.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
_Static_assert(sizeof(systime_t)==4 && (systime_t)-1>0,"Reviewed timeout layout");
void proofEvaGeneratedEntry(void) {
 SntpClientContext context;uint32_t value=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 uint32_t result=sntpClientGetKissCode(NULL);
 /*@ assert null_zero: result==0; */
 context.kissCode=value;result=sntpClientGetKissCode(&context);
 /*@ assert exact_value: result==value; */
 /*@ assert preserved: context.kissCode==value; */
 context.kissCode=0;result=sntpClientGetKissCode(&context);
 /*@ assert zero: result==0; */
 context.kissCode=UINT32_MAX;result=sntpClientGetKissCode(&context);
 /*@ assert maximum: result==UINT32_MAX; */
 /*@ assert timeout_unwritten: !\initialized(&context.timeout); */
 /*@ assert socket_unwritten: !\initialized(&context.socket); */
 /*@ assert message_unwritten: !\initialized(&context.message[0]); */
}
