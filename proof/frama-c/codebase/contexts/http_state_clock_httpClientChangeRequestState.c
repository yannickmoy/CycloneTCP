#include "proof/frama-c/models/snmp_boot_clock.h"
#include "http/http_client_misc.c"
#include <__fc_builtin.h>
#include <stdint.h>
#if !defined(FRAMAC_SNMP_BOOT_CLOCK)
#error This review requires the pinned default no-RTOS clock body
#endif
_Static_assert(sizeof(HttpRequestState)==4 && sizeof(systime_t)==4,"Reviewed uint32 state/time representation");
void proofEvaGeneratedEntry(void) {
 HttpClientContext context;
 HttpRequestState value=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 systemTicks=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 httpClientChangeRequestState(&context,value);
 /*@ assert state_exact: context.requestState==value; */
 /*@ assert state_initialized: \initialized(&context.requestState); */
 /*@ assert timestamp_initialized: \initialized(&context.timestamp); */
 /*@ assert other_state_unread: !\initialized(&context.state); */
 /*@ assert timeout_unread: !\initialized(&context.timeout); */
 systemTicks=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 httpClientChangeRequestState(&context,value);
 /*@ assert repeat_state: context.requestState==value; */
 /*@ assert repeat_timestamp: \initialized(&context.timestamp); */
}
