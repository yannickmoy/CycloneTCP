#include "mld/mld_node_misc.c"
#include <__fc_builtin.h>
#include <limits.h>
#if IPV6_MULTICAST_FILTER_SIZE != 8
#error This proof context enumerates the configured group capacity
#endif
void proofEvaGeneratedEntry(void) {
 unsigned int choice=Frama_C_interval(0,8);
 switch(choice) {
 case 0: {

 MldNodeContext context;
  context.groups[0].state=Frama_C_unsigned_long_long_interval(0,UINT_MAX);
  context.groups[0].retransmitCount=Frama_C_unsigned_long_long_interval(0,UINT_MAX);
  context.groups[0].allow.numSources=Frama_C_unsigned_long_long_interval(0,UINT_MAX);
  context.groups[0].block.numSources=Frama_C_unsigned_long_long_interval(0,UINT_MAX);
  context.groups[0].filterMode=Frama_C_unsigned_long_long_interval(0,UINT_MAX);
  context.groups[0].filter.numSources=Frama_C_unsigned_long_long_interval(0,UINT_MAX);
  context.groups[1].state=Frama_C_unsigned_long_long_interval(0,UINT_MAX);
  context.groups[1].retransmitCount=Frama_C_unsigned_long_long_interval(0,UINT_MAX);
  context.groups[1].allow.numSources=Frama_C_unsigned_long_long_interval(0,UINT_MAX);
  context.groups[1].block.numSources=Frama_C_unsigned_long_long_interval(0,UINT_MAX);
  context.groups[1].filterMode=Frama_C_unsigned_long_long_interval(0,UINT_MAX);
  context.groups[1].filter.numSources=Frama_C_unsigned_long_long_interval(0,UINT_MAX);
  context.groups[2].state=Frama_C_unsigned_long_long_interval(0,UINT_MAX);
  context.groups[2].retransmitCount=Frama_C_unsigned_long_long_interval(0,UINT_MAX);
  context.groups[2].allow.numSources=Frama_C_unsigned_long_long_interval(0,UINT_MAX);
  context.groups[2].block.numSources=Frama_C_unsigned_long_long_interval(0,UINT_MAX);
  context.groups[2].filterMode=Frama_C_unsigned_long_long_interval(0,UINT_MAX);
  context.groups[2].filter.numSources=Frama_C_unsigned_long_long_interval(0,UINT_MAX);
  context.groups[3].state=Frama_C_unsigned_long_long_interval(0,UINT_MAX);
  context.groups[3].retransmitCount=Frama_C_unsigned_long_long_interval(0,UINT_MAX);
  context.groups[3].allow.numSources=Frama_C_unsigned_long_long_interval(0,UINT_MAX);
  context.groups[3].block.numSources=Frama_C_unsigned_long_long_interval(0,UINT_MAX);
  context.groups[3].filterMode=Frama_C_unsigned_long_long_interval(0,UINT_MAX);
  context.groups[3].filter.numSources=Frama_C_unsigned_long_long_interval(0,UINT_MAX);
  context.groups[4].state=Frama_C_unsigned_long_long_interval(0,UINT_MAX);
  context.groups[4].retransmitCount=Frama_C_unsigned_long_long_interval(0,UINT_MAX);
  context.groups[4].allow.numSources=Frama_C_unsigned_long_long_interval(0,UINT_MAX);
  context.groups[4].block.numSources=Frama_C_unsigned_long_long_interval(0,UINT_MAX);
  context.groups[4].filterMode=Frama_C_unsigned_long_long_interval(0,UINT_MAX);
  context.groups[4].filter.numSources=Frama_C_unsigned_long_long_interval(0,UINT_MAX);
  context.groups[5].state=Frama_C_unsigned_long_long_interval(0,UINT_MAX);
  context.groups[5].retransmitCount=Frama_C_unsigned_long_long_interval(0,UINT_MAX);
  context.groups[5].allow.numSources=Frama_C_unsigned_long_long_interval(0,UINT_MAX);
  context.groups[5].block.numSources=Frama_C_unsigned_long_long_interval(0,UINT_MAX);
  context.groups[5].filterMode=Frama_C_unsigned_long_long_interval(0,UINT_MAX);
  context.groups[5].filter.numSources=Frama_C_unsigned_long_long_interval(0,UINT_MAX);
  context.groups[6].state=Frama_C_unsigned_long_long_interval(0,UINT_MAX);
  context.groups[6].retransmitCount=Frama_C_unsigned_long_long_interval(0,UINT_MAX);
  context.groups[6].allow.numSources=Frama_C_unsigned_long_long_interval(0,UINT_MAX);
  context.groups[6].block.numSources=Frama_C_unsigned_long_long_interval(0,UINT_MAX);
  context.groups[6].filterMode=Frama_C_unsigned_long_long_interval(0,UINT_MAX);
  context.groups[6].filter.numSources=Frama_C_unsigned_long_long_interval(0,UINT_MAX);
  context.groups[7].state=Frama_C_unsigned_long_long_interval(0,UINT_MAX);
  context.groups[7].retransmitCount=Frama_C_unsigned_long_long_interval(0,UINT_MAX);
  context.groups[7].allow.numSources=Frama_C_unsigned_long_long_interval(0,UINT_MAX);
  context.groups[7].block.numSources=Frama_C_unsigned_long_long_interval(0,UINT_MAX);
  context.groups[7].filterMode=Frama_C_unsigned_long_long_interval(0,UINT_MAX);
  context.groups[7].filter.numSources=Frama_C_unsigned_long_long_interval(0,UINT_MAX);
 mldNodeFlushUnusedGroups(&context);
 /*@ assert arbitrary_states_initialized: \forall integer k; 0 <= k < IPV6_MULTICAST_FILTER_SIZE ==> \initialized(&context.groups[k].state); */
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
 mldNodeFlushUnusedGroups(&special);
 /*@ assert inactive_preserved: special.groups[IPV6_MULTICAST_FILTER_SIZE-1].state == MLD_NODE_GROUP_STATE_NON_LISTENER; */
 /*@ assert inactive_counter_unwritten: !\initialized(&special.groups[0].retransmitCount); */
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

 special.groups[IPV6_MULTICAST_FILTER_SIZE-1].state=1;special.groups[IPV6_MULTICAST_FILTER_SIZE-1].retransmitCount=1;
 mldNodeFlushUnusedGroups(&special);
 /*@ assert retransmit_kept: special.groups[IPV6_MULTICAST_FILTER_SIZE-1].state == 1; */
 /*@ assert allow_unwritten: !\initialized(&special.groups[IPV6_MULTICAST_FILTER_SIZE-1].allow.numSources); */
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

 special.groups[IPV6_MULTICAST_FILTER_SIZE-1].state=1;special.groups[IPV6_MULTICAST_FILTER_SIZE-1].retransmitCount=1;

 special.groups[IPV6_MULTICAST_FILTER_SIZE-1].retransmitCount=0;special.groups[IPV6_MULTICAST_FILTER_SIZE-1].allow.numSources=1;
 mldNodeFlushUnusedGroups(&special);
 /*@ assert allow_kept: special.groups[IPV6_MULTICAST_FILTER_SIZE-1].state == 1; */
 /*@ assert block_unwritten: !\initialized(&special.groups[IPV6_MULTICAST_FILTER_SIZE-1].block.numSources); */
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

 special.groups[IPV6_MULTICAST_FILTER_SIZE-1].state=1;special.groups[IPV6_MULTICAST_FILTER_SIZE-1].retransmitCount=1;

 special.groups[IPV6_MULTICAST_FILTER_SIZE-1].retransmitCount=0;special.groups[IPV6_MULTICAST_FILTER_SIZE-1].allow.numSources=1;

 special.groups[IPV6_MULTICAST_FILTER_SIZE-1].allow.numSources=0;special.groups[IPV6_MULTICAST_FILTER_SIZE-1].block.numSources=1;
 mldNodeFlushUnusedGroups(&special);
 /*@ assert block_kept: special.groups[IPV6_MULTICAST_FILTER_SIZE-1].state == 1; */
 /*@ assert mode_unwritten: !\initialized(&special.groups[IPV6_MULTICAST_FILTER_SIZE-1].filterMode); */
 break;
 }
 case 5: {
 MldNodeContext special;
 special.groups[0].state=MLD_NODE_GROUP_STATE_NON_LISTENER;
 special.groups[1].state=MLD_NODE_GROUP_STATE_NON_LISTENER;
 special.groups[2].state=MLD_NODE_GROUP_STATE_NON_LISTENER;
 special.groups[3].state=MLD_NODE_GROUP_STATE_NON_LISTENER;
 special.groups[4].state=MLD_NODE_GROUP_STATE_NON_LISTENER;
 special.groups[5].state=MLD_NODE_GROUP_STATE_NON_LISTENER;
 special.groups[6].state=MLD_NODE_GROUP_STATE_NON_LISTENER;
 special.groups[7].state=MLD_NODE_GROUP_STATE_NON_LISTENER;

 special.groups[IPV6_MULTICAST_FILTER_SIZE-1].state=1;special.groups[IPV6_MULTICAST_FILTER_SIZE-1].retransmitCount=1;

 special.groups[IPV6_MULTICAST_FILTER_SIZE-1].retransmitCount=0;special.groups[IPV6_MULTICAST_FILTER_SIZE-1].allow.numSources=1;

 special.groups[IPV6_MULTICAST_FILTER_SIZE-1].allow.numSources=0;special.groups[IPV6_MULTICAST_FILTER_SIZE-1].block.numSources=1;

 special.groups[IPV6_MULTICAST_FILTER_SIZE-1].block.numSources=0;special.groups[IPV6_MULTICAST_FILTER_SIZE-1].filterMode=IP_FILTER_MODE_EXCLUDE;
 mldNodeFlushUnusedGroups(&special);
 /*@ assert exclude_kept: special.groups[IPV6_MULTICAST_FILTER_SIZE-1].state == 1; */
 /*@ assert filter_count_unwritten: !\initialized(&special.groups[IPV6_MULTICAST_FILTER_SIZE-1].filter.numSources); */
 break;
 }
 case 6: {
 MldNodeContext special;
 special.groups[0].state=MLD_NODE_GROUP_STATE_NON_LISTENER;
 special.groups[1].state=MLD_NODE_GROUP_STATE_NON_LISTENER;
 special.groups[2].state=MLD_NODE_GROUP_STATE_NON_LISTENER;
 special.groups[3].state=MLD_NODE_GROUP_STATE_NON_LISTENER;
 special.groups[4].state=MLD_NODE_GROUP_STATE_NON_LISTENER;
 special.groups[5].state=MLD_NODE_GROUP_STATE_NON_LISTENER;
 special.groups[6].state=MLD_NODE_GROUP_STATE_NON_LISTENER;
 special.groups[7].state=MLD_NODE_GROUP_STATE_NON_LISTENER;

 special.groups[IPV6_MULTICAST_FILTER_SIZE-1].state=1;special.groups[IPV6_MULTICAST_FILTER_SIZE-1].retransmitCount=1;

 special.groups[IPV6_MULTICAST_FILTER_SIZE-1].retransmitCount=0;special.groups[IPV6_MULTICAST_FILTER_SIZE-1].allow.numSources=1;

 special.groups[IPV6_MULTICAST_FILTER_SIZE-1].allow.numSources=0;special.groups[IPV6_MULTICAST_FILTER_SIZE-1].block.numSources=1;

 special.groups[IPV6_MULTICAST_FILTER_SIZE-1].block.numSources=0;special.groups[IPV6_MULTICAST_FILTER_SIZE-1].filterMode=IP_FILTER_MODE_EXCLUDE;

 special.groups[IPV6_MULTICAST_FILTER_SIZE-1].filterMode=IP_FILTER_MODE_INCLUDE;special.groups[IPV6_MULTICAST_FILTER_SIZE-1].filter.numSources=1;
 mldNodeFlushUnusedGroups(&special);
 /*@ assert nonempty_kept: special.groups[IPV6_MULTICAST_FILTER_SIZE-1].state == 1; */
 break;
 }
 case 7: {
 MldNodeContext special;
 special.groups[0].state=MLD_NODE_GROUP_STATE_NON_LISTENER;
 special.groups[1].state=MLD_NODE_GROUP_STATE_NON_LISTENER;
 special.groups[2].state=MLD_NODE_GROUP_STATE_NON_LISTENER;
 special.groups[3].state=MLD_NODE_GROUP_STATE_NON_LISTENER;
 special.groups[4].state=MLD_NODE_GROUP_STATE_NON_LISTENER;
 special.groups[5].state=MLD_NODE_GROUP_STATE_NON_LISTENER;
 special.groups[6].state=MLD_NODE_GROUP_STATE_NON_LISTENER;
 special.groups[7].state=MLD_NODE_GROUP_STATE_NON_LISTENER;

 special.groups[IPV6_MULTICAST_FILTER_SIZE-1].state=1;special.groups[IPV6_MULTICAST_FILTER_SIZE-1].retransmitCount=1;

 special.groups[IPV6_MULTICAST_FILTER_SIZE-1].retransmitCount=0;special.groups[IPV6_MULTICAST_FILTER_SIZE-1].allow.numSources=1;

 special.groups[IPV6_MULTICAST_FILTER_SIZE-1].allow.numSources=0;special.groups[IPV6_MULTICAST_FILTER_SIZE-1].block.numSources=1;

 special.groups[IPV6_MULTICAST_FILTER_SIZE-1].block.numSources=0;special.groups[IPV6_MULTICAST_FILTER_SIZE-1].filterMode=IP_FILTER_MODE_EXCLUDE;

 special.groups[IPV6_MULTICAST_FILTER_SIZE-1].filterMode=IP_FILTER_MODE_INCLUDE;special.groups[IPV6_MULTICAST_FILTER_SIZE-1].filter.numSources=1;

 special.groups[IPV6_MULTICAST_FILTER_SIZE-1].filter.numSources=0;
 mldNodeFlushUnusedGroups(&special);
 /*@ assert last_deleted: special.groups[IPV6_MULTICAST_FILTER_SIZE-1].state == MLD_NODE_GROUP_STATE_NON_LISTENER; */
 break;
 }
 case 8: {
 MldNodeContext special;
 special.groups[0].state=MLD_NODE_GROUP_STATE_NON_LISTENER;
 special.groups[1].state=MLD_NODE_GROUP_STATE_NON_LISTENER;
 special.groups[2].state=MLD_NODE_GROUP_STATE_NON_LISTENER;
 special.groups[3].state=MLD_NODE_GROUP_STATE_NON_LISTENER;
 special.groups[4].state=MLD_NODE_GROUP_STATE_NON_LISTENER;
 special.groups[5].state=MLD_NODE_GROUP_STATE_NON_LISTENER;
 special.groups[6].state=MLD_NODE_GROUP_STATE_NON_LISTENER;
 special.groups[7].state=MLD_NODE_GROUP_STATE_NON_LISTENER;

 special.groups[IPV6_MULTICAST_FILTER_SIZE-1].state=1;special.groups[IPV6_MULTICAST_FILTER_SIZE-1].retransmitCount=1;

 special.groups[IPV6_MULTICAST_FILTER_SIZE-1].retransmitCount=0;special.groups[IPV6_MULTICAST_FILTER_SIZE-1].allow.numSources=1;

 special.groups[IPV6_MULTICAST_FILTER_SIZE-1].allow.numSources=0;special.groups[IPV6_MULTICAST_FILTER_SIZE-1].block.numSources=1;

 special.groups[IPV6_MULTICAST_FILTER_SIZE-1].block.numSources=0;special.groups[IPV6_MULTICAST_FILTER_SIZE-1].filterMode=IP_FILTER_MODE_EXCLUDE;

 special.groups[IPV6_MULTICAST_FILTER_SIZE-1].filterMode=IP_FILTER_MODE_INCLUDE;special.groups[IPV6_MULTICAST_FILTER_SIZE-1].filter.numSources=1;

 special.groups[IPV6_MULTICAST_FILTER_SIZE-1].filter.numSources=0;

 special.groups[0].state=Frama_C_unsigned_long_long_interval(1,UINT_MAX);
 special.groups[0].retransmitCount=0;special.groups[0].allow.numSources=0;special.groups[0].block.numSources=0;special.groups[0].filterMode=IP_FILTER_MODE_INCLUDE;special.groups[0].filter.numSources=0;
 special.groups[IPV6_MULTICAST_FILTER_SIZE-1].state=1;
 mldNodeFlushUnusedGroups(&special);
 /*@ assert first_deleted: special.groups[0].state == MLD_NODE_GROUP_STATE_NON_LISTENER; */
 /*@ assert simultaneous_last_deleted: special.groups[IPV6_MULTICAST_FILTER_SIZE-1].state == MLD_NODE_GROUP_STATE_NON_LISTENER; */
 /*@ assert address_unwritten: !\initialized(&special.groups[0].addr); */
 /*@ assert source_array_unwritten: !\initialized(&special.groups[0].filter.sources[0]); */
 break;
 }
 }
}
