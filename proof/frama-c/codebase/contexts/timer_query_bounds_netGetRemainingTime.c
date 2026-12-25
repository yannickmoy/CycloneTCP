#include "proof/frama-c/models/snmp_boot_clock.h"
#include "core/net_misc.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
#if !defined(FRAMAC_SNMP_BOOT_CLOCK)
#error This review requires the pinned default no-RTOS clock body
#endif
_Static_assert(sizeof(systime_t)==4 && sizeof(bool_t)==4,"Reviewed uint32 time and signed bool representation");
void proofEvaGeneratedEntry(void) {
 NetTimer timer,stopped;
 timer.running=Frama_C_interval(INT_MIN,INT_MAX);timer.startTime=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);timer.interval=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);systemTicks=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 systime_t result=netGetRemainingTime(&timer);
 /*@ assert stopped_result: timer.running==0 ==> result==0; */
 /*@ assert bounded: timer.running!=0 ==> result<=timer.interval; */
 stopped.running=FALSE;result=netGetRemainingTime(&stopped);
 /*@ assert unwritten_stopped: result==0; */
 /*@ assert start_unread: !\initialized(&stopped.startTime); */
 /*@ assert interval_unread: !\initialized(&stopped.interval); */
 const NetTimer fixed={.running=FALSE};result=netGetRemainingTime((NetTimer *)&fixed);
 /*@ assert readonly_stopped: result==0 && fixed.running==FALSE; */
 timer.running=-1;timer.startTime=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);timer.interval=0;result=netGetRemainingTime(&timer);
 /*@ assert active_zero: result==0; */
}
