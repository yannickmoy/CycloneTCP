#include "core/net.h"
#include "core/nic.h"
#include "ipv6/slaac.h"
#include "ipv6/slaac_misc.h"
#include "ipv6/ipv6_misc.h"
volatile unsigned proofSelector;
void proofNic(void) { NetContext n; NetInterface i; n.numInterfaces=0; i.netContext=&n; NetInterface *r=nicGetLogicalInterface(&i); /*@ assert same: r==&i; */ }
void proofFormat(void) { Eui64 e; Ipv6Addr a; e.w[0]=0x1234; e.w[1]=0x5678; e.w[2]=0x9abc; e.w[3]=0xdef0; ipv6GenerateLinkLocalAddr(&e,&a); /*@ assert prefix: a.w[0]==0x80fe && a.w[1]==0 && a.w[2]==0 && a.w[3]==0; */ /*@ assert suffix: a.w[4]==0x1234 && a.w[7]==0xdef0; */ }
void proofGenerate(void) { NetContext n; NetInterface i; SlaacContext c; n.numInterfaces=0; i.netContext=&n; i.ipv6Context.addrList[0].state=(proofSelector&1)?IPV6_ADDR_STATE_TENTATIVE:IPV6_ADDR_STATE_PREFERRED; i.ipv6Context.addrList[0].permanent=TRUE; c.interface=&i; error_t e=slaacGenerateLinkLocalAddr(&c); /*@ assert success: e==NO_ERROR; */ }
void proofLink(void) { NetContext n; NetInterface i; SlaacContext c; if(proofSelector==0) { slaacLinkChangeEvent(NULL); return; } c.interface=NULL; c.running=FALSE; c.linkChangeEvent=NULL; if(proofSelector&1) { c.running=TRUE; c.manualDnsConfig=TRUE; c.interface=&i; i.linkState=(proofSelector&2)!=0; if(i.linkState) { i.netContext=&n; n.numInterfaces=0; i.ipv6Context.addrList[0].state=IPV6_ADDR_STATE_TENTATIVE; i.ipv6Context.addrList[0].permanent=TRUE; } } slaacLinkChangeEvent(&c); /*@ assert callback: c.linkChangeEvent==\null; */ }
void ordinaryCallback(SlaacContext *c,NetInterface *i,bool_t up) { (void)c; (void)i; (void)up; }
void proofOrdinary(void) { SlaacContext c; NetInterface i; NetContext n; c.interface=&i; c.running=FALSE; c.linkChangeEvent=ordinaryCallback; c.netContext=&n; i.linkState=FALSE; slaacLinkChangeEvent(&c); }
/*@ ensures false_control: \false; */
void proofFalseLink(void) { slaacLinkChangeEvent(NULL); }
/*@ ensures false_control: \false; */
void proofFalseGenerate(void) { NetContext n; NetInterface i; SlaacContext c; n.numInterfaces=0; i.netContext=&n; i.ipv6Context.addrList[0].state=IPV6_ADDR_STATE_PREFERRED; i.ipv6Context.addrList[0].permanent=TRUE; c.interface=&i; (void)slaacGenerateLinkLocalAddr(&c); }
/*@ ensures false_control: \false; */
void proofFalseNic(void) { NetContext n; NetInterface i; n.numInterfaces=0; i.netContext=&n; (void)nicGetLogicalInterface(&i); }
/*@ ensures false_control: \false; */
void proofFalseFormat(void) { Eui64 e={{{0}}}; Ipv6Addr a; ipv6GenerateLinkLocalAddr(&e,&a); }
void proofFalseSeparation(void) { int x; /*@ assert ordinary_false_separation: \separated(&x,&x); */ }
#ifndef NEG_CASE
#define NEG_CASE 0
#endif
void proofNegative(void) { SlaacContext c; NetInterface i; NetContext n; Eui64 e; Ipv6Addr a;
#if NEG_CASE == 0
 c.running=FALSE;c.linkChangeEvent=NULL;slaacLinkChangeEvent(&c);
#elif NEG_CASE == 1
 c.interface=NULL;c.linkChangeEvent=NULL;slaacLinkChangeEvent(&c);
#elif NEG_CASE == 2
 c.interface=NULL;c.running=FALSE;slaacLinkChangeEvent(&c);
#elif NEG_CASE == 3
 c.interface=&i;c.running=TRUE;c.linkChangeEvent=NULL;slaacLinkChangeEvent(&c);
#elif NEG_CASE == 4
 c.interface=&i;c.running=TRUE;c.manualDnsConfig=TRUE;c.linkChangeEvent=NULL;slaacLinkChangeEvent(&c);
#elif NEG_CASE == 5
 c.interface=&i;slaacGenerateLinkLocalAddr(&c);
#elif NEG_CASE == 6
 c.interface=&i;i.netContext=&n;slaacGenerateLinkLocalAddr(&c);
#elif NEG_CASE == 7
 c.interface=&i;i.netContext=&n;n.numInterfaces=0;slaacGenerateLinkLocalAddr(&c);
#elif NEG_CASE == 8
 c.interface=&i;i.netContext=&n;n.numInterfaces=0;i.ipv6Context.addrList[0].state=IPV6_ADDR_STATE_PREFERRED;slaacGenerateLinkLocalAddr(&c);
#elif NEG_CASE == 9
 ipv6GenerateLinkLocalAddr(&e,&a);
#endif
}
