#include "ipv4/ipv4_multicast.c"
#include <__fc_builtin.h>
#include <stdint.h>
void proofEvaGeneratedEntry(void) {
 Ipv4SrcAddrList list;
 Ipv4Addr address = Frama_C_unsigned_long_long_interval(0, UINT32_MAX);
#if (IPV4_MAX_MULTICAST_SOURCES > 0)
 list.numSources = 0;
 int_t result = ipv4FindSrcAddr(&list, address);
 /*@ assert empty: result == -1; */
 /*@ assert empty_address_unwritten: !\initialized(&list.sources[0]); */
 for(uint_t i = 0; i < IPV4_MAX_MULTICAST_SOURCES; i++)
   list.sources[i] = Frama_C_unsigned_long_long_interval(0, UINT32_MAX);
 list.numSources = Frama_C_interval(0, IPV4_MAX_MULTICAST_SOURCES);
 /* Each permitted count has its own call site in the four-source profile. */
 switch(list.numSources) {
 case 0: list.numSources = 0; ipv4FindSrcAddr(&list, address); break;
 case 1: list.numSources = 1; ipv4FindSrcAddr(&list, address); break;
 case 2: list.numSources = 2; ipv4FindSrcAddr(&list, address); break;
 case 3: list.numSources = 3; ipv4FindSrcAddr(&list, address); break;
 case 4: list.numSources = 4; ipv4FindSrcAddr(&list, address); break;
 }
 list.numSources = IPV4_MAX_MULTICAST_SOURCES;
 for(uint_t i = 0; i < IPV4_MAX_MULTICAST_SOURCES; i++)
   list.sources[i] = i+1;
 result = ipv4FindSrcAddr(&list, 0);
 /*@ assert absent: result == -1; */
 result = ipv4FindSrcAddr(&list, IPV4_MAX_MULTICAST_SOURCES);
 /*@ assert last: result == IPV4_MAX_MULTICAST_SOURCES-1; */
 list.sources[0] = IPV4_MAX_MULTICAST_SOURCES;
 result = ipv4FindSrcAddr(&list, IPV4_MAX_MULTICAST_SOURCES);
 /*@ assert first_duplicate: result == 0; */
 /*@ assert count_preserved: list.numSources == IPV4_MAX_MULTICAST_SOURCES; */
#else
 int_t result = ipv4FindSrcAddr(NULL, address);
 /*@ assert disabled: result == -1; */
#endif
}
