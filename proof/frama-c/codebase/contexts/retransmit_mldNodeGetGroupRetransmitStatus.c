#include "mld/mld_node_misc.c"
#include <__fc_builtin.h>
#include <limits.h>
void proofEvaGeneratedEntry(void) {
 MldNodeGroup group;
 group.retransmitCount=Frama_C_unsigned_long_long_interval(0,UINT_MAX);
 group.allow.numSources=Frama_C_unsigned_long_long_interval(0,UINT_MAX);
 group.block.numSources=Frama_C_unsigned_long_long_interval(0,UINT_MAX);
 bool_t result=mldNodeGetGroupRetransmitStatus(&group);
 /*@ assert boolean: result == FALSE || result == TRUE; */
 MldNodeGroup retransmit;
 retransmit.retransmitCount=Frama_C_unsigned_long_long_interval(1,UINT_MAX);
 result=mldNodeGetGroupRetransmitStatus(&retransmit);
 /*@ assert counter_true: result == TRUE; */
 /*@ assert allow_unwritten: !\initialized(&retransmit.allow.numSources); */
 /*@ assert block_unwritten: !\initialized(&retransmit.block.numSources); */
 MldNodeGroup allow;
 allow.retransmitCount=0;
 allow.allow.numSources=Frama_C_unsigned_long_long_interval(1,UINT_MAX);
 result=mldNodeGetGroupRetransmitStatus(&allow);
 /*@ assert allow_true: result == TRUE; */
 /*@ assert allow_block_unwritten: !\initialized(&allow.block.numSources); */
 MldNodeGroup block;
 block.retransmitCount=0;block.allow.numSources=0;
 block.block.numSources=Frama_C_unsigned_long_long_interval(1,UINT_MAX);
 result=mldNodeGetGroupRetransmitStatus(&block);
 /*@ assert block_true: result == TRUE; */
 block.block.numSources=0; result=mldNodeGetGroupRetransmitStatus(&block);
 /*@ assert none_false: result == FALSE; */
 /*@ assert state_unwritten: !\initialized(&block.state); */
 /*@ assert address_unwritten: !\initialized(&block.addr); */
 /*@ assert source_array_unwritten: !\initialized(&block.allow.sources[0].addr); */
}
