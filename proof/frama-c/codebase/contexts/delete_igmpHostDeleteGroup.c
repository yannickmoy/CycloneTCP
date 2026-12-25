#include "igmp/igmp_host_misc.c"
#include <__fc_builtin.h>
#include <stdint.h>
void proofEvaGeneratedEntry(void) {
 IgmpHostGroup group;
 igmpHostDeleteGroup(&group);
 /*@ assert cleared: group.state == IGMP_HOST_GROUP_STATE_NON_MEMBER; */
 /*@ assert state_initialized: \initialized(&group.state); */
 /*@ assert address_unwritten: !\initialized(&group.addr); */
 /*@ assert counter_unwritten: !\initialized(&group.retransmitCount); */
 /*@ assert flag_unwritten: !\initialized(&group.flag); */
 /*@ assert timer_unwritten: !\initialized(&group.timer.interval); */
 group.state=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 igmpHostDeleteGroup(&group);
 /*@ assert arbitrary_state_cleared: group.state == IGMP_HOST_GROUP_STATE_NON_MEMBER; */
 /*@ assert unrelated_still_unwritten: !\initialized(&group.filter.numSources); */
}
