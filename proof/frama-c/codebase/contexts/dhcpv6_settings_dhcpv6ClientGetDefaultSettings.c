#include "dhcpv6/dhcpv6_client.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
void proofEvaGeneratedEntry(void) {
 struct {uint32_t left;Dhcpv6ClientSettings settings;uint32_t right;} box;
 uint32_t marker=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);box.left=marker;box.right=marker;
 Dhcpv6ClientSettings *settings=&box.settings;
 /*@ assert unwritten_interface: !\initialized(&settings->interface); */
 /*@ assert unwritten_rapidCommit: !\initialized(&settings->rapidCommit); */
 /*@ assert unwritten_manualDnsConfig: !\initialized(&settings->manualDnsConfig); */
 /*@ assert unwritten_timeout: !\initialized(&settings->timeout); */
 /*@ assert unwritten_timeoutEvent: !\initialized(&settings->timeoutEvent); */
 /*@ assert unwritten_linkChangeEvent: !\initialized(&settings->linkChangeEvent); */
 /*@ assert unwritten_stateChangeEvent: !\initialized(&settings->stateChangeEvent); */
 /*@ assert unwritten_addOptionsCallback: !\initialized(&settings->addOptionsCallback); */
 /*@ assert unwritten_parseOptionsCallback: !\initialized(&settings->parseOptionsCallback); */
 dhcpv6ClientGetDefaultSettings(settings);
 /*@ assert default_interface: settings->interface==\null && \initialized(&settings->interface); */
 /*@ assert default_rapidCommit: settings->rapidCommit==FALSE && \initialized(&settings->rapidCommit); */
 /*@ assert default_manualDnsConfig: settings->manualDnsConfig==FALSE && \initialized(&settings->manualDnsConfig); */
 /*@ assert default_timeout: settings->timeout==0 && \initialized(&settings->timeout); */
 /*@ assert default_timeoutEvent: settings->timeoutEvent==\null && \initialized(&settings->timeoutEvent); */
 /*@ assert default_linkChangeEvent: settings->linkChangeEvent==\null && \initialized(&settings->linkChangeEvent); */
 /*@ assert default_stateChangeEvent: settings->stateChangeEvent==\null && \initialized(&settings->stateChangeEvent); */
 /*@ assert default_addOptionsCallback: settings->addOptionsCallback==\null && \initialized(&settings->addOptionsCallback); */
 /*@ assert default_parseOptionsCallback: settings->parseOptionsCallback==\null && \initialized(&settings->parseOptionsCallback); */
 NetInterface interface;settings->interface=&interface+1;settings->rapidCommit=INT_MIN;settings->manualDnsConfig=INT_MAX;settings->timeout=UINT32_MAX;
 dhcpv6ClientGetDefaultSettings(settings);
 /*@ assert repeated_defaults: settings->interface==\null && settings->rapidCommit==FALSE && settings->manualDnsConfig==FALSE && settings->timeout==0 && settings->timeoutEvent==\null && settings->linkChangeEvent==\null && settings->stateChangeEvent==\null && settings->addOptionsCallback==\null && settings->parseOptionsCallback==\null; */
 /*@ assert left_preserved: box.left==marker; */
 /*@ assert right_preserved: box.right==marker; */
 /*@ assert pointee_unwritten: !\initialized(&interface.id); */
}
