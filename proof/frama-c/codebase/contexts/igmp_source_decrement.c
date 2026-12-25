#include "igmp/igmp_host_misc.c"
#include <__fc_builtin.h>
#include <limits.h>
void proofEvaGeneratedEntry(void) {
 {
 IgmpHostGroup group;
 uint_t initial=Frama_C_unsigned_long_long_interval(1,UINT_MAX);
 group.retransmitCount=initial;
 igmpHostDecGroupRetransmitCounters(&group);
 /*@ assert decrement_only: group.retransmitCount == initial-1; */
 /*@ assert allow_unwritten: !\initialized(&group.allow.numSources); */
 /*@ assert block_unwritten: !\initialized(&group.block.numSources); */
 }
 {
 IgmpHostGroup group;
 group.retransmitCount=0;
 group.allow.numSources=0;
 group.block.numSources=0;
 igmpHostDecGroupRetransmitCounters(&group);
 /*@ assert count_allow_0: group.allow.numSources == 0; */
 /*@ assert tail_allow_0: !\initialized(&group.allow.sources[0]); */
 /*@ assert count_block_0: group.block.numSources == 0; */
 /*@ assert tail_block_0: !\initialized(&group.block.sources[0]); */
 /*@ assert group_counter_0: group.retransmitCount == 0; */
 /*@ assert unrelated_0: !\initialized(&group.addr); */
 }
 {
 IgmpHostGroup group;
 group.retransmitCount=0;
 group.allow.numSources=1;
 group.allow.sources[0].addr=1;group.allow.sources[0].retransmitCount=0U;
 group.block.numSources=1;
 group.block.sources[0].addr=1;group.block.sources[0].retransmitCount=0U;
 igmpHostDecGroupRetransmitCounters(&group);
 /*@ assert count_allow_1: group.allow.numSources == 0; */
 /*@ assert tail_allow_1: !\initialized(&group.allow.sources[1]); */
 /*@ assert count_block_1: group.block.numSources == 0; */
 /*@ assert tail_block_1: !\initialized(&group.block.sources[1]); */
 /*@ assert group_counter_1: group.retransmitCount == 0; */
 /*@ assert unrelated_1: !\initialized(&group.addr); */
 }
 {
 IgmpHostGroup group;
 group.retransmitCount=0;
 group.allow.numSources=2;
 group.allow.sources[0].addr=1;group.allow.sources[0].retransmitCount=0U;
 group.allow.sources[1].addr=2;group.allow.sources[1].retransmitCount=1U;
 group.block.numSources=2;
 group.block.sources[0].addr=1;group.block.sources[0].retransmitCount=0U;
 group.block.sources[1].addr=2;group.block.sources[1].retransmitCount=1U;
 igmpHostDecGroupRetransmitCounters(&group);
 /*@ assert count_allow_2: group.allow.numSources == 0; */
 /*@ assert tail_allow_2: !\initialized(&group.allow.sources[2]); */
 /*@ assert count_block_2: group.block.numSources == 0; */
 /*@ assert tail_block_2: !\initialized(&group.block.sources[2]); */
 /*@ assert group_counter_2: group.retransmitCount == 0; */
 /*@ assert unrelated_2: !\initialized(&group.addr); */
 }
 {
 IgmpHostGroup group;
 group.retransmitCount=0;
 group.allow.numSources=3;
 group.allow.sources[0].addr=1;group.allow.sources[0].retransmitCount=0U;
 group.allow.sources[1].addr=2;group.allow.sources[1].retransmitCount=1U;
 group.allow.sources[2].addr=3;group.allow.sources[2].retransmitCount=2U;
 group.block.numSources=3;
 group.block.sources[0].addr=1;group.block.sources[0].retransmitCount=0U;
 group.block.sources[1].addr=2;group.block.sources[1].retransmitCount=1U;
 group.block.sources[2].addr=3;group.block.sources[2].retransmitCount=2U;
 igmpHostDecGroupRetransmitCounters(&group);
 /*@ assert count_allow_3: group.allow.numSources == 1; */
 /*@ assert paired_allow_3_0: group.allow.sources[0].addr == 3 && group.allow.sources[0].retransmitCount == 1; */
 /*@ assert tail_allow_3: !\initialized(&group.allow.sources[3]); */
 /*@ assert count_block_3: group.block.numSources == 1; */
 /*@ assert paired_block_3_0: group.block.sources[0].addr == 3 && group.block.sources[0].retransmitCount == 1; */
 /*@ assert tail_block_3: !\initialized(&group.block.sources[3]); */
 /*@ assert group_counter_3: group.retransmitCount == 0; */
 /*@ assert unrelated_3: !\initialized(&group.addr); */
 }
 {
 IgmpHostGroup group;
 group.retransmitCount=0;
 group.allow.numSources=4;
 group.allow.sources[0].addr=1;group.allow.sources[0].retransmitCount=0U;
 group.allow.sources[1].addr=2;group.allow.sources[1].retransmitCount=1U;
 group.allow.sources[2].addr=3;group.allow.sources[2].retransmitCount=2U;
 group.allow.sources[3].addr=4;group.allow.sources[3].retransmitCount=4294967295U;
 group.block.numSources=4;
 group.block.sources[0].addr=1;group.block.sources[0].retransmitCount=0U;
 group.block.sources[1].addr=2;group.block.sources[1].retransmitCount=1U;
 group.block.sources[2].addr=3;group.block.sources[2].retransmitCount=2U;
 group.block.sources[3].addr=4;group.block.sources[3].retransmitCount=4294967295U;
 igmpHostDecGroupRetransmitCounters(&group);
 /*@ assert count_allow_4: group.allow.numSources == 2; */
 /*@ assert paired_allow_4_0: group.allow.sources[0].addr == 3 && group.allow.sources[0].retransmitCount == 1; */
 /*@ assert paired_allow_4_1: group.allow.sources[1].addr == 4 && group.allow.sources[1].retransmitCount == 4294967294; */
 /*@ assert count_block_4: group.block.numSources == 2; */
 /*@ assert paired_block_4_0: group.block.sources[0].addr == 3 && group.block.sources[0].retransmitCount == 1; */
 /*@ assert paired_block_4_1: group.block.sources[1].addr == 4 && group.block.sources[1].retransmitCount == 4294967294; */
 /*@ assert group_counter_4: group.retransmitCount == 0; */
 /*@ assert unrelated_4: !\initialized(&group.addr); */
 }
 {
 IgmpHostGroup group;
 group.retransmitCount=0;group.allow.numSources=2;group.block.numSources=0;
 group.allow.sources[0].addr=9;group.allow.sources[0].retransmitCount=2;
 group.allow.sources[1].addr=9;group.allow.sources[1].retransmitCount=1;
 igmpHostDecGroupRetransmitCounters(&group);
 /*@ assert duplicate_actual_result: group.allow.numSources == 0; */
 }
}
