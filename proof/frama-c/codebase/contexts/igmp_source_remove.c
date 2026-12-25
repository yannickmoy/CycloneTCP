#include "igmp/igmp_host_misc.c"
#include <__fc_builtin.h>
#include <stdint.h>
void proofEvaGeneratedEntry(void) {
 {
  IgmpHostSrcAddrList list;
  list.numSources=0;
  igmpHostRemoveSrcAddr(&list,0);
  /*@ assert count_0_0: list.numSources == 0; */
  /*@ assert tail_0_0: !\initialized(&list.sources[0]); */
 }
 {
  IgmpHostSrcAddrList list;
  list.numSources=0;
  igmpHostRemoveSrcAddr(&list,Frama_C_unsigned_long_long_interval(1,UINT32_MAX));
  /*@ assert count_0_1: list.numSources == 0; */
  /*@ assert tail_0_1: !\initialized(&list.sources[0]); */
 }
 {
  IgmpHostSrcAddrList list;
  list.numSources=1;
  list.sources[0].addr=1; list.sources[0].retransmitCount=100;
  igmpHostRemoveSrcAddr(&list,1);
  /*@ assert count_1_1: list.numSources == 0; */
  /*@ assert tail_1_1: !\initialized(&list.sources[1]); */
 }
 {
  IgmpHostSrcAddrList list;
  list.numSources=1;
  list.sources[0].addr=1; list.sources[0].retransmitCount=100;
  igmpHostRemoveSrcAddr(&list,0);
  /*@ assert count_1_0: list.numSources == 1; */
  /*@ assert item_1_0_0: list.sources[0].addr == 1 && list.sources[0].retransmitCount == 100; */
  /*@ assert tail_1_0: !\initialized(&list.sources[1]); */
 }
 {
  IgmpHostSrcAddrList list;
  list.numSources=1;
  list.sources[0].addr=1; list.sources[0].retransmitCount=100;
  igmpHostRemoveSrcAddr(&list,Frama_C_unsigned_long_long_interval(2,UINT32_MAX));
  /*@ assert count_1_2: list.numSources == 1; */
  /*@ assert item_1_2_0: list.sources[0].addr == 1 && list.sources[0].retransmitCount == 100; */
  /*@ assert tail_1_2: !\initialized(&list.sources[1]); */
 }
 {
  IgmpHostSrcAddrList list;
  list.numSources=2;
  list.sources[0].addr=1; list.sources[0].retransmitCount=100;
  list.sources[1].addr=2; list.sources[1].retransmitCount=101;
  igmpHostRemoveSrcAddr(&list,1);
  /*@ assert count_2_1: list.numSources == 1; */
  /*@ assert item_2_1_0: list.sources[0].addr == 2 && list.sources[0].retransmitCount == 101; */
  /*@ assert tail_2_1: !\initialized(&list.sources[2]); */
 }
 {
  IgmpHostSrcAddrList list;
  list.numSources=2;
  list.sources[0].addr=1; list.sources[0].retransmitCount=100;
  list.sources[1].addr=2; list.sources[1].retransmitCount=101;
  igmpHostRemoveSrcAddr(&list,2);
  /*@ assert count_2_2: list.numSources == 1; */
  /*@ assert item_2_2_0: list.sources[0].addr == 1 && list.sources[0].retransmitCount == 100; */
  /*@ assert tail_2_2: !\initialized(&list.sources[2]); */
 }
 {
  IgmpHostSrcAddrList list;
  list.numSources=2;
  list.sources[0].addr=1; list.sources[0].retransmitCount=100;
  list.sources[1].addr=2; list.sources[1].retransmitCount=101;
  igmpHostRemoveSrcAddr(&list,0);
  /*@ assert count_2_0: list.numSources == 2; */
  /*@ assert item_2_0_0: list.sources[0].addr == 1 && list.sources[0].retransmitCount == 100; */
  /*@ assert item_2_0_1: list.sources[1].addr == 2 && list.sources[1].retransmitCount == 101; */
  /*@ assert tail_2_0: !\initialized(&list.sources[2]); */
 }
 {
  IgmpHostSrcAddrList list;
  list.numSources=2;
  list.sources[0].addr=1; list.sources[0].retransmitCount=100;
  list.sources[1].addr=2; list.sources[1].retransmitCount=101;
  igmpHostRemoveSrcAddr(&list,Frama_C_unsigned_long_long_interval(3,UINT32_MAX));
  /*@ assert count_2_3: list.numSources == 2; */
  /*@ assert item_2_3_0: list.sources[0].addr == 1 && list.sources[0].retransmitCount == 100; */
  /*@ assert item_2_3_1: list.sources[1].addr == 2 && list.sources[1].retransmitCount == 101; */
  /*@ assert tail_2_3: !\initialized(&list.sources[2]); */
 }
 {
  IgmpHostSrcAddrList list;
  list.numSources=3;
  list.sources[0].addr=1; list.sources[0].retransmitCount=100;
  list.sources[1].addr=2; list.sources[1].retransmitCount=101;
  list.sources[2].addr=3; list.sources[2].retransmitCount=102;
  igmpHostRemoveSrcAddr(&list,1);
  /*@ assert count_3_1: list.numSources == 2; */
  /*@ assert item_3_1_0: list.sources[0].addr == 2 && list.sources[0].retransmitCount == 101; */
  /*@ assert item_3_1_1: list.sources[1].addr == 3 && list.sources[1].retransmitCount == 102; */
  /*@ assert tail_3_1: !\initialized(&list.sources[3]); */
 }
 {
  IgmpHostSrcAddrList list;
  list.numSources=3;
  list.sources[0].addr=1; list.sources[0].retransmitCount=100;
  list.sources[1].addr=2; list.sources[1].retransmitCount=101;
  list.sources[2].addr=3; list.sources[2].retransmitCount=102;
  igmpHostRemoveSrcAddr(&list,2);
  /*@ assert count_3_2: list.numSources == 2; */
  /*@ assert item_3_2_0: list.sources[0].addr == 1 && list.sources[0].retransmitCount == 100; */
  /*@ assert item_3_2_1: list.sources[1].addr == 3 && list.sources[1].retransmitCount == 102; */
  /*@ assert tail_3_2: !\initialized(&list.sources[3]); */
 }
 {
  IgmpHostSrcAddrList list;
  list.numSources=3;
  list.sources[0].addr=1; list.sources[0].retransmitCount=100;
  list.sources[1].addr=2; list.sources[1].retransmitCount=101;
  list.sources[2].addr=3; list.sources[2].retransmitCount=102;
  igmpHostRemoveSrcAddr(&list,3);
  /*@ assert count_3_3: list.numSources == 2; */
  /*@ assert item_3_3_0: list.sources[0].addr == 1 && list.sources[0].retransmitCount == 100; */
  /*@ assert item_3_3_1: list.sources[1].addr == 2 && list.sources[1].retransmitCount == 101; */
  /*@ assert tail_3_3: !\initialized(&list.sources[3]); */
 }
 {
  IgmpHostSrcAddrList list;
  list.numSources=3;
  list.sources[0].addr=1; list.sources[0].retransmitCount=100;
  list.sources[1].addr=2; list.sources[1].retransmitCount=101;
  list.sources[2].addr=3; list.sources[2].retransmitCount=102;
  igmpHostRemoveSrcAddr(&list,0);
  /*@ assert count_3_0: list.numSources == 3; */
  /*@ assert item_3_0_0: list.sources[0].addr == 1 && list.sources[0].retransmitCount == 100; */
  /*@ assert item_3_0_1: list.sources[1].addr == 2 && list.sources[1].retransmitCount == 101; */
  /*@ assert item_3_0_2: list.sources[2].addr == 3 && list.sources[2].retransmitCount == 102; */
  /*@ assert tail_3_0: !\initialized(&list.sources[3]); */
 }
 {
  IgmpHostSrcAddrList list;
  list.numSources=3;
  list.sources[0].addr=1; list.sources[0].retransmitCount=100;
  list.sources[1].addr=2; list.sources[1].retransmitCount=101;
  list.sources[2].addr=3; list.sources[2].retransmitCount=102;
  igmpHostRemoveSrcAddr(&list,Frama_C_unsigned_long_long_interval(4,UINT32_MAX));
  /*@ assert count_3_4: list.numSources == 3; */
  /*@ assert item_3_4_0: list.sources[0].addr == 1 && list.sources[0].retransmitCount == 100; */
  /*@ assert item_3_4_1: list.sources[1].addr == 2 && list.sources[1].retransmitCount == 101; */
  /*@ assert item_3_4_2: list.sources[2].addr == 3 && list.sources[2].retransmitCount == 102; */
  /*@ assert tail_3_4: !\initialized(&list.sources[3]); */
 }
 {
  IgmpHostSrcAddrList list;
  list.numSources=4;
  list.sources[0].addr=1; list.sources[0].retransmitCount=100;
  list.sources[1].addr=2; list.sources[1].retransmitCount=101;
  list.sources[2].addr=3; list.sources[2].retransmitCount=102;
  list.sources[3].addr=4; list.sources[3].retransmitCount=103;
  igmpHostRemoveSrcAddr(&list,1);
  /*@ assert count_4_1: list.numSources == 3; */
  /*@ assert item_4_1_0: list.sources[0].addr == 2 && list.sources[0].retransmitCount == 101; */
  /*@ assert item_4_1_1: list.sources[1].addr == 3 && list.sources[1].retransmitCount == 102; */
  /*@ assert item_4_1_2: list.sources[2].addr == 4 && list.sources[2].retransmitCount == 103; */
 }
 {
  IgmpHostSrcAddrList list;
  list.numSources=4;
  list.sources[0].addr=1; list.sources[0].retransmitCount=100;
  list.sources[1].addr=2; list.sources[1].retransmitCount=101;
  list.sources[2].addr=3; list.sources[2].retransmitCount=102;
  list.sources[3].addr=4; list.sources[3].retransmitCount=103;
  igmpHostRemoveSrcAddr(&list,2);
  /*@ assert count_4_2: list.numSources == 3; */
  /*@ assert item_4_2_0: list.sources[0].addr == 1 && list.sources[0].retransmitCount == 100; */
  /*@ assert item_4_2_1: list.sources[1].addr == 3 && list.sources[1].retransmitCount == 102; */
  /*@ assert item_4_2_2: list.sources[2].addr == 4 && list.sources[2].retransmitCount == 103; */
 }
 {
  IgmpHostSrcAddrList list;
  list.numSources=4;
  list.sources[0].addr=1; list.sources[0].retransmitCount=100;
  list.sources[1].addr=2; list.sources[1].retransmitCount=101;
  list.sources[2].addr=3; list.sources[2].retransmitCount=102;
  list.sources[3].addr=4; list.sources[3].retransmitCount=103;
  igmpHostRemoveSrcAddr(&list,3);
  /*@ assert count_4_3: list.numSources == 3; */
  /*@ assert item_4_3_0: list.sources[0].addr == 1 && list.sources[0].retransmitCount == 100; */
  /*@ assert item_4_3_1: list.sources[1].addr == 2 && list.sources[1].retransmitCount == 101; */
  /*@ assert item_4_3_2: list.sources[2].addr == 4 && list.sources[2].retransmitCount == 103; */
 }
 {
  IgmpHostSrcAddrList list;
  list.numSources=4;
  list.sources[0].addr=1; list.sources[0].retransmitCount=100;
  list.sources[1].addr=2; list.sources[1].retransmitCount=101;
  list.sources[2].addr=3; list.sources[2].retransmitCount=102;
  list.sources[3].addr=4; list.sources[3].retransmitCount=103;
  igmpHostRemoveSrcAddr(&list,4);
  /*@ assert count_4_4: list.numSources == 3; */
  /*@ assert item_4_4_0: list.sources[0].addr == 1 && list.sources[0].retransmitCount == 100; */
  /*@ assert item_4_4_1: list.sources[1].addr == 2 && list.sources[1].retransmitCount == 101; */
  /*@ assert item_4_4_2: list.sources[2].addr == 3 && list.sources[2].retransmitCount == 102; */
 }
 {
  IgmpHostSrcAddrList list;
  list.numSources=4;
  list.sources[0].addr=1; list.sources[0].retransmitCount=100;
  list.sources[1].addr=2; list.sources[1].retransmitCount=101;
  list.sources[2].addr=3; list.sources[2].retransmitCount=102;
  list.sources[3].addr=4; list.sources[3].retransmitCount=103;
  igmpHostRemoveSrcAddr(&list,0);
  /*@ assert count_4_0: list.numSources == 4; */
  /*@ assert item_4_0_0: list.sources[0].addr == 1 && list.sources[0].retransmitCount == 100; */
  /*@ assert item_4_0_1: list.sources[1].addr == 2 && list.sources[1].retransmitCount == 101; */
  /*@ assert item_4_0_2: list.sources[2].addr == 3 && list.sources[2].retransmitCount == 102; */
  /*@ assert item_4_0_3: list.sources[3].addr == 4 && list.sources[3].retransmitCount == 103; */
 }
 {
  IgmpHostSrcAddrList list;
  list.numSources=4;
  list.sources[0].addr=1; list.sources[0].retransmitCount=100;
  list.sources[1].addr=2; list.sources[1].retransmitCount=101;
  list.sources[2].addr=3; list.sources[2].retransmitCount=102;
  list.sources[3].addr=4; list.sources[3].retransmitCount=103;
  igmpHostRemoveSrcAddr(&list,Frama_C_unsigned_long_long_interval(5,UINT32_MAX));
  /*@ assert count_4_5: list.numSources == 4; */
  /*@ assert item_4_5_0: list.sources[0].addr == 1 && list.sources[0].retransmitCount == 100; */
  /*@ assert item_4_5_1: list.sources[1].addr == 2 && list.sources[1].retransmitCount == 101; */
  /*@ assert item_4_5_2: list.sources[2].addr == 3 && list.sources[2].retransmitCount == 102; */
  /*@ assert item_4_5_3: list.sources[3].addr == 4 && list.sources[3].retransmitCount == 103; */
 }
 {
  IgmpHostSrcAddrList list;
  list.numSources=4;
  list.sources[0].addr=9;list.sources[0].retransmitCount=40;
  list.sources[1].addr=2;list.sources[1].retransmitCount=41;
  list.sources[2].addr=9;list.sources[2].retransmitCount=42;
  list.sources[3].addr=3;list.sources[3].retransmitCount=43;
  igmpHostRemoveSrcAddr(&list,9);
  /*@ assert first_duplicate: list.numSources == 3 && list.sources[0].addr == 2 && list.sources[1].addr == 9 && list.sources[2].addr == 3; */
  /*@ assert counters_move_with_addresses: list.sources[0].retransmitCount == 41 && list.sources[1].retransmitCount == 42 && list.sources[2].retransmitCount == 43; */
  /*@ assert old_last_unchanged: list.sources[3].addr == 3 && list.sources[3].retransmitCount == 43; */
 }
}
