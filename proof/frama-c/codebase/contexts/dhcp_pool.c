#include "dhcp/dhcp_server_misc.c"
#include <__fc_builtin.h>
#include <stdint.h>
_Static_assert(IPV4_ADDR_LIST_SIZE==1 && sizeof(Ipv4Addr)==4 && (Ipv4Addr)-1>0 && sizeof(Ipv4AddrState)==4 && (Ipv4AddrState)-1>0,"Reviewed address table and scalar layout");
void proofEvaGeneratedEntry(void) {
 DhcpServerContext context;NetInterface iface;bool_t result;
 context.interface=&iface;context.ipAddrRangeMin=HTONL(0);context.ipAddrRangeMax=HTONL(UINT32_MAX);
 iface.ipv4Context.addrList[0].state=IPV4_ADDR_STATE_INVALID;
 Ipv4Addr address=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 result=dhcpServerIsIpAddrInPool(&context,address);
 /*@ assert inactive_accepts: result==TRUE; */
 /*@ assert inactive_address_unwritten: !\initialized(&iface.ipv4Context.addrList[0].addr); */
 Ipv4AddrState state=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 iface.ipv4Context.addrList[0].state=state;iface.ipv4Context.addrList[0].addr=address;
 result=dhcpServerIsIpAddrInPool(&context,address);
 /*@ assert matching_state: (result==TRUE) <==> state==IPV4_ADDR_STATE_INVALID; */
 iface.ipv4Context.addrList[0].addr=address^1U;
 /*@ assert flipped_low_bit: ((address^1U)&1U)!=(address&1U); */
 /*@ assert differing_address: (uint32_t)(address^1U)!=address; */
 result=dhcpServerIsIpAddrInPool(&context,address);
 /*@ assert nonmatching_accepts: result==TRUE; */
 /*@ assert state_preserved: iface.ipv4Context.addrList[0].state==state; */
 /*@ assert address_preserved: iface.ipv4Context.addrList[0].addr==(address^1U); */
 context.ipAddrRangeMin=HTONL(0x10203040U);context.ipAddrRangeMax=HTONL(0xa0b0c0d0U);
 result=dhcpServerIsIpAddrInPool(&context,address);
 /*@ assert arbitrary_range: (result==TRUE) <==> ((uint32_t)NTOHL(address)>=0x10203040 && (uint32_t)NTOHL(address)<=0xa0b0c0d0); */
 context.ipAddrRangeMin=HTONL(0xf0000000U);context.ipAddrRangeMax=HTONL(0x01000000U);context.interface=&iface+1;
 result=dhcpServerIsIpAddrInPool(&context,address);
 /*@ assert inverted_range: result==FALSE; */
 DhcpServerContext below;NetInterface unwritten;below.interface=&unwritten+1;below.ipAddrRangeMin=HTONL(0x10203040U);
 result=dhcpServerIsIpAddrInPool(&below,HTONL(0x01000000U));
 /*@ assert short_circuit_below: result==FALSE; */
 /*@ assert maximum_unwritten: !\initialized(&below.ipAddrRangeMax); */
 below.interface=NULL;below.ipAddrRangeMax=HTONL(0xa0b0c0d0U);
 result=dhcpServerIsIpAddrInPool(&below,HTONL(0xf0000000U));
 /*@ assert above_null_interface: result==FALSE; */
 /*@ assert interface_unwritten: !\initialized(&unwritten.id); */
 /*@ assert network_parent_unwritten: !\initialized(&context.netContext); */
 /*@ assert callback_unwritten: !\initialized(&context.addOptionsCallback); */
}
