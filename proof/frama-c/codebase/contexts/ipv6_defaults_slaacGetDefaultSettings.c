#include "ipv6/slaac.c"
#include <__fc_builtin.h>
#include <stdint.h>
void proofEvaGeneratedEntry(void) {
 struct {uint32_t left;SlaacSettings settings;uint32_t right;} box;
 uint32_t marker=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);box.left=marker;box.right=marker;
 SlaacSettings *settings=&box.settings;
 /*@ assert unwritten_interface: !\initialized(&settings->interface); */
 /*@ assert unwritten_manualDnsConfig: !\initialized(&settings->manualDnsConfig); */
 /*@ assert unwritten_linkChangeEvent: !\initialized(&settings->linkChangeEvent); */
 /*@ assert unwritten_parseRouterAdvCallback: !\initialized(&settings->parseRouterAdvCallback); */
 slaacGetDefaultSettings(settings);
 /*@ assert default_interface: settings->interface==\null && \initialized(&settings->interface); */
 /*@ assert default_manualDnsConfig: settings->manualDnsConfig==FALSE && \initialized(&settings->manualDnsConfig); */
 /*@ assert default_linkChangeEvent: settings->linkChangeEvent==\null && \initialized(&settings->linkChangeEvent); */
 /*@ assert default_parseRouterAdvCallback: settings->parseRouterAdvCallback==\null && \initialized(&settings->parseRouterAdvCallback); */
 NetInterface interface;settings->interface=&interface+1;
 settings->manualDnsConfig=1;
 slaacGetDefaultSettings(settings);
 /*@ assert repeated_defaults: settings->interface==\null && settings->manualDnsConfig==FALSE && settings->linkChangeEvent==\null && settings->parseRouterAdvCallback==\null; */
 /*@ assert left_preserved: box.left==marker; */
 /*@ assert right_preserved: box.right==marker; */
 /*@ assert pointee_unwritten: !\initialized(&interface.id); */
}
