#include "core/net.h"
#include "ipv6/slaac.h"
#include "ipv6/slaac_misc.h"
#include "ipv6/ipv6_misc.h"
#include "ipv6/ndp_misc.h"
void prefixNull(void) { slaacParsePrefixInfoOption(NULL,NULL); }
void prefixShort(void) { NdpPrefixInfoOption option; option.length=3; slaacParsePrefixInfoOption(NULL,&option); }
void prefixNoAutonomous(void) { NdpPrefixInfoOption option={0}; option.length=4; slaacParsePrefixInfoOption(NULL,&option); }
void prefixLinkLocal(void) { NdpPrefixInfoOption option={0}; option.length=4; option.a=1; option.prefix.b[0]=254; option.prefix.b[1]=128; slaacParsePrefixInfoOption(NULL,&option); }
void prefixLifetimeZero(void) { NdpPrefixInfoOption option={0}; option.length=4; option.a=1; slaacParsePrefixInfoOption(NULL,&option); }
void prefixAcceptedPermanent(void) { SlaacContext c={0}; NetInterface i={0}; NetContext net={0}; NdpPrefixInfoOption o={0}; c.interface=&i; i.netContext=&net; o.length=4; o.a=1; o.prefixLength=64; o.validLifetime=HTONL(60); o.preferredLifetime=HTONL(30); for(unsigned k=1;k<IPV6_ADDR_LIST_SIZE;k++) i.ipv6Context.addrList[k].permanent=TRUE; slaacParsePrefixInfoOption(&c,&o); }
void routerStopped(void) { SlaacContext c; c.interface=NULL; c.running=FALSE; slaacParseRouterAdv(&c,NULL,(size_t)-1); }
void routerNullInterface(void) { SlaacContext c; c.interface=NULL; c.running=TRUE; slaacParseRouterAdv(&c,NULL,0); }
void routerNonpreferred(void) { SlaacContext c; NetInterface i; c.interface=&i;c.running=TRUE;i.ipv6Context.addrList[0].state=IPV6_ADDR_STATE_INVALID;slaacParseRouterAdv(&c,NULL,0); }
void routerEmpty(void) { SlaacContext c={0};NetInterface i={0};NdpRouterAdvMessage m={0};c.interface=&i;c.running=TRUE;i.ipv6Context.addrList[0].state=IPV6_ADDR_STATE_PREFERRED;slaacParseRouterAdv(&c,&m,sizeof(m)); }
void helperGetterNull(void) { (void)ipv6GetLinkLocalAddrState(NULL); }
void helperPrefixTen(void) { Ipv6Addr a={0},b={0};(void)ipv6CompPrefix(&a,&b,10); }
void helperOptionShort(void) { (void)ndpGetOption(NULL,0,3); }
void helperClock(void) { (void)osGetSystemTime(); }
