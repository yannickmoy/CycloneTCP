#include "dhcp/dhcp_client_misc.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
void proofEvaGeneratedEntry(void) {
 struct {uint32_t left; NetInterface interface; uint32_t right;} box;
 NetInterface *interface=&box.interface;
 DhcpClientContext context;
 uint_t index=Frama_C_interval(0,IPV4_ADDR_LIST_SIZE-1);
 uint32_t marker=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 bool_t manual=Frama_C_interval(INT_MIN,INT_MAX);
 box.left=marker;box.right=marker;
 context.interface=interface;context.ipAddrIndex=index;context.manualDnsConfig=0;
 /*@ assert old_addr_unwritten: !\initialized(&interface->ipv4Context.addrList[index].addr); */
 /*@ assert dns_unwritten: !\initialized(interface->ipv4Context.dnsServerList+(0 .. IPV4_DNS_SERVER_LIST_SIZE-1)); */
 dhcpClientResetConfig(&context);
 /*@ assert reset_addr: interface->ipv4Context.addrList[index].addr==0 && \initialized(&interface->ipv4Context.addrList[index].addr); */
 /*@ assert reset_mask: interface->ipv4Context.addrList[index].subnetMask==0 && \initialized(&interface->ipv4Context.addrList[index].subnetMask); */
 /*@ assert reset_gateway: interface->ipv4Context.addrList[index].defaultGateway==0 && \initialized(&interface->ipv4Context.addrList[index].defaultGateway); */
 /*@ assert reset_state: interface->ipv4Context.addrList[index].state==IPV4_ADDR_STATE_INVALID && \initialized(&interface->ipv4Context.addrList[index].state); */
 /*@ assert automatic_dns: \forall integer k; 0<=k<IPV4_DNS_SERVER_LIST_SIZE ==> interface->ipv4Context.dnsServerList[k]==0; */
 /*@ assert automatic_dns_init: \initialized(interface->ipv4Context.dnsServerList+(0 .. IPV4_DNS_SERVER_LIST_SIZE-1)); */
 /*@ assert conflict_unwritten: !\initialized(&interface->ipv4Context.addrList[index].conflict); */
 /*@ assert other_addresses_unwritten: \forall integer k; 0<=k<IPV4_ADDR_LIST_SIZE && k!=index ==> !\initialized(&interface->ipv4Context.addrList[k].addr); */
#if IPV4_DNS_SERVER_LIST_SIZE != 2
#error Caller uses the recorded two DNS slots
#endif
 interface->ipv4Context.dnsServerList[0]=marker;
 interface->ipv4Context.dnsServerList[1]=~marker;
 if(manual != 0) {
  context.manualDnsConfig=manual;
  interface->ipv4Context.addrList[index].addr=marker;
  dhcpClientResetConfig(&context);
  /*@ assert manual_addr: interface->ipv4Context.addrList[index].addr==0; */
  /*@ assert manual_dns_first: interface->ipv4Context.dnsServerList[0]==marker; */
  /*@ assert manual_dns_second: interface->ipv4Context.dnsServerList[1]==(uint32_t)~marker; */
  /*@ assert manual_flag: context.manualDnsConfig==manual; */
 }
 /*@ assert left_preserved: box.left==marker; */
 /*@ assert right_preserved: box.right==marker; */
 /*@ assert metadata_preserved: context.interface==interface && context.ipAddrIndex==index; */
 /*@ assert unrelated_context_unwritten: !\initialized(&context.running); */
 /*@ assert interface_id_unwritten: !\initialized(&interface->id); */
 NetInterface second;
 context.interface=&second;context.manualDnsConfig=-1;
 dhcpClientResetConfig(&context);
 /*@ assert manual_unwritten_dns: !\initialized(second.ipv4Context.dnsServerList+(0 .. IPV4_DNS_SERVER_LIST_SIZE-1)); */
 /*@ assert manual_unwritten_first: !\initialized(&second.ipv4Context.dnsServerList[0]); */
 /*@ assert manual_unwritten_second: !\initialized(&second.ipv4Context.dnsServerList[1]); */
 /*@ assert second_addr: second.ipv4Context.addrList[index].addr==0; */
}
