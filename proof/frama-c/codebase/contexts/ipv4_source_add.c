#include "ipv4/ipv4_multicast.c"
#include <__fc_builtin.h>
#include <stdint.h>
void proofEvaGeneratedEntry(void) {
 Ipv4Addr value = Frama_C_unsigned_long_long_interval(0, UINT32_MAX);
 {
  Ipv4SrcAddrList list;
  list.numSources = 0;
  {
   error_t error = ipv4AddSrcAddr(&list, value);
   /*@ assert appended_0: error == NO_ERROR && list.numSources == 1; */
   /*@ assert appended_value_0: list.sources[0] == value; */
   /*@ assert tail_unwritten_0: !\initialized(&list.sources[1]); */
  }
 }
 {
  Ipv4SrcAddrList list;
  list.numSources = 1;
  list.sources[0] = 1;
  if(value == 1) {
   error_t error = ipv4AddSrcAddr(&list, value);
   /*@ assert duplicate_1_0: error == NO_ERROR && list.numSources == 1; */
  }
  else if(value == 0) {
   error_t error = ipv4AddSrcAddr(&list, value);
   /*@ assert appended_1_zero: error == NO_ERROR && list.numSources == 2; */
   /*@ assert appended_value_1_zero: list.sources[1] == value; */
   /*@ assert tail_unwritten_1_zero: !\initialized(&list.sources[2]); */
  }
  else if(value > 1) {
   error_t error = ipv4AddSrcAddr(&list, value);
   /*@ assert appended_1_high: error == NO_ERROR && list.numSources == 2; */
   /*@ assert appended_value_1_high: list.sources[1] == value; */
   /*@ assert tail_unwritten_1_high: !\initialized(&list.sources[2]); */
  }
  /*@ assert prefix_preserved_1: list.sources[0] == 1; */
 }
 {
  Ipv4SrcAddrList list;
  list.numSources = 2;
  list.sources[0] = 1;
  list.sources[1] = 2;
  if(value == 1) {
   error_t error = ipv4AddSrcAddr(&list, value);
   /*@ assert duplicate_2_0: error == NO_ERROR && list.numSources == 2; */
  }
  else if(value == 2) {
   error_t error = ipv4AddSrcAddr(&list, value);
   /*@ assert duplicate_2_1: error == NO_ERROR && list.numSources == 2; */
  }
  else if(value == 0) {
   error_t error = ipv4AddSrcAddr(&list, value);
   /*@ assert appended_2_zero: error == NO_ERROR && list.numSources == 3; */
   /*@ assert appended_value_2_zero: list.sources[2] == value; */
   /*@ assert tail_unwritten_2_zero: !\initialized(&list.sources[3]); */
  }
  else if(value > 2) {
   error_t error = ipv4AddSrcAddr(&list, value);
   /*@ assert appended_2_high: error == NO_ERROR && list.numSources == 3; */
   /*@ assert appended_value_2_high: list.sources[2] == value; */
   /*@ assert tail_unwritten_2_high: !\initialized(&list.sources[3]); */
  }
  /*@ assert prefix_preserved_2: list.sources[0] == 1 && list.sources[1] == 2; */
 }
 {
  Ipv4SrcAddrList list;
  list.numSources = 3;
  list.sources[0] = 1;
  list.sources[1] = 2;
  list.sources[2] = 3;
  if(value == 1) {
   error_t error = ipv4AddSrcAddr(&list, value);
   /*@ assert duplicate_3_0: error == NO_ERROR && list.numSources == 3; */
  }
  else if(value == 2) {
   error_t error = ipv4AddSrcAddr(&list, value);
   /*@ assert duplicate_3_1: error == NO_ERROR && list.numSources == 3; */
  }
  else if(value == 3) {
   error_t error = ipv4AddSrcAddr(&list, value);
   /*@ assert duplicate_3_2: error == NO_ERROR && list.numSources == 3; */
  }
  else if(value == 0) {
   error_t error = ipv4AddSrcAddr(&list, value);
   /*@ assert appended_3_zero: error == NO_ERROR && list.numSources == 4; */
   /*@ assert appended_value_3_zero: list.sources[3] == value; */
  }
  else if(value > 3) {
   error_t error = ipv4AddSrcAddr(&list, value);
   /*@ assert appended_3_high: error == NO_ERROR && list.numSources == 4; */
   /*@ assert appended_value_3_high: list.sources[3] == value; */
  }
  /*@ assert prefix_preserved_3: list.sources[0] == 1 && list.sources[1] == 2 && list.sources[2] == 3; */
 }
 {
  Ipv4SrcAddrList list;
  list.numSources = 4;
  list.sources[0] = 1;
  list.sources[1] = 2;
  list.sources[2] = 3;
  list.sources[3] = 4;
  if(value == 1) {
   error_t error = ipv4AddSrcAddr(&list, value);
   /*@ assert duplicate_4_0: error == NO_ERROR && list.numSources == 4; */
  }
  else if(value == 2) {
   error_t error = ipv4AddSrcAddr(&list, value);
   /*@ assert duplicate_4_1: error == NO_ERROR && list.numSources == 4; */
  }
  else if(value == 3) {
   error_t error = ipv4AddSrcAddr(&list, value);
   /*@ assert duplicate_4_2: error == NO_ERROR && list.numSources == 4; */
  }
  else if(value == 4) {
   error_t error = ipv4AddSrcAddr(&list, value);
   /*@ assert duplicate_4_3: error == NO_ERROR && list.numSources == 4; */
  }
  else if(value == 0) {
   error_t error = ipv4AddSrcAddr(&list, value);
   /*@ assert full_zero: error == ERROR_OUT_OF_RESOURCES && list.numSources == 4; */
  }
  else if(value > 4) {
   error_t error = ipv4AddSrcAddr(&list, value);
   /*@ assert full_high: error == ERROR_OUT_OF_RESOURCES && list.numSources == 4; */
  }
  /*@ assert prefix_preserved_4: list.sources[0] == 1 && list.sources[1] == 2 && list.sources[2] == 3 && list.sources[3] == 4; */
 }
}
