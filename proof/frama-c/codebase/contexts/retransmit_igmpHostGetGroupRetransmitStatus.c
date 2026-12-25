#include "igmp/igmp_host_misc.c"
#include <__fc_builtin.h>
#include <limits.h>
void proofEvaGeneratedEntry(void) {
 IgmpHostGroup group;
 group.retransmitCount=Frama_C_unsigned_long_long_interval(0,UINT_MAX);
 group.allow.numSources=Frama_C_unsigned_long_long_interval(0,UINT_MAX);
 group.block.numSources=Frama_C_unsigned_long_long_interval(0,UINT_MAX);
 bool_t result=igmpHostGetGroupRetransmitStatus(&group);
 /*@ assert boolean: result == FALSE || result == TRUE; */
 IgmpHostGroup retransmit;
 retransmit.retransmitCount=Frama_C_unsigned_long_long_interval(1,UINT_MAX);
 result=igmpHostGetGroupRetransmitStatus(&retransmit);
 /*@ assert counter_true: result == TRUE; */
 /*@ assert allow_unwritten: !\initialized(&retransmit.allow.numSources); */
 /*@ assert block_unwritten: !\initialized(&retransmit.block.numSources); */
 IgmpHostGroup allow;
 allow.retransmitCount=0;
 allow.allow.numSources=Frama_C_unsigned_long_long_interval(1,UINT_MAX);
 result=igmpHostGetGroupRetransmitStatus(&allow);
 /*@ assert allow_true: result == TRUE; */
 /*@ assert allow_block_unwritten: !\initialized(&allow.block.numSources); */
 IgmpHostGroup block;
 block.retransmitCount=0;block.allow.numSources=0;
 block.block.numSources=Frama_C_unsigned_long_long_interval(1,UINT_MAX);
 result=igmpHostGetGroupRetransmitStatus(&block);
 /*@ assert block_true: result == TRUE; */
 block.block.numSources=0; result=igmpHostGetGroupRetransmitStatus(&block);
 /*@ assert none_false: result == FALSE; */
 /*@ assert state_unwritten: !\initialized(&block.state); */
 /*@ assert address_unwritten: !\initialized(&block.addr); */
 /*@ assert source_array_unwritten: !\initialized(&block.allow.sources[0].addr); */
}
