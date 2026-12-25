#include "proof/frama-c/models/snmp_boot_clock.h"
#include "dhcpv6/dhcpv6_client_misc.c"
#include <__fc_builtin.h>
#include <stdint.h>
#if !defined(FRAMAC_SNMP_BOOT_CLOCK)
#error Requires actual no-RTOS clock
#endif
_Static_assert(sizeof(systime_t)==4 && (systime_t)-1>0 && sizeof(uint16_t)==2 && sizeof(uint_t)==4 && (uint_t)-1>0,"Reviewed uint32 clock/count and uint16 result");
void proofEvaGeneratedEntry(void) {
 Dhcpv6ClientContext context;
 context.retransmitCount=0;
 uint16_t first=dhcpv6ClientComputeElapsedTime(&context);
 /*@ assert initial_zero: first==0; */
 /*@ assert initial_stamp_unread: !\initialized(&context.exchangeStartTime); */
 /*@ assert initial_counter_frame: context.retransmitCount==0; */
 systime_t stamp=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 context.exchangeStartTime=stamp;systemTicks=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 uint_t count=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);context.retransmitCount=count;
 uint16_t value=dhcpv6ClientComputeElapsedTime(&context);
 /*@ assert stamp_frame: context.exchangeStartTime==stamp; */
 /*@ assert unused_unread: !\initialized(&context.state); */
 /*@ assert count_frame: context.retransmitCount==count; */
 /*@ assert zero_case: count==0 ==> value==0; */
 systemTicks=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 value=dhcpv6ClientComputeElapsedTime(&context);
 /*@ assert repeat_frame: context.exchangeStartTime==stamp; */
}
