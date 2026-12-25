#include "igmp/igmp_router_misc.c"
#include <__fc_builtin.h>
#include <stdint.h>
void proofEvaGeneratedEntry(void) {
 Ipv4Addr requested=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 {
 IgmpRouterContext context;
 IgmpRouterGroup dummy;
 context.numGroups=0;
 IgmpRouterGroup *result=igmpRouterFindGroup(&context, requested);
 /*@ assert empty_unwritten: result == \null; */
 /*@ assert pointer_still_unwritten: !\initialized(&context.groups); */
 context.groups=NULL; result=igmpRouterFindGroup(&context, requested);
 /*@ assert empty_null: result == \null; */
 context.groups=&dummy+1; result=igmpRouterFindGroup(&context, requested);
 /*@ assert empty_one_past: result == \null; */
 }
 {
 IgmpRouterContext context;
 IgmpRouterGroup groups[3];
 context.numGroups=1; context.groups=groups;
 for(uint_t i=0;i<1;i++) {
  groups[i].state=(IgmpRouterGroupState)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
  groups[i].addr=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 }
 IgmpRouterGroup *result=igmpRouterFindGroup(&context, requested);
 /*@ assert arbitrary_readable_1: result == \null || \valid_read(result); */
 }
 {
 IgmpRouterContext context;
 IgmpRouterGroup groups[3];
 context.numGroups=2; context.groups=groups;
 for(uint_t i=0;i<2;i++) {
  groups[i].state=(IgmpRouterGroupState)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
  groups[i].addr=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 }
 IgmpRouterGroup *result=igmpRouterFindGroup(&context, requested);
 /*@ assert arbitrary_readable_2: result == \null || \valid_read(result); */
 }
 {
 IgmpRouterContext context;
 IgmpRouterGroup groups[3];
 context.numGroups=3; context.groups=groups;
 for(uint_t i=0;i<3;i++) {
  groups[i].state=(IgmpRouterGroupState)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
  groups[i].addr=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 }
 IgmpRouterGroup *result=igmpRouterFindGroup(&context, requested);
 /*@ assert arbitrary_readable_3: result == \null || \valid_read(result); */
 }
 {
 IgmpRouterContext context;
 IgmpRouterGroup groups[3];
 context.numGroups=3; context.groups=groups;
 for(uint_t i=0;i<3;i++) groups[i].state=IGMP_ROUTER_GROUP_STATE_NO_MEMBERS_PRESENT;
 IgmpRouterGroup *result=igmpRouterFindGroup(&context, 0);
 /*@ assert inactive_absent: result == \null; */
 /*@ assert inactive_address_unwritten: !\initialized(&groups[0].addr); */
 groups[2].state=1; groups[2].addr=0;
 result=igmpRouterFindGroup(&context, 0);
 /*@ assert last_zero: result == &groups[2]; */
 groups[0].state=1; groups[0].addr=1;
 result=igmpRouterFindGroup(&context, 0);
 /*@ assert zero_is_exact: result == &groups[2]; */
 groups[0].addr=0;
 result=igmpRouterFindGroup(&context, 0);
 /*@ assert first_duplicate: result == &groups[0]; */
 }
}
