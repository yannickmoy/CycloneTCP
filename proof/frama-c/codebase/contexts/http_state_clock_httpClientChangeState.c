#include "proof/frama-c/models/snmp_boot_clock.h"
#include "http/http_client_misc.c"
#include <__fc_builtin.h>
#include <stdint.h>
#if !defined(FRAMAC_SNMP_BOOT_CLOCK)
#error This review requires the pinned default no-RTOS clock body
#endif
_Static_assert(sizeof(HttpClientState)==4 && sizeof(systime_t)==4,"Reviewed uint32 state/time representation");
void proofEvaGeneratedEntry(void) {
 HttpClientContext context;
 HttpClientState value=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 systemTicks=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 httpClientChangeState(&context,value);
 /*@ assert state_exact: context.state==value; */
 /*@ assert state_initialized: \initialized(&context.state); */
 /*@ assert timestamp_initialized: \initialized(&context.timestamp); */
 /*@ assert other_state_unread: !\initialized(&context.requestState); */
 /*@ assert timeout_unread: !\initialized(&context.timeout); */
 systemTicks=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 httpClientChangeState(&context,value);
 /*@ assert repeat_state: context.state==value; */
 /*@ assert repeat_timestamp: \initialized(&context.timestamp); */
}
