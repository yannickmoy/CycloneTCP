#include "proof/frama-c/models/snmp_boot_clock.h"
#include "dhcp/dhcp_client_misc.c"
#include <__fc_builtin.h>
#include <stdint.h>
#if !defined(FRAMAC_SNMP_BOOT_CLOCK)
#error Requires actual no-RTOS clock
#endif
_Static_assert(sizeof(systime_t)==4 && (systime_t)-1>0 && sizeof(uint16_t)==2 && sizeof(uint_t)==4 && (uint_t)-1>0,"Reviewed uint32 clock/count and uint16 result");
void proofEvaGeneratedEntry(void) {
 DhcpClientContext context;
 systime_t stamp=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 context.configStartTime=stamp;systemTicks=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 uint16_t value=dhcpClientComputeElapsedTime(&context);
 /*@ assert stamp_frame: context.configStartTime==stamp; */
 /*@ assert unused_unread: !\initialized(&context.state); */
 systemTicks=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 value=dhcpClientComputeElapsedTime(&context);
 /*@ assert repeat_frame: context.configStartTime==stamp; */
}
