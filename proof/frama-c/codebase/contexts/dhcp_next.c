#include "dhcp/dhcp_server_misc.c"
#include <__fc_builtin.h>
#include <stdint.h>
_Static_assert(DHCP_SERVER_MAX_CLIENTS==16 && IPV4_ADDR_LIST_SIZE==1,"Reviewed capacities");
void proofEvaGeneratedEntry(void) {
 DhcpServerContext context;NetInterface iface;Ipv4Addr output;error_t result;uint_t k;
 context.interface=&iface;iface.ipv4Context.addrList[0].state=IPV4_ADDR_STATE_INVALID;
 /*@ loop invariant 0<=k<=DHCP_SERVER_MAX_CLIENTS;
     loop invariant \forall integer j;0<=j<k ==> context.clientBinding[j].state==DHCP_SERVER_BINDING_STATE_NONE;
     loop invariant \forall integer j;0<=j<k ==> \initialized(&context.clientBinding[j].state);
     loop assigns k,context.clientBinding[0 .. DHCP_SERVER_MAX_CLIENTS-1].state;
     loop variant DHCP_SERVER_MAX_CLIENTS-k;
 */
 for(k=0;k<DHCP_SERVER_MAX_CLIENTS;k++)context.clientBinding[k].state=DHCP_SERVER_BINDING_STATE_NONE;
 Ipv4Addr address=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 context.ipAddrRangeMin=0;context.ipAddrRangeMax=UINT32_MAX;context.nextIpAddr=address;
 /*@ assert initial_candidate_available: dhcpInitialAddressAvailable(&context); */
 result=dhcpServerGetNextIpAddr(&context,&output);
 /*@ assert unused_pool_success: result==NO_ERROR && output==address && context.nextIpAddr==address; */
 /*@ assert inactive_host_address_unwritten: !\initialized(&iface.ipv4Context.addrList[0].addr); */
 /*@ assert unused_binding_address_unwritten: !\initialized(&context.clientBinding[1].ipAddr); */
 context.ipAddrRangeMin=HTONL(1);context.ipAddrRangeMax=HTONL(3);context.nextIpAddr=HTONL(1);
 context.clientBinding[0].state=DHCP_SERVER_BINDING_STATE_DECLINED;context.clientBinding[0].ipAddr=HTONL(1);
 result=dhcpServerGetNextIpAddr(&context,&output);
 /*@ assert skip_binding: result==NO_ERROR && output==HTONL(2) && context.nextIpAddr==HTONL(2); */
 iface.ipv4Context.addrList[0].state=IPV4_ADDR_STATE_TENTATIVE;iface.ipv4Context.addrList[0].addr=HTONL(2);
 result=dhcpServerGetNextIpAddr(&context,&output);
 /*@ assert skip_host: result==NO_ERROR && output==HTONL(3) && context.nextIpAddr==HTONL(3); */
 context.clientBinding[1].state=UINT32_MAX;context.clientBinding[1].ipAddr=HTONL(3);output=HTONL(99);
 result=dhcpServerGetNextIpAddr(&context,&output);
 /*@ assert exhausted: result==ERROR_NO_ADDRESS && output==HTONL(99) && context.nextIpAddr==HTONL(2); */
 context.clientBinding[1].state=DHCP_SERVER_BINDING_STATE_NONE;context.nextIpAddr=HTONL(3);
 result=dhcpServerGetNextIpAddr(&context,&context.nextIpAddr);
 /*@ assert next_alias: result==NO_ERROR && context.nextIpAddr==HTONL(3); */
 context.nextIpAddr=HTONL(3);
 result=dhcpServerGetNextIpAddr(&context,&context.ipAddrRangeMin);
 /*@ assert minimum_alias: result==NO_ERROR && context.ipAddrRangeMin==HTONL(3); */
 context.ipAddrRangeMin=HTONL(1);context.nextIpAddr=HTONL(3);
 result=dhcpServerGetNextIpAddr(&context,&context.clientBinding[0].ipAddr);
 /*@ assert binding_address_alias: result==NO_ERROR && context.clientBinding[0].ipAddr==HTONL(3); */
 context.clientBinding[0].state=DHCP_SERVER_BINDING_STATE_NONE;context.nextIpAddr=HTONL(1);
 result=dhcpServerGetNextIpAddr(&context,&iface.ipv4Context.addrList[0].addr);
 /*@ assert host_address_alias: result==NO_ERROR && iface.ipv4Context.addrList[0].addr==HTONL(1); */
 context.ipAddrRangeMin=HTONL(3);context.ipAddrRangeMax=HTONL(1);context.nextIpAddr=HTONL(0);output=HTONL(99);
 result=dhcpServerGetNextIpAddr(&context,&output);
 /*@ assert inverted_range: result==ERROR_NO_ADDRESS && output==HTONL(99); */
 /*@ assert parent_unwritten: !\initialized(&context.netContext); */
 /*@ assert callback_unwritten: !\initialized(&context.addOptionsCallback); */
}
