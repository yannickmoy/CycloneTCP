#include "igmp/igmp_host_misc.c"
#include <__fc_builtin.h>
#include <stdint.h>
void proofEvaGeneratedEntry(void) {
 Ipv4Addr value=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 {
  IgmpHostSrcAddrList list;
  list.numSources=0;
  if(value == 0) {
   error_t error=igmpHostAddSrcAddr(&list,value);
   /*@ assert appended_0_0: error == NO_ERROR && list.numSources == 1; */
   /*@ assert appended_value_0_0: list.sources[0].addr == value; */
   /*@ assert appended_counter_0_0: list.sources[0].retransmitCount == IGMP_ROBUSTNESS_VARIABLE; */
   /*@ assert tail_unwritten_0_0: !\initialized(&list.sources[1].addr) && !\initialized(&list.sources[1].retransmitCount); */
  }
  else if(value > 0) {
   error_t error=igmpHostAddSrcAddr(&list,value);
   /*@ assert appended_0_1: error == NO_ERROR && list.numSources == 1; */
   /*@ assert appended_value_0_1: list.sources[0].addr == value; */
   /*@ assert appended_counter_0_1: list.sources[0].retransmitCount == IGMP_ROBUSTNESS_VARIABLE; */
   /*@ assert tail_unwritten_0_1: !\initialized(&list.sources[1].addr) && !\initialized(&list.sources[1].retransmitCount); */
  }
 }
 {
  IgmpHostSrcAddrList list;
  list.numSources=1;
  list.sources[0].addr=1;
  if(value == 1) {
   error_t error=igmpHostAddSrcAddr(&list,value);
   /*@ assert duplicate_1_0: error == NO_ERROR && list.numSources == 1; */
   /*@ assert duplicate_count_unwritten_1_0: !\initialized(&list.sources[0].retransmitCount); */
  }
  else if(value == 0) {
   error_t error=igmpHostAddSrcAddr(&list,value);
   /*@ assert appended_1_0: error == NO_ERROR && list.numSources == 2; */
   /*@ assert appended_value_1_0: list.sources[1].addr == value; */
   /*@ assert appended_counter_1_0: list.sources[1].retransmitCount == IGMP_ROBUSTNESS_VARIABLE; */
   /*@ assert tail_unwritten_1_0: !\initialized(&list.sources[2].addr) && !\initialized(&list.sources[2].retransmitCount); */
  }
  else if(value > 1) {
   error_t error=igmpHostAddSrcAddr(&list,value);
   /*@ assert appended_1_1: error == NO_ERROR && list.numSources == 2; */
   /*@ assert appended_value_1_1: list.sources[1].addr == value; */
   /*@ assert appended_counter_1_1: list.sources[1].retransmitCount == IGMP_ROBUSTNESS_VARIABLE; */
   /*@ assert tail_unwritten_1_1: !\initialized(&list.sources[2].addr) && !\initialized(&list.sources[2].retransmitCount); */
  }
  /*@ assert prefix_preserved_1: list.sources[0].addr == 1 && !\initialized(&list.sources[0].retransmitCount); */
 }
 {
  IgmpHostSrcAddrList list;
  list.numSources=2;
  list.sources[0].addr=1;
  list.sources[1].addr=2;
  if(value == 1) {
   error_t error=igmpHostAddSrcAddr(&list,value);
   /*@ assert duplicate_2_0: error == NO_ERROR && list.numSources == 2; */
   /*@ assert duplicate_count_unwritten_2_0: !\initialized(&list.sources[0].retransmitCount); */
  }
  else if(value == 2) {
   error_t error=igmpHostAddSrcAddr(&list,value);
   /*@ assert duplicate_2_1: error == NO_ERROR && list.numSources == 2; */
   /*@ assert duplicate_count_unwritten_2_1: !\initialized(&list.sources[1].retransmitCount); */
  }
  else if(value == 0) {
   error_t error=igmpHostAddSrcAddr(&list,value);
   /*@ assert appended_2_0: error == NO_ERROR && list.numSources == 3; */
   /*@ assert appended_value_2_0: list.sources[2].addr == value; */
   /*@ assert appended_counter_2_0: list.sources[2].retransmitCount == IGMP_ROBUSTNESS_VARIABLE; */
   /*@ assert tail_unwritten_2_0: !\initialized(&list.sources[3].addr) && !\initialized(&list.sources[3].retransmitCount); */
  }
  else if(value > 2) {
   error_t error=igmpHostAddSrcAddr(&list,value);
   /*@ assert appended_2_1: error == NO_ERROR && list.numSources == 3; */
   /*@ assert appended_value_2_1: list.sources[2].addr == value; */
   /*@ assert appended_counter_2_1: list.sources[2].retransmitCount == IGMP_ROBUSTNESS_VARIABLE; */
   /*@ assert tail_unwritten_2_1: !\initialized(&list.sources[3].addr) && !\initialized(&list.sources[3].retransmitCount); */
  }
  /*@ assert prefix_preserved_2: list.sources[0].addr == 1 && !\initialized(&list.sources[0].retransmitCount) && list.sources[1].addr == 2 && !\initialized(&list.sources[1].retransmitCount); */
 }
 {
  IgmpHostSrcAddrList list;
  list.numSources=3;
  list.sources[0].addr=1;
  list.sources[1].addr=2;
  list.sources[2].addr=3;
  if(value == 1) {
   error_t error=igmpHostAddSrcAddr(&list,value);
   /*@ assert duplicate_3_0: error == NO_ERROR && list.numSources == 3; */
   /*@ assert duplicate_count_unwritten_3_0: !\initialized(&list.sources[0].retransmitCount); */
  }
  else if(value == 2) {
   error_t error=igmpHostAddSrcAddr(&list,value);
   /*@ assert duplicate_3_1: error == NO_ERROR && list.numSources == 3; */
   /*@ assert duplicate_count_unwritten_3_1: !\initialized(&list.sources[1].retransmitCount); */
  }
  else if(value == 3) {
   error_t error=igmpHostAddSrcAddr(&list,value);
   /*@ assert duplicate_3_2: error == NO_ERROR && list.numSources == 3; */
   /*@ assert duplicate_count_unwritten_3_2: !\initialized(&list.sources[2].retransmitCount); */
  }
  else if(value == 0) {
   error_t error=igmpHostAddSrcAddr(&list,value);
   /*@ assert appended_3_0: error == NO_ERROR && list.numSources == 4; */
   /*@ assert appended_value_3_0: list.sources[3].addr == value; */
   /*@ assert appended_counter_3_0: list.sources[3].retransmitCount == IGMP_ROBUSTNESS_VARIABLE; */
  }
  else if(value > 3) {
   error_t error=igmpHostAddSrcAddr(&list,value);
   /*@ assert appended_3_1: error == NO_ERROR && list.numSources == 4; */
   /*@ assert appended_value_3_1: list.sources[3].addr == value; */
   /*@ assert appended_counter_3_1: list.sources[3].retransmitCount == IGMP_ROBUSTNESS_VARIABLE; */
  }
  /*@ assert prefix_preserved_3: list.sources[0].addr == 1 && !\initialized(&list.sources[0].retransmitCount) && list.sources[1].addr == 2 && !\initialized(&list.sources[1].retransmitCount) && list.sources[2].addr == 3 && !\initialized(&list.sources[2].retransmitCount); */
 }
 {
  IgmpHostSrcAddrList list;
  list.numSources=4;
  list.sources[0].addr=1;
  list.sources[1].addr=2;
  list.sources[2].addr=3;
  list.sources[3].addr=4;
  if(value == 1) {
   error_t error=igmpHostAddSrcAddr(&list,value);
   /*@ assert duplicate_4_0: error == NO_ERROR && list.numSources == 4; */
   /*@ assert duplicate_count_unwritten_4_0: !\initialized(&list.sources[0].retransmitCount); */
  }
  else if(value == 2) {
   error_t error=igmpHostAddSrcAddr(&list,value);
   /*@ assert duplicate_4_1: error == NO_ERROR && list.numSources == 4; */
   /*@ assert duplicate_count_unwritten_4_1: !\initialized(&list.sources[1].retransmitCount); */
  }
  else if(value == 3) {
   error_t error=igmpHostAddSrcAddr(&list,value);
   /*@ assert duplicate_4_2: error == NO_ERROR && list.numSources == 4; */
   /*@ assert duplicate_count_unwritten_4_2: !\initialized(&list.sources[2].retransmitCount); */
  }
  else if(value == 4) {
   error_t error=igmpHostAddSrcAddr(&list,value);
   /*@ assert duplicate_4_3: error == NO_ERROR && list.numSources == 4; */
   /*@ assert duplicate_count_unwritten_4_3: !\initialized(&list.sources[3].retransmitCount); */
  }
  else if(value == 0) {
   error_t error=igmpHostAddSrcAddr(&list,value);
   /*@ assert full_0: error == ERROR_OUT_OF_RESOURCES && list.numSources == 4; */
  }
  else if(value > 4) {
   error_t error=igmpHostAddSrcAddr(&list,value);
   /*@ assert full_1: error == ERROR_OUT_OF_RESOURCES && list.numSources == 4; */
  }
  /*@ assert prefix_preserved_4: list.sources[0].addr == 1 && !\initialized(&list.sources[0].retransmitCount) && list.sources[1].addr == 2 && !\initialized(&list.sources[1].retransmitCount) && list.sources[2].addr == 3 && !\initialized(&list.sources[2].retransmitCount) && list.sources[3].addr == 4 && !\initialized(&list.sources[3].retransmitCount); */
 }
}
