#include "ipv4/ipv4_misc.c"
#include <__fc_builtin.h>
#include <stdint.h>
void proofEvaGeneratedEntry(void) {
 Ipv4Addr address=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 uint_t scope=ipv4GetAddrScope(address);
 /*@ assert exact: scope==(((address & IPV4_LOOPBACK_MASK)==IPV4_LOOPBACK_PREFIX)?IPV4_ADDR_SCOPE_INTERFACE_LOCAL:(address==IPV4_BROADCAST_ADDR || (address & IPV4_MULTICAST_LNCB_MASK)==IPV4_MULTICAST_LNCB_PREFIX || (address & IPV4_LINK_LOCAL_MASK)==IPV4_LINK_LOCAL_PREFIX)?IPV4_ADDR_SCOPE_LINK_LOCAL:IPV4_ADDR_SCOPE_GLOBAL); */
 /*@ assert range: IPV4_ADDR_SCOPE_INTERFACE_LOCAL<=scope<=IPV4_ADDR_SCOPE_GLOBAL; */
 scope=ipv4GetAddrScope(IPV4_ADDR(127,255,255,255));
 /*@ assert loopback: scope==IPV4_ADDR_SCOPE_INTERFACE_LOCAL; */
 scope=ipv4GetAddrScope(IPV4_ADDR(224,0,0,255));
 /*@ assert local_multicast: scope==IPV4_ADDR_SCOPE_LINK_LOCAL; */
 scope=ipv4GetAddrScope(IPV4_ADDR(224,0,1,0));
 /*@ assert global_multicast: scope==IPV4_ADDR_SCOPE_GLOBAL; */
 scope=ipv4GetAddrScope(IPV4_ADDR(169,254,0,0));
 /*@ assert link_local: scope==IPV4_ADDR_SCOPE_LINK_LOCAL; */
 scope=ipv4GetAddrScope(IPV4_BROADCAST_ADDR);
 /*@ assert broadcast: scope==IPV4_ADDR_SCOPE_LINK_LOCAL; */
 scope=ipv4GetAddrScope(IPV4_UNSPECIFIED_ADDR);
 /*@ assert zero: scope==IPV4_ADDR_SCOPE_GLOBAL; */
}
