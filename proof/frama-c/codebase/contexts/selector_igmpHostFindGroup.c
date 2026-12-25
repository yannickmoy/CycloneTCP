#include "igmp/igmp_host_misc.c"
#include <__fc_builtin.h>
#include <stdint.h>
void proofEvaGeneratedEntry(void) {
 Ipv4Addr requested=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 {
 IgmpHostContext context;
 for(uint_t i=0;i<4;i++) {
  context.groups[i].state=(IgmpHostGroupState)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
  context.groups[i].addr=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 }
 IgmpHostGroup *result=igmpHostFindGroup(&context, requested);
 /*@ assert arbitrary_readable_4: result == \null || \valid_read(result); */
 }
 {
 IgmpHostContext context;
 for(uint_t i=0;i<4;i++) context.groups[i].state=IGMP_HOST_GROUP_STATE_NON_MEMBER;
 IgmpHostGroup *result=igmpHostFindGroup(&context, 0);
 /*@ assert inactive_absent: result == \null; */
 /*@ assert inactive_address_unwritten: !\initialized(&context.groups[0].addr); */
 context.groups[3].state=1; context.groups[3].addr=0;
 result=igmpHostFindGroup(&context, 0);
 /*@ assert last_zero: result == &context.groups[3]; */
 context.groups[0].state=1; context.groups[0].addr=1;
 result=igmpHostFindGroup(&context, 0);
 /*@ assert zero_is_exact: result == &context.groups[3]; */
 context.groups[0].addr=0;
 result=igmpHostFindGroup(&context, 0);
 /*@ assert first_duplicate: result == &context.groups[0]; */
 }
}
