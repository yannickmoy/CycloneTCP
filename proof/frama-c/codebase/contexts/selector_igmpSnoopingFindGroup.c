#include "igmp/igmp_snooping_misc.c"
#include <__fc_builtin.h>
#include <stdint.h>
void proofEvaGeneratedEntry(void) {
 Ipv4Addr requested=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 uint8_t wanted=Frama_C_interval(0,255);
 {
 IgmpSnoopingContext context;
 IgmpSnoopingGroup dummy;
 context.numGroups=0;
 IgmpSnoopingGroup *result=igmpSnoopingFindGroup(&context, requested, wanted);
 /*@ assert empty_unwritten: result == \null; */
 /*@ assert pointer_still_unwritten: !\initialized(&context.groups); */
 context.groups=NULL; result=igmpSnoopingFindGroup(&context, requested, wanted);
 /*@ assert empty_null: result == \null; */
 context.groups=&dummy+1; result=igmpSnoopingFindGroup(&context, requested, wanted);
 /*@ assert empty_one_past: result == \null; */
 }
 {
 IgmpSnoopingContext context;
 IgmpSnoopingGroup groups[3];
 context.numGroups=1; context.groups=groups;
 for(uint_t i=0;i<1;i++) {
  groups[i].state=(IgmpSnoopingGroupState)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
  groups[i].addr=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
  groups[i].port=Frama_C_interval(0,255);
 }
 IgmpSnoopingGroup *result=igmpSnoopingFindGroup(&context, requested, wanted);
 /*@ assert arbitrary_readable_1: result == \null || \valid_read(result); */
 }
 {
 IgmpSnoopingContext context;
 IgmpSnoopingGroup groups[3];
 context.numGroups=2; context.groups=groups;
 for(uint_t i=0;i<2;i++) {
  groups[i].state=(IgmpSnoopingGroupState)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
  groups[i].addr=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
  groups[i].port=Frama_C_interval(0,255);
 }
 IgmpSnoopingGroup *result=igmpSnoopingFindGroup(&context, requested, wanted);
 /*@ assert arbitrary_readable_2: result == \null || \valid_read(result); */
 }
 {
 IgmpSnoopingContext context;
 IgmpSnoopingGroup groups[3];
 context.numGroups=3; context.groups=groups;
 for(uint_t i=0;i<3;i++) {
  groups[i].state=(IgmpSnoopingGroupState)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
  groups[i].addr=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
  groups[i].port=Frama_C_interval(0,255);
 }
 IgmpSnoopingGroup *result=igmpSnoopingFindGroup(&context, requested, wanted);
 /*@ assert arbitrary_readable_3: result == \null || \valid_read(result); */
 }
 {
 IgmpSnoopingContext context;
 IgmpSnoopingGroup groups[3];
 context.numGroups=3; context.groups=groups;
 for(uint_t i=0;i<3;i++) groups[i].state=IGMP_SNOOPING_GROUP_STATE_NO_MEMBERS_PRESENT;
 IgmpSnoopingGroup *result=igmpSnoopingFindGroup(&context, 0, 2);
 /*@ assert inactive_absent: result == \null; */
 /*@ assert inactive_address_unwritten: !\initialized(&groups[0].addr); */
 groups[2].state=1; groups[2].addr=0;
 groups[2].port=2;
 result=igmpSnoopingFindGroup(&context, 0, 2);
 /*@ assert last_zero: result == &groups[2]; */
 groups[0].state=1; groups[0].addr=1;
 result=igmpSnoopingFindGroup(&context, 0, 2);
 /*@ assert zero_is_exact: result == &groups[2]; */
 /*@ assert nonmatching_port_unwritten: !\initialized(&groups[0].port); */
 groups[0].addr=0; groups[0].port=1;
 result=igmpSnoopingFindGroup(&context, 0, 2);
 /*@ assert port_mismatch: result == &groups[2]; */
 groups[0].port=2;
 result=igmpSnoopingFindGroup(&context, 0, 2);
 /*@ assert first_duplicate: result == &groups[0]; */
 }
 {
 IgmpSnoopingContext context;
 IgmpSnoopingGroup groups[3];
 context.numGroups=3; context.groups=groups;
 for(uint_t i=0;i<3;i++){ groups[i].state=1; groups[i].addr=1; }
 IgmpSnoopingGroup *result=igmpSnoopingFindGroup(&context, 0, 2);
 /*@ assert absent_without_ports: result == \null; */
 /*@ assert ports_still_unwritten: !\initialized(&groups[0].port); */
 }
}
