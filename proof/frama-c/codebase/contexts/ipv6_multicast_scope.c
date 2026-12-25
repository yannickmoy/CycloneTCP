#include "ipv6/ipv6_misc.c"
#include <__fc_builtin.h>
void proofEvaGeneratedEntry(void) {
 Ipv6Addr ip;
 ip.b[1]=Frama_C_interval(0,255);
 uint_t scope=ipv6GetMulticastAddrScope(&ip);
 /*@ assert bounds: 0 <= scope <= 14; */
 /*@ assert first_byte_unwritten: !\initialized(&ip.b[0]); */
 /*@ assert last_byte_unwritten: !\initialized(&ip.b[15]); */
 ip.b[1]=15; scope=ipv6GetMulticastAddrScope(&ip);
 /*@ assert reserved_low: scope == 14; */
 ip.b[1]=255; scope=ipv6GetMulticastAddrScope(&ip);
 /*@ assert reserved_high: scope == 14; */
 ip.b[1]=14; scope=ipv6GetMulticastAddrScope(&ip);
 /*@ assert global: scope == 14; */
 ip.b[1]=0; scope=ipv6GetMulticastAddrScope(&ip);
 /*@ assert zero: scope == 0; */
}
