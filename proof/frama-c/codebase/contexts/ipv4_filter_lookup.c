#include "ipv4/ipv4_multicast.c"
#include <__fc_builtin.h>
#include <stdint.h>
void proofEvaGeneratedEntry(void) {
 NetInterface interface;
 Ipv4Addr value = Frama_C_unsigned_long_long_interval(0, UINT32_MAX);
 for(uint_t i = 0; i < IPV4_MULTICAST_FILTER_SIZE; i++)
   interface.ipv4Context.multicastFilter[i].addr = Frama_C_unsigned_long_long_interval(0, UINT32_MAX);
 ipv4FindMulticastFilterEntry(&interface, value);
 for(uint_t i = 0; i < IPV4_MULTICAST_FILTER_SIZE; i++) interface.ipv4Context.multicastFilter[i].addr = i+1;
 Ipv4FilterEntry *entry = ipv4FindMulticastFilterEntry(&interface, 0);
 /*@ assert absent: entry == \null; */
 entry = ipv4FindMulticastFilterEntry(&interface, IPV4_MULTICAST_FILTER_SIZE);
 /*@ assert last: entry == &interface.ipv4Context.multicastFilter[IPV4_MULTICAST_FILTER_SIZE-1]; */
 interface.ipv4Context.multicastFilter[0].addr = IPV4_MULTICAST_FILTER_SIZE;
 entry = ipv4FindMulticastFilterEntry(&interface, IPV4_MULTICAST_FILTER_SIZE);
 /*@ assert first_duplicate: entry == &interface.ipv4Context.multicastFilter[0]; */
 interface.ipv4Context.multicastFilter[0].addr = 0;
 entry = ipv4FindMulticastFilterEntry(&interface, 0);
 /*@ assert zero_address: entry == &interface.ipv4Context.multicastFilter[0]; */
 /*@ assert untouched_count: !\initialized(&interface.ipv4Context.multicastFilter[0].anySourceRefCount); */
 /*@ assert untouched_sources: !\initialized(&interface.ipv4Context.multicastFilter[0].srcFilter.numSources); */
 /*@ assert untouched_context: !\initialized(&interface.netContext); */
}
