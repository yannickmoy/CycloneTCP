#include "ipv4/ipv4_multicast.c"
#include <__fc_builtin.h>
#include <stdint.h>
void proofEvaGeneratedEntry(void) {
 Ipv4FilterEntry entry;
 ipv4DeleteMulticastFilterEntry(&entry);
 /*@ assert cleared: entry.addr == IPV4_UNSPECIFIED_ADDR; */
 /*@ assert initialized_addr: \initialized(&entry.addr); */
 /*@ assert untouched_count: !\initialized(&entry.anySourceRefCount); */
 entry.addr = Frama_C_unsigned_long_long_interval(0, UINT32_MAX);
 entry.anySourceRefCount = Frama_C_unsigned_long_long_interval(0, UINT32_MAX);
 uint_t oldCount = entry.anySourceRefCount;
 ipv4DeleteMulticastFilterEntry(&entry);
 /*@ assert arbitrary_cleared: entry.addr == IPV4_UNSPECIFIED_ADDR; */
 /*@ assert count_preserved: entry.anySourceRefCount == oldCount; */
}
