#include "igmp/igmp_host_misc.c"
#include <__fc_builtin.h>
#include <limits.h>
#if IPV4_MULTICAST_FILTER_SIZE != 4
#error This proof context enumerates the configured capacity
#endif
void proofEvaGeneratedEntry(void) {
 unsigned int mode=Frama_C_unsigned_long_long_interval(0,UINT_MAX);
 unsigned int choice=Frama_C_interval(0,4);
 switch(choice) {
 case 0: {

 IgmpHostContext context;
 context.groups[0].state=Frama_C_unsigned_long_long_interval(0,UINT_MAX);
 context.groups[0].filterMode=Frama_C_unsigned_long_long_interval(0,UINT_MAX);
 context.groups[0].filter.numSources=Frama_C_unsigned_long_long_interval(0,UINT_MAX);
 context.groups[1].state=Frama_C_unsigned_long_long_interval(0,UINT_MAX);
 context.groups[1].filterMode=Frama_C_unsigned_long_long_interval(0,UINT_MAX);
 context.groups[1].filter.numSources=Frama_C_unsigned_long_long_interval(0,UINT_MAX);
 context.groups[2].state=Frama_C_unsigned_long_long_interval(0,UINT_MAX);
 context.groups[2].filterMode=Frama_C_unsigned_long_long_interval(0,UINT_MAX);
 context.groups[2].filter.numSources=Frama_C_unsigned_long_long_interval(0,UINT_MAX);
 context.groups[3].state=Frama_C_unsigned_long_long_interval(0,UINT_MAX);
 context.groups[3].filterMode=Frama_C_unsigned_long_long_interval(0,UINT_MAX);
 context.groups[3].filter.numSources=Frama_C_unsigned_long_long_interval(0,UINT_MAX);
 igmpHostChangeCompatibilityMode(&context, mode);
 /*@ assert arbitrary_mode: context.compatibilityMode == mode; */
 /*@ assert arbitrary_timers: context.generalQueryTimer.running == FALSE && context.stateChangeReportTimer.running == FALSE; */
 break;
 }
 case 1: {
 IgmpHostContext special;
 special.groups[0].state=IGMP_HOST_GROUP_STATE_NON_MEMBER;
 special.groups[1].state=IGMP_HOST_GROUP_STATE_NON_MEMBER;
 special.groups[2].state=IGMP_HOST_GROUP_STATE_NON_MEMBER;
 special.groups[3].state=IGMP_HOST_GROUP_STATE_NON_MEMBER;
 igmpHostChangeCompatibilityMode(&special, mode);
 /*@ assert inactive_counter_unwritten: !\initialized(&special.groups[0].retransmitCount); */
 /*@ assert inactive_timer_unwritten: !\initialized(&special.groups[0].timer.running); */
 /*@ assert inactive_mode_unwritten: !\initialized(&special.groups[0].filterMode); */
 break;
 }
 case 2: {
 IgmpHostContext special;
 special.groups[0].state=IGMP_HOST_GROUP_STATE_NON_MEMBER;
 special.groups[1].state=IGMP_HOST_GROUP_STATE_NON_MEMBER;
 special.groups[2].state=IGMP_HOST_GROUP_STATE_NON_MEMBER;
 special.groups[3].state=IGMP_HOST_GROUP_STATE_NON_MEMBER;

 special.groups[3].state=1; special.groups[3].filterMode=IP_FILTER_MODE_EXCLUDE;
 igmpHostChangeCompatibilityMode(&special, mode);
 /*@ assert last_idle: special.groups[3].state == IGMP_HOST_GROUP_STATE_IDLE_MEMBER; */
 /*@ assert counter_zero: special.groups[3].retransmitCount == 0; */
 /*@ assert last_timer_stopped: special.groups[3].timer.running == FALSE; */
 /*@ assert pending_lists_empty: special.groups[3].allow.numSources == 0 && special.groups[3].block.numSources == 0 && special.groups[3].queriedSources.numSources == 0; */
 /*@ assert exclude_count_unwritten: !\initialized(&special.groups[3].filter.numSources); */
 break;
 }
 case 3: {
 IgmpHostContext special;
 special.groups[0].state=IGMP_HOST_GROUP_STATE_NON_MEMBER;
 special.groups[1].state=IGMP_HOST_GROUP_STATE_NON_MEMBER;
 special.groups[2].state=IGMP_HOST_GROUP_STATE_NON_MEMBER;
 special.groups[3].state=IGMP_HOST_GROUP_STATE_NON_MEMBER;

 special.groups[3].state=1; special.groups[3].filterMode=IP_FILTER_MODE_EXCLUDE;

 special.groups[3].filterMode=IP_FILTER_MODE_INCLUDE; special.groups[3].filter.numSources=1;
 igmpHostChangeCompatibilityMode(&special, mode);
 /*@ assert nonempty_kept: special.groups[3].state == IGMP_HOST_GROUP_STATE_IDLE_MEMBER; */
 break;
 }
 case 4: {
 IgmpHostContext special;
 special.groups[0].state=IGMP_HOST_GROUP_STATE_NON_MEMBER;
 special.groups[1].state=IGMP_HOST_GROUP_STATE_NON_MEMBER;
 special.groups[2].state=IGMP_HOST_GROUP_STATE_NON_MEMBER;
 special.groups[3].state=IGMP_HOST_GROUP_STATE_NON_MEMBER;

 special.groups[3].state=1; special.groups[3].filterMode=IP_FILTER_MODE_EXCLUDE;

 special.groups[3].filterMode=IP_FILTER_MODE_INCLUDE; special.groups[3].filter.numSources=1;

 special.groups[3].filter.numSources=0;
 special.groups[0].state=Frama_C_unsigned_long_long_interval(1,UINT_MAX); special.groups[0].filterMode=IP_FILTER_MODE_INCLUDE; special.groups[0].filter.numSources=0;
 igmpHostChangeCompatibilityMode(&special, mode);
 /*@ assert first_deleted: special.groups[0].state == IGMP_HOST_GROUP_STATE_NON_MEMBER; */
 /*@ assert last_deleted: special.groups[3].state == IGMP_HOST_GROUP_STATE_NON_MEMBER; */
 /*@ assert addresses_unwritten: !\initialized(&special.groups[0].addr) && !\initialized(&special.groups[3].addr); */
 /*@ assert timer_time_unwritten: !\initialized(&special.generalQueryTimer.startTime); */
 /*@ assert source_array_unwritten: !\initialized(&special.groups[0].allow.sources[0]); */
 break;
 }
 }
}
