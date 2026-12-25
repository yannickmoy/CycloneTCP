#include "igmp/igmp_host_misc.c"
#include <__fc_builtin.h>
#include <limits.h>
void proofEvaGeneratedEntry(void) {
 IgmpHostGroup nonmember;
 IgmpHostGroup wildcard;
 IgmpHostGroup group;
 Ipv4Addr address = Frama_C_unsigned_long_long_interval(0, UINT32_MAX);
 nonmember.state = IGMP_HOST_GROUP_STATE_NON_MEMBER;
 bool_t result = igmpHostMatchGroup(&nonmember, address);
 /*@ assert nonmember_false: result == FALSE; */
 /*@ assert nonmember_address_unwritten: !\initialized(&nonmember.addr); */
 wildcard.state = (IgmpHostGroupState) Frama_C_unsigned_long_long_interval(1, UINT_MAX);
 result = igmpHostMatchGroup(&wildcard, IPV4_UNSPECIFIED_ADDR);
 /*@ assert wildcard_true: result == TRUE; */
 /*@ assert wildcard_address_unwritten: !\initialized(&wildcard.addr); */
 group.state = (IgmpHostGroupState) Frama_C_unsigned_long_long_interval(0, UINT_MAX);
 group.addr = Frama_C_unsigned_long_long_interval(0, UINT32_MAX);
 igmpHostMatchGroup(&group, address);
 group.state = (IgmpHostGroupState) 1;
 group.addr = IPV4_ADDR(224,0,0,1);
 result = igmpHostMatchGroup(&group, IPV4_ADDR(224,0,0,1));
 /*@ assert matching: result == TRUE; */
 result = igmpHostMatchGroup(&group, IPV4_ADDR(224,0,0,2));
 /*@ assert different: result == FALSE; */
 /*@ assert untouched_flag: !\initialized(&group.flag); */
 /*@ assert untouched_timer: !\initialized(&group.timer.interval); */
}
