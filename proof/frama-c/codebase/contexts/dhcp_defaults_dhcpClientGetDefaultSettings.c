#include "dhcp/dhcp_client.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
_Static_assert(sizeof(uint_t)==4 && (uint_t)-1>0 && sizeof(DhcpState)==4 && (DhcpState)-1>0 && sizeof(systime_t)==4 && (systime_t)-1>0,"Reviewed DHCP scalar layout");
extern void proof_addOptionsCallback(DhcpClientContext *,DhcpMessage *,size_t *,DhcpMessageType);
extern error_t proof_parseOptionsCallback(DhcpClientContext *,const DhcpMessage *,size_t,DhcpMessageType);
extern void proof_timeoutEvent(DhcpClientContext *,NetInterface *);
extern void proof_linkChangeEvent(DhcpClientContext *,NetInterface *,bool_t);
extern void proof_stateChangeEvent(DhcpClientContext *,NetInterface *,DhcpState);
void proofEvaGeneratedEntry(void) {
 struct {uint32_t left;DhcpClientSettings settings;uint32_t right;} envelope;
 uint32_t marker=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);envelope.left=marker;envelope.right=marker;
 DhcpClientSettings *settings=&envelope.settings;
 /*@ assert interface_unwritten: !\initialized(&settings->interface); */
 /*@ assert callback_unwritten: !\initialized(&settings->addOptionsCallback); */
 dhcpClientGetDefaultSettings(settings);
 /*@ assert default_interface: settings->interface==\null && \initialized(&settings->interface); */
 /*@ assert default_ipAddrIndex: settings->ipAddrIndex==0 && \initialized(&settings->ipAddrIndex); */
 /*@ assert default_rapidCommit: settings->rapidCommit==FALSE && \initialized(&settings->rapidCommit); */
 /*@ assert default_manualDnsConfig: settings->manualDnsConfig==FALSE && \initialized(&settings->manualDnsConfig); */
 /*@ assert default_timeout: settings->timeout==0 && \initialized(&settings->timeout); */
 /*@ assert default_timeoutEvent: settings->timeoutEvent==\null && \initialized(&settings->timeoutEvent); */
 /*@ assert default_linkChangeEvent: settings->linkChangeEvent==\null && \initialized(&settings->linkChangeEvent); */
 /*@ assert default_stateChangeEvent: settings->stateChangeEvent==\null && \initialized(&settings->stateChangeEvent); */
 /*@ assert default_addOptionsCallback: settings->addOptionsCallback==\null && \initialized(&settings->addOptionsCallback); */
 /*@ assert default_parseOptionsCallback: settings->parseOptionsCallback==\null && \initialized(&settings->parseOptionsCallback); */
 NetInterface interface;settings->interface=&interface+1;
 settings->ipAddrIndex=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 settings->rapidCommit=Frama_C_interval(INT_MIN,INT_MAX);
 settings->manualDnsConfig=Frama_C_interval(INT_MIN,INT_MAX);
 settings->timeout=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 settings->timeoutEvent=proof_timeoutEvent;
 settings->linkChangeEvent=proof_linkChangeEvent;
 settings->stateChangeEvent=proof_stateChangeEvent;
 settings->addOptionsCallback=proof_addOptionsCallback;
 settings->parseOptionsCallback=proof_parseOptionsCallback;
 dhcpClientGetDefaultSettings(settings);
 /*@ assert repeated_defaults: settings->interface==\null && settings->ipAddrIndex==0 && settings->rapidCommit==FALSE && settings->manualDnsConfig==FALSE && settings->timeout==0 && settings->timeoutEvent==\null && settings->linkChangeEvent==\null && settings->stateChangeEvent==\null && settings->addOptionsCallback==\null && settings->parseOptionsCallback==\null; */
 /*@ assert left_preserved: envelope.left==marker; */
 /*@ assert right_preserved: envelope.right==marker; */
 /*@ assert pointee_unwritten: !\initialized(&interface.id); */
}
