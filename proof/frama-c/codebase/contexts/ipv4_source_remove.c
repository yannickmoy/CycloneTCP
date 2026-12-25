#include "ipv4/ipv4_multicast.c"
#include <__fc_builtin.h>
#include <stdint.h>
void proofEvaGeneratedEntry(void) {
 Ipv4Addr value = Frama_C_unsigned_long_long_interval(0, UINT32_MAX);
 {
  Ipv4SrcAddrList list;
  list.numSources = 0;
  ipv4RemoveSrcAddr(&list, 0);
  /*@ assert count_0_0: list.numSources == 0; */
  /*@ assert tail_0_0: !\initialized(&list.sources[0]); */
 }
 {
  Ipv4SrcAddrList list;
  list.numSources = 0;
  ipv4RemoveSrcAddr(&list, Frama_C_unsigned_long_long_interval(1, UINT32_MAX));
  /*@ assert count_0_1: list.numSources == 0; */
  /*@ assert tail_0_1: !\initialized(&list.sources[0]); */
 }
 {
  Ipv4SrcAddrList list;
  list.numSources = 1;
  list.sources[0] = 1;
  ipv4RemoveSrcAddr(&list, 1);
  /*@ assert count_1_1: list.numSources == 0; */
  /*@ assert tail_1_1: !\initialized(&list.sources[1]); */
 }
 {
  Ipv4SrcAddrList list;
  list.numSources = 1;
  list.sources[0] = 1;
  ipv4RemoveSrcAddr(&list, 0);
  /*@ assert count_1_0: list.numSources == 1; */
  /*@ assert item_1_0_0: list.sources[0] == 1; */
  /*@ assert tail_1_0: !\initialized(&list.sources[1]); */
 }
 {
  Ipv4SrcAddrList list;
  list.numSources = 1;
  list.sources[0] = 1;
  ipv4RemoveSrcAddr(&list, Frama_C_unsigned_long_long_interval(2, UINT32_MAX));
  /*@ assert count_1_2: list.numSources == 1; */
  /*@ assert item_1_2_0: list.sources[0] == 1; */
  /*@ assert tail_1_2: !\initialized(&list.sources[1]); */
 }
 {
  Ipv4SrcAddrList list;
  list.numSources = 2;
  list.sources[0] = 1;
  list.sources[1] = 2;
  ipv4RemoveSrcAddr(&list, 1);
  /*@ assert count_2_1: list.numSources == 1; */
  /*@ assert item_2_1_0: list.sources[0] == 2; */
  /*@ assert tail_2_1: !\initialized(&list.sources[2]); */
 }
 {
  Ipv4SrcAddrList list;
  list.numSources = 2;
  list.sources[0] = 1;
  list.sources[1] = 2;
  ipv4RemoveSrcAddr(&list, 2);
  /*@ assert count_2_2: list.numSources == 1; */
  /*@ assert item_2_2_0: list.sources[0] == 1; */
  /*@ assert tail_2_2: !\initialized(&list.sources[2]); */
 }
 {
  Ipv4SrcAddrList list;
  list.numSources = 2;
  list.sources[0] = 1;
  list.sources[1] = 2;
  ipv4RemoveSrcAddr(&list, 0);
  /*@ assert count_2_0: list.numSources == 2; */
  /*@ assert item_2_0_0: list.sources[0] == 1; */
  /*@ assert item_2_0_1: list.sources[1] == 2; */
  /*@ assert tail_2_0: !\initialized(&list.sources[2]); */
 }
 {
  Ipv4SrcAddrList list;
  list.numSources = 2;
  list.sources[0] = 1;
  list.sources[1] = 2;
  ipv4RemoveSrcAddr(&list, Frama_C_unsigned_long_long_interval(3, UINT32_MAX));
  /*@ assert count_2_3: list.numSources == 2; */
  /*@ assert item_2_3_0: list.sources[0] == 1; */
  /*@ assert item_2_3_1: list.sources[1] == 2; */
  /*@ assert tail_2_3: !\initialized(&list.sources[2]); */
 }
 {
  Ipv4SrcAddrList list;
  list.numSources = 3;
  list.sources[0] = 1;
  list.sources[1] = 2;
  list.sources[2] = 3;
  ipv4RemoveSrcAddr(&list, 1);
  /*@ assert count_3_1: list.numSources == 2; */
  /*@ assert item_3_1_0: list.sources[0] == 2; */
  /*@ assert item_3_1_1: list.sources[1] == 3; */
  /*@ assert tail_3_1: !\initialized(&list.sources[3]); */
 }
 {
  Ipv4SrcAddrList list;
  list.numSources = 3;
  list.sources[0] = 1;
  list.sources[1] = 2;
  list.sources[2] = 3;
  ipv4RemoveSrcAddr(&list, 2);
  /*@ assert count_3_2: list.numSources == 2; */
  /*@ assert item_3_2_0: list.sources[0] == 1; */
  /*@ assert item_3_2_1: list.sources[1] == 3; */
  /*@ assert tail_3_2: !\initialized(&list.sources[3]); */
 }
 {
  Ipv4SrcAddrList list;
  list.numSources = 3;
  list.sources[0] = 1;
  list.sources[1] = 2;
  list.sources[2] = 3;
  ipv4RemoveSrcAddr(&list, 3);
  /*@ assert count_3_3: list.numSources == 2; */
  /*@ assert item_3_3_0: list.sources[0] == 1; */
  /*@ assert item_3_3_1: list.sources[1] == 2; */
  /*@ assert tail_3_3: !\initialized(&list.sources[3]); */
 }
 {
  Ipv4SrcAddrList list;
  list.numSources = 3;
  list.sources[0] = 1;
  list.sources[1] = 2;
  list.sources[2] = 3;
  ipv4RemoveSrcAddr(&list, 0);
  /*@ assert count_3_0: list.numSources == 3; */
  /*@ assert item_3_0_0: list.sources[0] == 1; */
  /*@ assert item_3_0_1: list.sources[1] == 2; */
  /*@ assert item_3_0_2: list.sources[2] == 3; */
  /*@ assert tail_3_0: !\initialized(&list.sources[3]); */
 }
 {
  Ipv4SrcAddrList list;
  list.numSources = 3;
  list.sources[0] = 1;
  list.sources[1] = 2;
  list.sources[2] = 3;
  ipv4RemoveSrcAddr(&list, Frama_C_unsigned_long_long_interval(4, UINT32_MAX));
  /*@ assert count_3_4: list.numSources == 3; */
  /*@ assert item_3_4_0: list.sources[0] == 1; */
  /*@ assert item_3_4_1: list.sources[1] == 2; */
  /*@ assert item_3_4_2: list.sources[2] == 3; */
  /*@ assert tail_3_4: !\initialized(&list.sources[3]); */
 }
 {
  Ipv4SrcAddrList list;
  list.numSources = 4;
  list.sources[0] = 1;
  list.sources[1] = 2;
  list.sources[2] = 3;
  list.sources[3] = 4;
  ipv4RemoveSrcAddr(&list, 1);
  /*@ assert count_4_1: list.numSources == 3; */
  /*@ assert item_4_1_0: list.sources[0] == 2; */
  /*@ assert item_4_1_1: list.sources[1] == 3; */
  /*@ assert item_4_1_2: list.sources[2] == 4; */
 }
 {
  Ipv4SrcAddrList list;
  list.numSources = 4;
  list.sources[0] = 1;
  list.sources[1] = 2;
  list.sources[2] = 3;
  list.sources[3] = 4;
  ipv4RemoveSrcAddr(&list, 2);
  /*@ assert count_4_2: list.numSources == 3; */
  /*@ assert item_4_2_0: list.sources[0] == 1; */
  /*@ assert item_4_2_1: list.sources[1] == 3; */
  /*@ assert item_4_2_2: list.sources[2] == 4; */
 }
 {
  Ipv4SrcAddrList list;
  list.numSources = 4;
  list.sources[0] = 1;
  list.sources[1] = 2;
  list.sources[2] = 3;
  list.sources[3] = 4;
  ipv4RemoveSrcAddr(&list, 3);
  /*@ assert count_4_3: list.numSources == 3; */
  /*@ assert item_4_3_0: list.sources[0] == 1; */
  /*@ assert item_4_3_1: list.sources[1] == 2; */
  /*@ assert item_4_3_2: list.sources[2] == 4; */
 }
 {
  Ipv4SrcAddrList list;
  list.numSources = 4;
  list.sources[0] = 1;
  list.sources[1] = 2;
  list.sources[2] = 3;
  list.sources[3] = 4;
  ipv4RemoveSrcAddr(&list, 4);
  /*@ assert count_4_4: list.numSources == 3; */
  /*@ assert item_4_4_0: list.sources[0] == 1; */
  /*@ assert item_4_4_1: list.sources[1] == 2; */
  /*@ assert item_4_4_2: list.sources[2] == 3; */
 }
 {
  Ipv4SrcAddrList list;
  list.numSources = 4;
  list.sources[0] = 1;
  list.sources[1] = 2;
  list.sources[2] = 3;
  list.sources[3] = 4;
  ipv4RemoveSrcAddr(&list, 0);
  /*@ assert count_4_0: list.numSources == 4; */
  /*@ assert item_4_0_0: list.sources[0] == 1; */
  /*@ assert item_4_0_1: list.sources[1] == 2; */
  /*@ assert item_4_0_2: list.sources[2] == 3; */
  /*@ assert item_4_0_3: list.sources[3] == 4; */
 }
 {
  Ipv4SrcAddrList list;
  list.numSources = 4;
  list.sources[0] = 1;
  list.sources[1] = 2;
  list.sources[2] = 3;
  list.sources[3] = 4;
  ipv4RemoveSrcAddr(&list, Frama_C_unsigned_long_long_interval(5, UINT32_MAX));
  /*@ assert count_4_5: list.numSources == 4; */
  /*@ assert item_4_5_0: list.sources[0] == 1; */
  /*@ assert item_4_5_1: list.sources[1] == 2; */
  /*@ assert item_4_5_2: list.sources[2] == 3; */
  /*@ assert item_4_5_3: list.sources[3] == 4; */
 }
 {
  Ipv4SrcAddrList list;
  list.numSources = 4;
  list.sources[0] = 9; list.sources[1] = 2; list.sources[2] = 9; list.sources[3] = 3;
  ipv4RemoveSrcAddr(&list, 9);
  /*@ assert first_duplicate: list.numSources == 3 && list.sources[0] == 2 && list.sources[1] == 9 && list.sources[2] == 3; */
 }
}
