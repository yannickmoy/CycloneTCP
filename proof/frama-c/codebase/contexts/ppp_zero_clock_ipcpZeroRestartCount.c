#include "proof/frama-c/models/snmp_boot_clock.h"
#include "ppp/ipcp.c"
#include <__fc_builtin.h>
#include <stdint.h>
#if !defined(FRAMAC_SNMP_BOOT_CLOCK) || PPP_TRACE_LEVEL >= 4
#error Requires ordinary below-INFO tracing and pinned clock
#endif
_Static_assert(sizeof(systime_t)==4 && (systime_t)-1>0 && sizeof(uint_t)==4 && TRACE_LEVEL_INFO==4,"Reviewed uint32 clock/counters and INFO threshold");
void proofEvaGeneratedEntry(void) {
 PppContext context;
 systemTicks=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 ipcpZeroRestartCount(&context);
 /*@ assert zero_counter: context.ipcpFsm.restartCounter==0; */
 /*@ assert counter_initialized: \initialized(&context.ipcpFsm.restartCounter); */
 /*@ assert timestamp_initialized: \initialized(&context.ipcpFsm.timestamp); */
 /*@ assert state_unwritten: !\initialized(&context.ipcpFsm.state); */
 /*@ assert identifier_unwritten: !\initialized(&context.ipcpFsm.identifier); */
 /*@ assert failure_unwritten: !\initialized(&context.ipcpFsm.failureCounter); */
 /*@ assert other_counters_unwritten: !\initialized(&context.lcpFsm.restartCounter) && !\initialized(&context.ipv6cpFsm.restartCounter); */
 uint_t marker=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 context.ipcpFsm.state=marker;context.ipcpFsm.failureCounter=marker;context.ipcpFsm.restartCounter=marker;
 systemTicks=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 ipcpZeroRestartCount(&context);
 /*@ assert repeat_zero: context.ipcpFsm.restartCounter==0; */
 /*@ assert repeat_timestamp: \initialized(&context.ipcpFsm.timestamp); */
 /*@ assert marker_frames: context.ipcpFsm.state==marker && context.ipcpFsm.failureCounter==marker; */
}
