/* Prospective controls. Efficacy requires intended first alarm and target reachability. */
#include "core/net.h"
#include "ipv6/slaac.h"
#include "ipv6/slaac_misc.h"
/*@ ensures false_control: \false; */
void falsePrefixPost(void) { slaacParsePrefixInfoOption(NULL,NULL); }
/*@ ensures false_control: \false; */
void falseRouterPost(void) { SlaacContext c;c.interface=NULL;c.running=FALSE;slaacParseRouterAdv(&c,NULL,0); }
void negativePrefixStorage(void) { slaacParsePrefixInfoOption(NULL,(NdpPrefixInfoOption *)1); }
void negativePrefixLength(void) { NdpPrefixInfoOption o;slaacParsePrefixInfoOption(NULL,&o); }
void negativePrefixFullOption(void) { NdpPrefixInfoOption o;o.length=4;o.a=0;slaacParsePrefixInfoOption(NULL,&o); }
void negativePrefixContext(void) { NdpPrefixInfoOption o={0};o.length=4;o.a=1;o.prefixLength=64;o.validLifetime=HTONL(60);o.preferredLifetime=HTONL(30);slaacParsePrefixInfoOption(NULL,&o); }
void negativeRouterContext(void) { slaacParseRouterAdv(NULL,NULL,0); }
void negativeRouterRunning(void) { SlaacContext c;c.interface=NULL;slaacParseRouterAdv(&c,NULL,0); }
void negativeRouterLength(void) { SlaacContext c={0};NetInterface i={0};c.interface=&i;c.running=TRUE;i.ipv6Context.addrList[0].state=IPV6_ADDR_STATE_PREFERRED;slaacParseRouterAdv(&c,NULL,0); }
void negativeRouterMessage(void) { SlaacContext c={0};NetInterface i={0};c.interface=&i;c.running=TRUE;i.ipv6Context.addrList[0].state=IPV6_ADDR_STATE_PREFERRED;slaacParseRouterAdv(&c,NULL,sizeof(NdpRouterAdvMessage)); }
