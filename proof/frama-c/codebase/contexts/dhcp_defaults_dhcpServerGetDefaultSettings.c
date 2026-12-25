#include "dhcp/dhcp_server.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
_Static_assert(sizeof(uint_t)==4 && (uint_t)-1>0 && sizeof(Ipv4Addr)==4,"Reviewed DHCP server layout");
extern void proof_addOptionsCallback(DhcpServerContext *,DhcpMessage *,size_t *,DhcpMessageType);
extern error_t proof_parseOptionsCallback(DhcpServerContext *,const DhcpMessage *,size_t,DhcpMessageType);
void proofEvaGeneratedEntry(void) {
 struct {uint32_t left;DhcpServerSettings settings;uint32_t right;} envelope;
 uint32_t marker=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);envelope.left=marker;envelope.right=marker;
 DhcpServerSettings *settings=&envelope.settings;
 /*@ assert interface_unwritten: !\initialized(&settings->interface); */
 /*@ assert callback_unwritten: !\initialized(&settings->addOptionsCallback); */
 dhcpServerGetDefaultSettings(settings);
 /*@ assert default_interface: settings->interface==\null && \initialized(&settings->interface); */
 /*@ assert default_ipAddrIndex: settings->ipAddrIndex==0 && \initialized(&settings->ipAddrIndex); */
 /*@ assert default_rapidCommit: settings->rapidCommit==FALSE && \initialized(&settings->rapidCommit); */
 /*@ assert default_leaseTime: settings->leaseTime==DHCP_SERVER_DEFAULT_LEASE_TIME && \initialized(&settings->leaseTime); */
 /*@ assert default_ipAddrRangeMin: settings->ipAddrRangeMin==IPV4_UNSPECIFIED_ADDR && \initialized(&settings->ipAddrRangeMin); */
 /*@ assert default_ipAddrRangeMax: settings->ipAddrRangeMax==IPV4_UNSPECIFIED_ADDR && \initialized(&settings->ipAddrRangeMax); */
 /*@ assert default_subnetMask: settings->subnetMask==IPV4_UNSPECIFIED_ADDR && \initialized(&settings->subnetMask); */
 /*@ assert default_defaultGateway: settings->defaultGateway==IPV4_UNSPECIFIED_ADDR && \initialized(&settings->defaultGateway); */
 /*@ assert default_addOptionsCallback: settings->addOptionsCallback==\null && \initialized(&settings->addOptionsCallback); */
 /*@ assert default_parseOptionsCallback: settings->parseOptionsCallback==\null && \initialized(&settings->parseOptionsCallback); */
 /*@ assert default_dns: (\forall integer k;0<=k<DHCP_SERVER_MAX_DNS_SERVERS ==> settings->dnsServer[k]==IPV4_UNSPECIFIED_ADDR) && \initialized(settings->dnsServer+(0 .. DHCP_SERVER_MAX_DNS_SERVERS-1)); */
 NetInterface interface;settings->interface=&interface+1;
 settings->ipAddrIndex=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 settings->rapidCommit=Frama_C_interval(INT_MIN,INT_MAX);
 settings->leaseTime=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 settings->ipAddrRangeMin=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 settings->ipAddrRangeMax=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 settings->subnetMask=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 settings->defaultGateway=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 settings->addOptionsCallback=proof_addOptionsCallback;
 settings->parseOptionsCallback=proof_parseOptionsCallback;
 uint_t k;
 /*@ loop invariant 0<=k<=DHCP_SERVER_MAX_DNS_SERVERS;
     loop assigns k,settings->dnsServer[0 .. DHCP_SERVER_MAX_DNS_SERVERS-1],Frama_C_entropy_source;
     loop variant DHCP_SERVER_MAX_DNS_SERVERS-k;
 */
 for(k=0;k<DHCP_SERVER_MAX_DNS_SERVERS;k++)settings->dnsServer[k]=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 dhcpServerGetDefaultSettings(settings);
 /*@ assert repeated_defaults: settings->interface==\null && settings->ipAddrIndex==0 && settings->rapidCommit==FALSE && settings->leaseTime==DHCP_SERVER_DEFAULT_LEASE_TIME && settings->ipAddrRangeMin==IPV4_UNSPECIFIED_ADDR && settings->ipAddrRangeMax==IPV4_UNSPECIFIED_ADDR && settings->subnetMask==IPV4_UNSPECIFIED_ADDR && settings->defaultGateway==IPV4_UNSPECIFIED_ADDR && settings->addOptionsCallback==\null && settings->parseOptionsCallback==\null; */
 /*@ assert repeated_dns: \forall integer k;0<=k<DHCP_SERVER_MAX_DNS_SERVERS ==> settings->dnsServer[k]==IPV4_UNSPECIFIED_ADDR; */
 /*@ assert left_preserved: envelope.left==marker; */
 /*@ assert right_preserved: envelope.right==marker; */
 /*@ assert pointee_unwritten: !\initialized(&interface.id); */
}
