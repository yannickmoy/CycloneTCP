#include "proof/frama-c/models/snmp_boot_clock.h"
#include "core/net_misc.c"
#include <__fc_builtin.h>
#include <stdint.h>
#if !defined(FRAMAC_SNMP_BOOT_CLOCK)
#error This review requires the pinned default no-RTOS clock body
#endif
_Static_assert(sizeof(systime_t)==4,"Reviewed uint32 time representation");
void proofEvaGeneratedEntry(void) {
 struct { NetTimer value;uint32_t guard; } holder;
 systime_t interval=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 systemTicks=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 netStartTimer(&holder.value,interval);
 /*@ assert init_startTime: \initialized(&holder.value.startTime); */
 /*@ assert value_interval: holder.value.interval==interval; */
 /*@ assert init_interval: \initialized(&holder.value.interval); */
 /*@ assert value_running: holder.value.running==TRUE; */
 /*@ assert init_running: \initialized(&holder.value.running); */
 /*@ assert guard_unwritten: !\initialized(&holder.guard); */
}
