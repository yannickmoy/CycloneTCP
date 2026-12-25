#include "igmp/igmp_host_misc.c"
#include <__fc_builtin.h>
#include <stdint.h>
void proofEvaGeneratedEntry(void) {
 IgmpHostSrcAddrList list;
 Ipv4Addr address = Frama_C_unsigned_long_long_interval(0, UINT32_MAX);
#if (IPV4_MAX_MULTICAST_SOURCES > 0)
 list.numSources = 0;
 int_t result = igmpHostFindSrcAddr(&list, address);
 /*@ assert empty: result == -1; */
 /*@ assert empty_address_unwritten: !\initialized(&list.sources[0].addr); */
 for(uint_t i = 0; i < IPV4_MAX_MULTICAST_SOURCES; i++)
   list.sources[i].addr = Frama_C_unsigned_long_long_interval(0, UINT32_MAX);
 list.numSources = Frama_C_interval(0, IPV4_MAX_MULTICAST_SOURCES);
 /* Each permitted count has its own call site in the four-source profile. */
 switch(list.numSources) {
 case 0: list.numSources = 0; igmpHostFindSrcAddr(&list, address); break;
 case 1: list.numSources = 1; igmpHostFindSrcAddr(&list, address); break;
 case 2: list.numSources = 2; igmpHostFindSrcAddr(&list, address); break;
 case 3: list.numSources = 3; igmpHostFindSrcAddr(&list, address); break;
 case 4: list.numSources = 4; igmpHostFindSrcAddr(&list, address); break;
 }
 list.numSources = IPV4_MAX_MULTICAST_SOURCES;
 for(uint_t i = 0; i < IPV4_MAX_MULTICAST_SOURCES; i++)
   list.sources[i].addr = i+1;
 result = igmpHostFindSrcAddr(&list, 0);
 /*@ assert absent: result == -1; */
 result = igmpHostFindSrcAddr(&list, IPV4_MAX_MULTICAST_SOURCES);
 /*@ assert last: result == IPV4_MAX_MULTICAST_SOURCES-1; */
 list.sources[0].addr = IPV4_MAX_MULTICAST_SOURCES;
 result = igmpHostFindSrcAddr(&list, IPV4_MAX_MULTICAST_SOURCES);
 /*@ assert first_duplicate: result == 0; */
 /*@ assert untouched_counter: !\initialized(&list.sources[0].retransmitCount); */
#else
 int_t result = igmpHostFindSrcAddr(NULL, address);
 /*@ assert disabled: result == -1; */
#endif
}
