#include "ipv4/ipv4_multicast.c"
#include <__fc_builtin.h>
#include <stdint.h>
void proofEvaGeneratedEntry(void) {
 {
  Ipv4SrcAddrList a, b;
  a.numSources = 0; b.numSources = 0;
  ipv4CompareSrcAddrLists(&a, &b);
 }
 {
  Ipv4SrcAddrList a, b;
  a.numSources = 0; b.numSources = 1;
  ipv4CompareSrcAddrLists(&a, &b);
 }
 {
  Ipv4SrcAddrList a, b;
  a.numSources = 0; b.numSources = 2;
  ipv4CompareSrcAddrLists(&a, &b);
 }
 {
  Ipv4SrcAddrList a, b;
  a.numSources = 0; b.numSources = 3;
  ipv4CompareSrcAddrLists(&a, &b);
 }
 {
  Ipv4SrcAddrList a, b;
  a.numSources = 0; b.numSources = 4;
  ipv4CompareSrcAddrLists(&a, &b);
 }
 {
  Ipv4SrcAddrList a, b;
  a.numSources = 1; b.numSources = 0;
  ipv4CompareSrcAddrLists(&a, &b);
 }
 {
  Ipv4SrcAddrList a, b;
  a.numSources = 1; b.numSources = 1;
  a.sources[0] = Frama_C_unsigned_long_long_interval(0, UINT32_MAX);
  b.sources[0] = Frama_C_unsigned_long_long_interval(0, UINT32_MAX);
  ipv4CompareSrcAddrLists(&a, &b);
 }
 {
  Ipv4SrcAddrList a, b;
  a.numSources = 1; b.numSources = 2;
  ipv4CompareSrcAddrLists(&a, &b);
 }
 {
  Ipv4SrcAddrList a, b;
  a.numSources = 1; b.numSources = 3;
  ipv4CompareSrcAddrLists(&a, &b);
 }
 {
  Ipv4SrcAddrList a, b;
  a.numSources = 1; b.numSources = 4;
  ipv4CompareSrcAddrLists(&a, &b);
 }
 {
  Ipv4SrcAddrList a, b;
  a.numSources = 2; b.numSources = 0;
  ipv4CompareSrcAddrLists(&a, &b);
 }
 {
  Ipv4SrcAddrList a, b;
  a.numSources = 2; b.numSources = 1;
  ipv4CompareSrcAddrLists(&a, &b);
 }
 {
  Ipv4SrcAddrList a, b;
  a.numSources = 2; b.numSources = 2;
  a.sources[0] = Frama_C_unsigned_long_long_interval(0, UINT32_MAX);
  b.sources[0] = Frama_C_unsigned_long_long_interval(0, UINT32_MAX);
  a.sources[1] = Frama_C_unsigned_long_long_interval(0, UINT32_MAX);
  b.sources[1] = Frama_C_unsigned_long_long_interval(0, UINT32_MAX);
  ipv4CompareSrcAddrLists(&a, &b);
 }
 {
  Ipv4SrcAddrList a, b;
  a.numSources = 2; b.numSources = 3;
  ipv4CompareSrcAddrLists(&a, &b);
 }
 {
  Ipv4SrcAddrList a, b;
  a.numSources = 2; b.numSources = 4;
  ipv4CompareSrcAddrLists(&a, &b);
 }
 {
  Ipv4SrcAddrList a, b;
  a.numSources = 3; b.numSources = 0;
  ipv4CompareSrcAddrLists(&a, &b);
 }
 {
  Ipv4SrcAddrList a, b;
  a.numSources = 3; b.numSources = 1;
  ipv4CompareSrcAddrLists(&a, &b);
 }
 {
  Ipv4SrcAddrList a, b;
  a.numSources = 3; b.numSources = 2;
  ipv4CompareSrcAddrLists(&a, &b);
 }
 {
  Ipv4SrcAddrList a, b;
  a.numSources = 3; b.numSources = 3;
  a.sources[0] = Frama_C_unsigned_long_long_interval(0, UINT32_MAX);
  b.sources[0] = Frama_C_unsigned_long_long_interval(0, UINT32_MAX);
  a.sources[1] = Frama_C_unsigned_long_long_interval(0, UINT32_MAX);
  b.sources[1] = Frama_C_unsigned_long_long_interval(0, UINT32_MAX);
  a.sources[2] = Frama_C_unsigned_long_long_interval(0, UINT32_MAX);
  b.sources[2] = Frama_C_unsigned_long_long_interval(0, UINT32_MAX);
  ipv4CompareSrcAddrLists(&a, &b);
 }
 {
  Ipv4SrcAddrList a, b;
  a.numSources = 3; b.numSources = 4;
  ipv4CompareSrcAddrLists(&a, &b);
 }
 {
  Ipv4SrcAddrList a, b;
  a.numSources = 4; b.numSources = 0;
  ipv4CompareSrcAddrLists(&a, &b);
 }
 {
  Ipv4SrcAddrList a, b;
  a.numSources = 4; b.numSources = 1;
  ipv4CompareSrcAddrLists(&a, &b);
 }
 {
  Ipv4SrcAddrList a, b;
  a.numSources = 4; b.numSources = 2;
  ipv4CompareSrcAddrLists(&a, &b);
 }
 {
  Ipv4SrcAddrList a, b;
  a.numSources = 4; b.numSources = 3;
  ipv4CompareSrcAddrLists(&a, &b);
 }
 {
  Ipv4SrcAddrList a, b;
  a.numSources = 4; b.numSources = 4;
  a.sources[0] = Frama_C_unsigned_long_long_interval(0, UINT32_MAX);
  b.sources[0] = Frama_C_unsigned_long_long_interval(0, UINT32_MAX);
  a.sources[1] = Frama_C_unsigned_long_long_interval(0, UINT32_MAX);
  b.sources[1] = Frama_C_unsigned_long_long_interval(0, UINT32_MAX);
  a.sources[2] = Frama_C_unsigned_long_long_interval(0, UINT32_MAX);
  b.sources[2] = Frama_C_unsigned_long_long_interval(0, UINT32_MAX);
  a.sources[3] = Frama_C_unsigned_long_long_interval(0, UINT32_MAX);
  b.sources[3] = Frama_C_unsigned_long_long_interval(0, UINT32_MAX);
  ipv4CompareSrcAddrLists(&a, &b);
 }
 {
  Ipv4SrcAddrList a, b;
  a.numSources = UINT32_MAX; b.numSources = 0;
  bool_t result = ipv4CompareSrcAddrLists(&a, &b);
  /*@ assert unequal_large: result == FALSE; */
  /*@ assert inactive_unwritten: !\initialized(&a.sources[0]); */
  a.numSources = 0;
  result = ipv4CompareSrcAddrLists(&a, &b);
  /*@ assert empty: result == TRUE; */
  /*@ assert empty_unwritten: !\initialized(&b.sources[0]); */
  a.numSources = 4;
  /*@ loop invariant 0 <= i <= 4;
      loop assigns i, a.sources[0 .. 3], Frama_C_entropy_source;
      loop variant 4-i;
  */
  for(uint_t i = 0; i < 4; i++) a.sources[i] = Frama_C_unsigned_long_long_interval(0, UINT32_MAX);
  result = ipv4CompareSrcAddrLists(&a, &a);
  /*@ assert self: result == TRUE; */
  a.numSources = 2; b.numSources = 2;
  a.sources[0] = 1; a.sources[1] = 1;
  b.sources[0] = 1; b.sources[1] = 2;
  result = ipv4CompareSrcAddrLists(&a, &b);
  /*@ assert duplicate_forward: result == TRUE; */
  result = ipv4CompareSrcAddrLists(&b, &a);
  /*@ assert duplicate_reverse: result == FALSE; */
  a.sources[0] = 2;
  result = ipv4CompareSrcAddrLists(&a, &b);
  /*@ assert reordered: result == TRUE; */
  a.numSources = 1; a.sources[0] = 1;
  b.sources[0] = 1; b.sources[1] = 1;
  result = ipv4CompareSrcAddrLists(&a, &b);
  /*@ assert duplicate_cardinality: result == FALSE; */
  /*@ assert unchanged: a.sources[0] == 1 && b.sources[0] == 1 && b.sources[1] == 1; */
 }
}
