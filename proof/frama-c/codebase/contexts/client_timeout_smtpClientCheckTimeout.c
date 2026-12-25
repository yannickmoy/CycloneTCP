#include "proof/frama-c/models/snmp_boot_clock.h"
#include "smtp/smtp_client_misc.c"
#include <__fc_builtin.h>
#include <stdint.h>
#if !defined(FRAMAC_SNMP_BOOT_CLOCK) || NET_RTOS_SUPPORT != DISABLED
#error Requires actual no-RTOS timeout branch and clock
#endif
_Static_assert(sizeof(systime_t)==4 && (systime_t)-1>0,"Reviewed uint32 clock");
void proofEvaGeneratedEntry(void) {
 SmtpClientContext context;
 systime_t stamp=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 systime_t timeout=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 context.timestamp=stamp;context.timeout=timeout;systemTicks=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 error_t error=smtpClientCheckTimeout(&context);
 /*@ assert status_domain: error==ERROR_TIMEOUT || error==ERROR_WOULD_BLOCK; */
 /*@ assert input_frame: context.timestamp==stamp && context.timeout==timeout; */
 /*@ assert unused_unread: !\initialized(&context.state); */
 systemTicks=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 error=smtpClientCheckTimeout(&context);
 /*@ assert repeat_domain: error==ERROR_TIMEOUT || error==ERROR_WOULD_BLOCK; */
 /*@ assert repeat_frame: context.timestamp==stamp && context.timeout==timeout; */
}
