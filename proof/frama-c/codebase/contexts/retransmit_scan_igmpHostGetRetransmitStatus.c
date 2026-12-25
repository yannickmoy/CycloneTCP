#include "igmp/igmp_host_misc.c"
#include <__fc_builtin.h>
#include <limits.h>
void proofEvaGeneratedEntry(void) {
 IgmpHostContext context;
 for(uint_t i=0;i<IPV4_MULTICAST_FILTER_SIZE;i++) {
  context.groups[i].state=Frama_C_unsigned_long_long_interval(0,UINT_MAX);
  context.groups[i].retransmitCount=Frama_C_unsigned_long_long_interval(0,UINT_MAX);
  context.groups[i].allow.numSources=Frama_C_unsigned_long_long_interval(0,UINT_MAX);
  context.groups[i].block.numSources=Frama_C_unsigned_long_long_interval(0,UINT_MAX);
 }
 bool_t result=igmpHostGetRetransmitStatus(&context);
 /*@ assert arbitrary_boolean: result == FALSE || result == TRUE; */
 IgmpHostContext special;
 for(uint_t i=0;i<IPV4_MULTICAST_FILTER_SIZE;i++) special.groups[i].state=IGMP_HOST_GROUP_STATE_NON_MEMBER;
 result=igmpHostGetRetransmitStatus(&special);
 /*@ assert inactive_false: result == FALSE; */
 /*@ assert inactive_count_unwritten: !\initialized(&special.groups[0].retransmitCount); */
 special.groups[IPV4_MULTICAST_FILTER_SIZE-1].state=1;special.groups[IPV4_MULTICAST_FILTER_SIZE-1].retransmitCount=1;
 result=igmpHostGetRetransmitStatus(&special);
 /*@ assert last_counter_true: result == TRUE; */
 /*@ assert last_allow_unwritten: !\initialized(&special.groups[IPV4_MULTICAST_FILTER_SIZE-1].allow.numSources); */
 special.groups[0].state=1;special.groups[0].retransmitCount=0;special.groups[0].allow.numSources=1;
 result=igmpHostGetRetransmitStatus(&special);
 /*@ assert first_allow_true: result == TRUE; */
 /*@ assert first_block_unwritten: !\initialized(&special.groups[0].block.numSources); */
 special.groups[0].allow.numSources=0;special.groups[0].block.numSources=1;
 result=igmpHostGetRetransmitStatus(&special);
 /*@ assert first_block_true: result == TRUE; */
 special.groups[0].block.numSources=0;
 result=igmpHostGetRetransmitStatus(&special);
 /*@ assert last_still_true: result == TRUE; */
 special.groups[IPV4_MULTICAST_FILTER_SIZE-1].retransmitCount=0;special.groups[IPV4_MULTICAST_FILTER_SIZE-1].allow.numSources=0;special.groups[IPV4_MULTICAST_FILTER_SIZE-1].block.numSources=0;
 result=igmpHostGetRetransmitStatus(&special);
 /*@ assert all_active_zero_false: result == FALSE; */
 /*@ assert irrelevant_address_unwritten: !\initialized(&special.groups[0].addr); */
}
