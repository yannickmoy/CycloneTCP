#include "nts/nts_client.c"
#include <__fc_builtin.h>
#include <stdint.h>
_Static_assert(sizeof(systime_t)==4 && (systime_t)-1>0 && sizeof(uint_t)==4 && (uint_t)-1>0,"Reviewed unsigned scalar domains");
void proofEvaGeneratedEntry(void) {
 NtsClientContext context;uint_t value=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 uint_t result=ntsClientGetKissCode(NULL);
 /*@ assert absent: result==0; */
 context.kissCode=value;result=ntsClientGetKissCode(&context);
 /*@ assert exact: result==value; */
 /*@ assert preserved: context.kissCode==value; */
 context.kissCode=0;result=ntsClientGetKissCode(&context);
 /*@ assert zero: result==0; */
 context.kissCode=UINT32_MAX;result=ntsClientGetKissCode(&context);
 /*@ assert maximum: result==UINT32_MAX; */
 /*@ assert unread: !\initialized(&context.state); */
 /*@ assert timeout_unread: !\initialized(&context.timeout); */
 /*@ assert socket_unread: !\initialized(&context.ntpSocket); */
}
