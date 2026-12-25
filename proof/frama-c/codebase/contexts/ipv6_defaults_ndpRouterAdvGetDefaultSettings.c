#include "ipv6/ndp_router_adv.c"
#include <__fc_builtin.h>
#include <stdint.h>
void proofEvaGeneratedEntry(void) {
 struct {uint32_t left;NdpRouterAdvSettings settings;uint32_t right;} box;
 uint32_t marker=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);box.left=marker;box.right=marker;
 NdpRouterAdvSettings *settings=&box.settings;
 /*@ assert unwritten_interface: !\initialized(&settings->interface); */
 /*@ assert unwritten_maxRtrAdvInterval: !\initialized(&settings->maxRtrAdvInterval); */
 /*@ assert unwritten_minRtrAdvInterval: !\initialized(&settings->minRtrAdvInterval); */
 /*@ assert unwritten_curHopLimit: !\initialized(&settings->curHopLimit); */
 /*@ assert unwritten_managedFlag: !\initialized(&settings->managedFlag); */
 /*@ assert unwritten_otherConfigFlag: !\initialized(&settings->otherConfigFlag); */
 /*@ assert unwritten_homeAgentFlag: !\initialized(&settings->homeAgentFlag); */
 /*@ assert unwritten_preference: !\initialized(&settings->preference); */
 /*@ assert unwritten_proxyFlag: !\initialized(&settings->proxyFlag); */
 /*@ assert unwritten_defaultLifetime: !\initialized(&settings->defaultLifetime); */
 /*@ assert unwritten_reachableTime: !\initialized(&settings->reachableTime); */
 /*@ assert unwritten_retransTimer: !\initialized(&settings->retransTimer); */
 /*@ assert unwritten_linkMtu: !\initialized(&settings->linkMtu); */
 /*@ assert unwritten_prefixList: !\initialized(&settings->prefixList); */
 /*@ assert unwritten_prefixListLength: !\initialized(&settings->prefixListLength); */
 /*@ assert unwritten_routeList: !\initialized(&settings->routeList); */
 /*@ assert unwritten_routeListLength: !\initialized(&settings->routeListLength); */
 /*@ assert unwritten_contextList: !\initialized(&settings->contextList); */
 /*@ assert unwritten_contextListLength: !\initialized(&settings->contextListLength); */
 /*@ assert unwritten_addOptionsCallback: !\initialized(&settings->addOptionsCallback); */
 ndpRouterAdvGetDefaultSettings(settings);
 /*@ assert default_interface: settings->interface==\null && \initialized(&settings->interface); */
 /*@ assert default_maxRtrAdvInterval: settings->maxRtrAdvInterval==NDP_MAX_RTR_ADVERT_INTERVAL && \initialized(&settings->maxRtrAdvInterval); */
 /*@ assert default_minRtrAdvInterval: settings->minRtrAdvInterval==NDP_MAX_RTR_ADVERT_INTERVAL / 3 && \initialized(&settings->minRtrAdvInterval); */
 /*@ assert default_curHopLimit: settings->curHopLimit==0 && \initialized(&settings->curHopLimit); */
 /*@ assert default_managedFlag: settings->managedFlag==FALSE && \initialized(&settings->managedFlag); */
 /*@ assert default_otherConfigFlag: settings->otherConfigFlag==FALSE && \initialized(&settings->otherConfigFlag); */
 /*@ assert default_homeAgentFlag: settings->homeAgentFlag==FALSE && \initialized(&settings->homeAgentFlag); */
 /*@ assert default_preference: settings->preference==NDP_ROUTER_SEL_PREFERENCE_MEDIUM && \initialized(&settings->preference); */
 /*@ assert default_proxyFlag: settings->proxyFlag==FALSE && \initialized(&settings->proxyFlag); */
 /*@ assert default_defaultLifetime: settings->defaultLifetime==3 * (NDP_MAX_RTR_ADVERT_INTERVAL / 1000) && \initialized(&settings->defaultLifetime); */
 /*@ assert default_reachableTime: settings->reachableTime==0 && \initialized(&settings->reachableTime); */
 /*@ assert default_retransTimer: settings->retransTimer==0 && \initialized(&settings->retransTimer); */
 /*@ assert default_linkMtu: settings->linkMtu==0 && \initialized(&settings->linkMtu); */
 /*@ assert default_prefixList: settings->prefixList==\null && \initialized(&settings->prefixList); */
 /*@ assert default_prefixListLength: settings->prefixListLength==0 && \initialized(&settings->prefixListLength); */
 /*@ assert default_routeList: settings->routeList==\null && \initialized(&settings->routeList); */
 /*@ assert default_routeListLength: settings->routeListLength==0 && \initialized(&settings->routeListLength); */
 /*@ assert default_contextList: settings->contextList==\null && \initialized(&settings->contextList); */
 /*@ assert default_contextListLength: settings->contextListLength==0 && \initialized(&settings->contextListLength); */
 /*@ assert default_addOptionsCallback: settings->addOptionsCallback==\null && \initialized(&settings->addOptionsCallback); */
 NetInterface interface;settings->interface=&interface+1;
 settings->maxRtrAdvInterval=0;
 settings->minRtrAdvInterval=0;
 settings->curHopLimit=1;
 settings->managedFlag=1;
 settings->otherConfigFlag=1;
 settings->homeAgentFlag=1;
 settings->preference=0;
 settings->proxyFlag=1;
 settings->defaultLifetime=0;
 settings->reachableTime=1;
 settings->retransTimer=1;
 settings->linkMtu=1;
 settings->prefixListLength=1;
 settings->routeListLength=1;
 settings->contextListLength=1;
 ndpRouterAdvGetDefaultSettings(settings);
 /*@ assert repeated_defaults: settings->interface==\null && settings->maxRtrAdvInterval==NDP_MAX_RTR_ADVERT_INTERVAL && settings->minRtrAdvInterval==NDP_MAX_RTR_ADVERT_INTERVAL / 3 && settings->curHopLimit==0 && settings->managedFlag==FALSE && settings->otherConfigFlag==FALSE && settings->homeAgentFlag==FALSE && settings->preference==NDP_ROUTER_SEL_PREFERENCE_MEDIUM && settings->proxyFlag==FALSE && settings->defaultLifetime==3 * (NDP_MAX_RTR_ADVERT_INTERVAL / 1000) && settings->reachableTime==0 && settings->retransTimer==0 && settings->linkMtu==0 && settings->prefixList==\null && settings->prefixListLength==0 && settings->routeList==\null && settings->routeListLength==0 && settings->contextList==\null && settings->contextListLength==0 && settings->addOptionsCallback==\null; */
 /*@ assert left_preserved: box.left==marker; */
 /*@ assert right_preserved: box.right==marker; */
 /*@ assert pointee_unwritten: !\initialized(&interface.id); */
}
