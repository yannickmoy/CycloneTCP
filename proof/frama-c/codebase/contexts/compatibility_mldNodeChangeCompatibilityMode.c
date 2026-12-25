#include "mld/mld_node_misc.c"
#include <__fc_builtin.h>
#include <limits.h>
#if IPV6_MULTICAST_FILTER_SIZE != 8
#error This proof context enumerates the configured capacity
#endif
void proofEvaGeneratedEntry(void) {
 unsigned int mode=Frama_C_unsigned_long_long_interval(0,UINT_MAX);
 unsigned int choice=Frama_C_interval(0,4);
 switch(choice) {
 case 0: {

 MldNodeContext context;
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
 context.groups[4].state=Frama_C_unsigned_long_long_interval(0,UINT_MAX);
 context.groups[4].filterMode=Frama_C_unsigned_long_long_interval(0,UINT_MAX);
 context.groups[4].filter.numSources=Frama_C_unsigned_long_long_interval(0,UINT_MAX);
 context.groups[5].state=Frama_C_unsigned_long_long_interval(0,UINT_MAX);
 context.groups[5].filterMode=Frama_C_unsigned_long_long_interval(0,UINT_MAX);
 context.groups[5].filter.numSources=Frama_C_unsigned_long_long_interval(0,UINT_MAX);
 context.groups[6].state=Frama_C_unsigned_long_long_interval(0,UINT_MAX);
 context.groups[6].filterMode=Frama_C_unsigned_long_long_interval(0,UINT_MAX);
 context.groups[6].filter.numSources=Frama_C_unsigned_long_long_interval(0,UINT_MAX);
 context.groups[7].state=Frama_C_unsigned_long_long_interval(0,UINT_MAX);
 context.groups[7].filterMode=Frama_C_unsigned_long_long_interval(0,UINT_MAX);
 context.groups[7].filter.numSources=Frama_C_unsigned_long_long_interval(0,UINT_MAX);
 mldNodeChangeCompatibilityMode(&context, mode);
 /*@ assert arbitrary_mode: context.compatibilityMode == mode; */
 /*@ assert arbitrary_timers: context.generalQueryTimer.running == FALSE && context.stateChangeReportTimer.running == FALSE; */
 break;
 }
 case 1: {
 MldNodeContext special;
 special.groups[0].state=MLD_NODE_GROUP_STATE_NON_LISTENER;
 special.groups[1].state=MLD_NODE_GROUP_STATE_NON_LISTENER;
 special.groups[2].state=MLD_NODE_GROUP_STATE_NON_LISTENER;
 special.groups[3].state=MLD_NODE_GROUP_STATE_NON_LISTENER;
 special.groups[4].state=MLD_NODE_GROUP_STATE_NON_LISTENER;
 special.groups[5].state=MLD_NODE_GROUP_STATE_NON_LISTENER;
 special.groups[6].state=MLD_NODE_GROUP_STATE_NON_LISTENER;
 special.groups[7].state=MLD_NODE_GROUP_STATE_NON_LISTENER;
 mldNodeChangeCompatibilityMode(&special, mode);
 /*@ assert inactive_counter_unwritten: !\initialized(&special.groups[0].retransmitCount); */
 /*@ assert inactive_timer_unwritten: !\initialized(&special.groups[0].timer.running); */
 /*@ assert inactive_mode_unwritten: !\initialized(&special.groups[0].filterMode); */
 break;
 }
 case 2: {
 MldNodeContext special;
 special.groups[0].state=MLD_NODE_GROUP_STATE_NON_LISTENER;
 special.groups[1].state=MLD_NODE_GROUP_STATE_NON_LISTENER;
 special.groups[2].state=MLD_NODE_GROUP_STATE_NON_LISTENER;
 special.groups[3].state=MLD_NODE_GROUP_STATE_NON_LISTENER;
 special.groups[4].state=MLD_NODE_GROUP_STATE_NON_LISTENER;
 special.groups[5].state=MLD_NODE_GROUP_STATE_NON_LISTENER;
 special.groups[6].state=MLD_NODE_GROUP_STATE_NON_LISTENER;
 special.groups[7].state=MLD_NODE_GROUP_STATE_NON_LISTENER;

 special.groups[7].state=1; special.groups[7].filterMode=IP_FILTER_MODE_EXCLUDE;
 mldNodeChangeCompatibilityMode(&special, mode);
 /*@ assert last_idle: special.groups[7].state == MLD_NODE_GROUP_STATE_IDLE_LISTENER; */
 /*@ assert counter_zero: special.groups[7].retransmitCount == 0; */
 /*@ assert last_timer_stopped: special.groups[7].timer.running == FALSE; */
 /*@ assert pending_lists_empty: special.groups[7].allow.numSources == 0 && special.groups[7].block.numSources == 0 && special.groups[7].queriedSources.numSources == 0; */
 /*@ assert exclude_count_unwritten: !\initialized(&special.groups[7].filter.numSources); */
 break;
 }
 case 3: {
 MldNodeContext special;
 special.groups[0].state=MLD_NODE_GROUP_STATE_NON_LISTENER;
 special.groups[1].state=MLD_NODE_GROUP_STATE_NON_LISTENER;
 special.groups[2].state=MLD_NODE_GROUP_STATE_NON_LISTENER;
 special.groups[3].state=MLD_NODE_GROUP_STATE_NON_LISTENER;
 special.groups[4].state=MLD_NODE_GROUP_STATE_NON_LISTENER;
 special.groups[5].state=MLD_NODE_GROUP_STATE_NON_LISTENER;
 special.groups[6].state=MLD_NODE_GROUP_STATE_NON_LISTENER;
 special.groups[7].state=MLD_NODE_GROUP_STATE_NON_LISTENER;

 special.groups[7].state=1; special.groups[7].filterMode=IP_FILTER_MODE_EXCLUDE;

 special.groups[7].filterMode=IP_FILTER_MODE_INCLUDE; special.groups[7].filter.numSources=1;
 mldNodeChangeCompatibilityMode(&special, mode);
 /*@ assert nonempty_kept: special.groups[7].state == MLD_NODE_GROUP_STATE_IDLE_LISTENER; */
 break;
 }
 case 4: {
 MldNodeContext special;
 special.groups[0].state=MLD_NODE_GROUP_STATE_NON_LISTENER;
 special.groups[1].state=MLD_NODE_GROUP_STATE_NON_LISTENER;
 special.groups[2].state=MLD_NODE_GROUP_STATE_NON_LISTENER;
 special.groups[3].state=MLD_NODE_GROUP_STATE_NON_LISTENER;
 special.groups[4].state=MLD_NODE_GROUP_STATE_NON_LISTENER;
 special.groups[5].state=MLD_NODE_GROUP_STATE_NON_LISTENER;
 special.groups[6].state=MLD_NODE_GROUP_STATE_NON_LISTENER;
 special.groups[7].state=MLD_NODE_GROUP_STATE_NON_LISTENER;

 special.groups[7].state=1; special.groups[7].filterMode=IP_FILTER_MODE_EXCLUDE;

 special.groups[7].filterMode=IP_FILTER_MODE_INCLUDE; special.groups[7].filter.numSources=1;

 special.groups[7].filter.numSources=0;
 special.groups[0].state=Frama_C_unsigned_long_long_interval(1,UINT_MAX); special.groups[0].filterMode=IP_FILTER_MODE_INCLUDE; special.groups[0].filter.numSources=0;
 mldNodeChangeCompatibilityMode(&special, mode);
 /*@ assert first_deleted: special.groups[0].state == MLD_NODE_GROUP_STATE_NON_LISTENER; */
 /*@ assert last_deleted: special.groups[7].state == MLD_NODE_GROUP_STATE_NON_LISTENER; */
 /*@ assert addresses_unwritten: !\initialized(&special.groups[0].addr) && !\initialized(&special.groups[7].addr); */
 /*@ assert timer_time_unwritten: !\initialized(&special.generalQueryTimer.startTime); */
 /*@ assert source_array_unwritten: !\initialized(&special.groups[0].allow.sources[0]); */
 break;
 }
 }
}
