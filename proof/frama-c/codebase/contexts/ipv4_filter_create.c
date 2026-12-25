#include "ipv4/ipv4_multicast.c"
#include <__fc_builtin.h>
#include <stdint.h>
void proofEvaGeneratedEntry(void) {
 Ipv4Addr value = Frama_C_unsigned_long_long_interval(0, UINT32_MAX);
 {
  NetInterface interface;
  interface.ipv4Context.multicastFilter[0].addr = 0;
  interface.ipv4Context.multicastFilter[1].addr = 2;
  interface.ipv4Context.multicastFilter[2].addr = 3;
  interface.ipv4Context.multicastFilter[3].addr = 4;
  Ipv4FilterEntry *entry = ipv4CreateMulticastFilterEntry(&interface, value);
  /*@ assert selected_0: entry == &interface.ipv4Context.multicastFilter[0]; */
  /*@ assert value_0_addr: interface.ipv4Context.multicastFilter[0].addr == value; */
  /*@ assert value_0_anySourceRefCount: interface.ipv4Context.multicastFilter[0].anySourceRefCount == 0; */
  /*@ assert value_0_macFilterConfigured: interface.ipv4Context.multicastFilter[0].macFilterConfigured == FALSE; */
  /*@ assert value_0_srcFilterMode: interface.ipv4Context.multicastFilter[0].srcFilterMode == IP_FILTER_MODE_INCLUDE; */
  /*@ assert value_0_srcFilter_numSources: interface.ipv4Context.multicastFilter[0].srcFilter.numSources == 0; */
  /*@ assert other_unwritten_0: !\initialized(&interface.ipv4Context.multicastFilter[1].anySourceRefCount); */
  /*@ assert source_array_unwritten_0: !\initialized(&interface.ipv4Context.multicastFilter[0].srcFilter.sources[0]); */
  /*@ assert other_address_0_1: interface.ipv4Context.multicastFilter[1].addr == 2; */
  /*@ assert other_address_0_2: interface.ipv4Context.multicastFilter[2].addr == 3; */
  /*@ assert other_address_0_3: interface.ipv4Context.multicastFilter[3].addr == 4; */
  /*@ assert untouched_context_0: !\initialized(&interface.netContext); */
 }
 {
  NetInterface interface;
  interface.ipv4Context.multicastFilter[0].addr = 1;
  interface.ipv4Context.multicastFilter[1].addr = 0;
  interface.ipv4Context.multicastFilter[2].addr = 3;
  interface.ipv4Context.multicastFilter[3].addr = 4;
  Ipv4FilterEntry *entry = ipv4CreateMulticastFilterEntry(&interface, value);
  /*@ assert selected_1: entry == &interface.ipv4Context.multicastFilter[1]; */
  /*@ assert value_1_addr: interface.ipv4Context.multicastFilter[1].addr == value; */
  /*@ assert value_1_anySourceRefCount: interface.ipv4Context.multicastFilter[1].anySourceRefCount == 0; */
  /*@ assert value_1_macFilterConfigured: interface.ipv4Context.multicastFilter[1].macFilterConfigured == FALSE; */
  /*@ assert value_1_srcFilterMode: interface.ipv4Context.multicastFilter[1].srcFilterMode == IP_FILTER_MODE_INCLUDE; */
  /*@ assert value_1_srcFilter_numSources: interface.ipv4Context.multicastFilter[1].srcFilter.numSources == 0; */
  /*@ assert other_unwritten_1: !\initialized(&interface.ipv4Context.multicastFilter[2].anySourceRefCount); */
  /*@ assert source_array_unwritten_1: !\initialized(&interface.ipv4Context.multicastFilter[1].srcFilter.sources[0]); */
  /*@ assert other_address_1_0: interface.ipv4Context.multicastFilter[0].addr == 1; */
  /*@ assert other_address_1_2: interface.ipv4Context.multicastFilter[2].addr == 3; */
  /*@ assert other_address_1_3: interface.ipv4Context.multicastFilter[3].addr == 4; */
  /*@ assert untouched_context_1: !\initialized(&interface.netContext); */
 }
 {
  NetInterface interface;
  interface.ipv4Context.multicastFilter[0].addr = 1;
  interface.ipv4Context.multicastFilter[1].addr = 2;
  interface.ipv4Context.multicastFilter[2].addr = 0;
  interface.ipv4Context.multicastFilter[3].addr = 4;
  Ipv4FilterEntry *entry = ipv4CreateMulticastFilterEntry(&interface, value);
  /*@ assert selected_2: entry == &interface.ipv4Context.multicastFilter[2]; */
  /*@ assert value_2_addr: interface.ipv4Context.multicastFilter[2].addr == value; */
  /*@ assert value_2_anySourceRefCount: interface.ipv4Context.multicastFilter[2].anySourceRefCount == 0; */
  /*@ assert value_2_macFilterConfigured: interface.ipv4Context.multicastFilter[2].macFilterConfigured == FALSE; */
  /*@ assert value_2_srcFilterMode: interface.ipv4Context.multicastFilter[2].srcFilterMode == IP_FILTER_MODE_INCLUDE; */
  /*@ assert value_2_srcFilter_numSources: interface.ipv4Context.multicastFilter[2].srcFilter.numSources == 0; */
  /*@ assert other_unwritten_2: !\initialized(&interface.ipv4Context.multicastFilter[3].anySourceRefCount); */
  /*@ assert source_array_unwritten_2: !\initialized(&interface.ipv4Context.multicastFilter[2].srcFilter.sources[0]); */
  /*@ assert other_address_2_0: interface.ipv4Context.multicastFilter[0].addr == 1; */
  /*@ assert other_address_2_1: interface.ipv4Context.multicastFilter[1].addr == 2; */
  /*@ assert other_address_2_3: interface.ipv4Context.multicastFilter[3].addr == 4; */
  /*@ assert untouched_context_2: !\initialized(&interface.netContext); */
 }
 {
  NetInterface interface;
  interface.ipv4Context.multicastFilter[0].addr = 1;
  interface.ipv4Context.multicastFilter[1].addr = 2;
  interface.ipv4Context.multicastFilter[2].addr = 3;
  interface.ipv4Context.multicastFilter[3].addr = 0;
  Ipv4FilterEntry *entry = ipv4CreateMulticastFilterEntry(&interface, value);
  /*@ assert selected_3: entry == &interface.ipv4Context.multicastFilter[3]; */
  /*@ assert value_3_addr: interface.ipv4Context.multicastFilter[3].addr == value; */
  /*@ assert value_3_anySourceRefCount: interface.ipv4Context.multicastFilter[3].anySourceRefCount == 0; */
  /*@ assert value_3_macFilterConfigured: interface.ipv4Context.multicastFilter[3].macFilterConfigured == FALSE; */
  /*@ assert value_3_srcFilterMode: interface.ipv4Context.multicastFilter[3].srcFilterMode == IP_FILTER_MODE_INCLUDE; */
  /*@ assert value_3_srcFilter_numSources: interface.ipv4Context.multicastFilter[3].srcFilter.numSources == 0; */
  /*@ assert other_unwritten_3: !\initialized(&interface.ipv4Context.multicastFilter[0].anySourceRefCount); */
  /*@ assert source_array_unwritten_3: !\initialized(&interface.ipv4Context.multicastFilter[3].srcFilter.sources[0]); */
  /*@ assert other_address_3_0: interface.ipv4Context.multicastFilter[0].addr == 1; */
  /*@ assert other_address_3_1: interface.ipv4Context.multicastFilter[1].addr == 2; */
  /*@ assert other_address_3_2: interface.ipv4Context.multicastFilter[2].addr == 3; */
  /*@ assert untouched_context_3: !\initialized(&interface.netContext); */
 }
 {
  NetInterface interface;
  interface.ipv4Context.multicastFilter[0].addr = 1;
  interface.ipv4Context.multicastFilter[1].addr = 2;
  interface.ipv4Context.multicastFilter[2].addr = 3;
  interface.ipv4Context.multicastFilter[3].addr = 4;
  Ipv4FilterEntry *entry = ipv4CreateMulticastFilterEntry(&interface, value);
  /*@ assert full: entry == \null; */
  /*@ assert full_metadata_unwritten: !\initialized(&interface.ipv4Context.multicastFilter[0].anySourceRefCount); */
  /*@ assert untouched_context_4: !\initialized(&interface.netContext); */
 }
 {
  NetInterface interface;
  for(uint_t i = 0; i < IPV4_MULTICAST_FILTER_SIZE; i++) interface.ipv4Context.multicastFilter[i].addr = 0;
  Ipv4FilterEntry *entry = ipv4CreateMulticastFilterEntry(&interface, 0);
  /*@ assert first_zero: entry == &interface.ipv4Context.multicastFilter[0] && entry->addr == 0; */
 }
}
