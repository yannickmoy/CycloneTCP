#include "proof/frama-c/models/snmp_boot_clock.h"
#include "core/tcp_misc.c"
#include <__fc_builtin.h>
#include <stdint.h>
#if !defined(FRAMAC_SNMP_BOOT_CLOCK)
#error This review requires the pinned default no-RTOS clock body
#endif
_Static_assert(sizeof(systime_t)==4,"Reviewed uint32 time representation");
void proofEvaGeneratedEntry(void) {
 struct { Socket value;uint32_t guard; } holder;
 systime_t interval=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 systemTicks=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 tcpStartPersistTimer(&holder.value);
 /*@ assert value_wndProbeCount: holder.value.wndProbeCount==0; */
 /*@ assert init_wndProbeCount: \initialized(&holder.value.wndProbeCount); */
 /*@ assert value_wndProbeInterval: holder.value.wndProbeInterval==TCP_DEFAULT_PROBE_INTERVAL; */
 /*@ assert init_wndProbeInterval: \initialized(&holder.value.wndProbeInterval); */
 /*@ assert init_persistTimer_startTime: \initialized(&holder.value.persistTimer.startTime); */
 /*@ assert value_persistTimer_interval: holder.value.persistTimer.interval==TCP_DEFAULT_PROBE_INTERVAL; */
 /*@ assert init_persistTimer_interval: \initialized(&holder.value.persistTimer.interval); */
 /*@ assert value_persistTimer_running: holder.value.persistTimer.running==TRUE; */
 /*@ assert init_persistTimer_running: \initialized(&holder.value.persistTimer.running); */
 /*@ assert guard_unwritten: !\initialized(&holder.guard); */
 /*@ assert state_unwritten: !\initialized(&holder.value.state); */
 /*@ assert timeout_unwritten: !\initialized(&holder.value.timeout); */
}
