#include "igmp/igmp_snooping_misc.c"
#include <__fc_builtin.h>
#include <limits.h>
void proofEvaGeneratedEntry(void) {
 IgmpSnoopingContext context;
 context.numPorts = Frama_C_unsigned_long_long_interval(0, UINT_MAX);
 uint_t port = Frama_C_unsigned_long_long_interval(0, UINT_MAX);
 igmpSnoopingGetFloodPorts(&context, port);
 context.numPorts = 0;
 uint32_t mask = igmpSnoopingGetFloodPorts(&context, 0);
 /*@ assert empty: mask == 0; */
 context.numPorts = 32;
 mask = igmpSnoopingGetFloodPorts(&context, 0);
 /*@ assert all_ports: mask == 0xFFFFFFFFU; */
 mask = igmpSnoopingGetFloodPorts(&context, 1);
 /*@ assert exclude_first: mask == 0xFFFFFFFEU; */
 mask = igmpSnoopingGetFloodPorts(&context, 32);
 /*@ assert exclude_last: mask == 0x7FFFFFFFU; */
 context.numPorts = UINT_MAX;
 mask = igmpSnoopingGetFloodPorts(&context, 33);
 /*@ assert saturated_count: mask == 0xFFFFFFFFU; */
 context.numPorts = 31;
 mask = igmpSnoopingGetFloodPorts(&context, 32);
 /*@ assert external_port: mask == 0x7FFFFFFFU; */
 /*@ assert untouched_table: !\initialized(&context.ports); */
 /*@ assert untouched_groups: !\initialized(&context.groups); */
}
