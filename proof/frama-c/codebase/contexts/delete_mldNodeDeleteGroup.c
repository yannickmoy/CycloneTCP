#include "mld/mld_node_misc.c"
#include <__fc_builtin.h>
#include <stdint.h>
void proofEvaGeneratedEntry(void) {
 MldNodeGroup group;
 mldNodeDeleteGroup(&group);
 /*@ assert cleared: group.state == MLD_NODE_GROUP_STATE_NON_LISTENER; */
 /*@ assert state_initialized: \initialized(&group.state); */
 /*@ assert address_unwritten: !\initialized(&group.addr); */
 /*@ assert counter_unwritten: !\initialized(&group.retransmitCount); */
 /*@ assert flag_unwritten: !\initialized(&group.flag); */
 /*@ assert timer_unwritten: !\initialized(&group.timer.interval); */
 group.state=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 mldNodeDeleteGroup(&group);
 /*@ assert arbitrary_state_cleared: group.state == MLD_NODE_GROUP_STATE_NON_LISTENER; */
 /*@ assert unrelated_still_unwritten: !\initialized(&group.filter.numSources); */
}
