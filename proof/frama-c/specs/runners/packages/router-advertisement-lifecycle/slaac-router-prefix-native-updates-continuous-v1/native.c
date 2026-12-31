/* Finite captured Linux ABI/UBSan observations with actual selected helpers. */
#include "core/net.h"
#include "core/nic.h"
#include "ipv6/slaac.h"
#include "ipv6/slaac_misc.h"
#include "ipv6/ipv6_misc.h"
#include "ipv6/ndp_misc.h"
#include <assert.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
_Static_assert(IPV6_ADDR_LIST_SIZE==3,"measured address slots");
_Static_assert(ETH_VLAN_SUPPORT==ENABLED,"measured VLAN-enabled logical interface branch");
static NetContext logicalContext;
static unsigned callbacks;
static void observe(SlaacContext *c,NdpRouterAdvMessage *m,size_t n) {
 assert(c && m && n==0);callbacks++;c->manualDnsConfig=TRUE;
}
void slaacDumpConfig(SlaacContext *c) { (void)c;fputs("EXCLUDED_DUMP\n",stderr);abort(); }
error_t ipv6SetAddr(NetInterface *i,uint_t k,const Ipv6Addr *a,Ipv6AddrState s,systime_t v,systime_t p,bool_t permanent) {
 (void)i;(void)k;(void)a;(void)s;(void)v;(void)p;(void)permanent;fputs("EXCLUDED_SETADDR\n",stderr);abort();
}
static void init(SlaacContext *c,NetInterface *i,NdpPrefixInfoOption *o) {
 memset(c,0,sizeof(*c));memset(i,0,sizeof(*i));memset(o,0,sizeof(*o));c->interface=i;i->netContext=&logicalContext;logicalContext.numInterfaces=0;
 o->length=4;o->a=1;o->prefixLength=64;o->prefix.b[0]=0x20;o->prefix.b[1]=0x01;o->prefix.b[2]=0x0d;o->prefix.b[3]=0xb8;
 o->validLifetime=htonl(600);o->preferredLifetime=htonl(300);
 for(unsigned k=1;k<IPV6_ADDR_LIST_SIZE;k++) {memcpy(i->ipv6Context.addrList[k].addr.b,o->prefix.b,8);i->ipv6Context.addrList[k].permanent=TRUE;i->ipv6Context.addrList[k].preferredLifetime=71+k;i->ipv6Context.addrList[k].validLifetime=97+k;}
}
static unsigned prefix_early(void) {
 unsigned n=0;slaacParsePrefixInfoOption(NULL,NULL);n++;
 for(unsigned k=0;k<256;k++) if(k!=4) {NdpPrefixInfoOption o;o.length=(uint8_t)k;slaacParsePrefixInfoOption(NULL,&o);n++;}
 for(unsigned k=0;k<6;k++) {NdpPrefixInfoOption o={0};o.length=4;
  if(k) o.a=1;
  if(k==1) {o.prefix.b[0]=254;o.prefix.b[1]=0x80;}
  if(k==2) o.validLifetime=0;
  if(k==3) {o.validLifetime=htonl(10);o.preferredLifetime=htonl(11);o.prefixLength=64;}
  if(k==4) {o.validLifetime=htonl(30);o.preferredLifetime=htonl(20);o.prefixLength=63;}
  if(k==5) {o.validLifetime=htonl(30);o.preferredLifetime=htonl(20);o.prefixLength=65;}
  slaacParsePrefixInfoOption(NULL,&o);n++;
 }
 return n;
}
static unsigned router_early(void) {
 static const SlaacContext readonly={.interface=NULL,.running=FALSE};unsigned n=0;
 size_t sizes[]={0,1,15,16,17,(size_t)-1};
 for(unsigned k=0;k<6;k++) {SlaacContext c;c.interface=NULL;c.running=FALSE;slaacParseRouterAdv(&c,NULL,sizes[k]);n++;assert(c.interface==NULL&&c.running==FALSE);c.running=TRUE;slaacParseRouterAdv(&c,NULL,sizes[k]);n++;assert(c.interface==NULL&&c.running==TRUE);}
 slaacParseRouterAdv((SlaacContext *)&readonly,NULL,(size_t)-1);n++;
 for(unsigned k=0;k<4;k++) {SlaacContext c;NetInterface i;c.interface=&i;c.running=TRUE;i.ipv6Context.addrList[0].state=(Ipv6AddrState)k;if(k!=IPV6_ADDR_STATE_PREFERRED){slaacParseRouterAdv(&c,NULL,0);n++;assert(i.ipv6Context.addrList[0].state==(Ipv6AddrState)k);}}
 return n;
}
int main(int argc,char **argv) {
 assert(argc==2);SlaacContext c;NetInterface i;NdpPrefixInfoOption o;init(&c,&i,&o);
 if(!strcmp(argv[1],"early")){unsigned p=prefix_early(),r=router_early();printf("EARLY prefix=%u router=%u\n",p,r);}
 else if(!strcmp(argv[1],"updates")) {
  _Static_assert(SLAAC_LIFETIME_2_HOURS==7200000,"captured two-hour rule");
  i.ipv6Context.addrList[0].state=IPV6_ADDR_STATE_TENTATIVE;
  i.ipv6Context.addrList[0].preferredLifetime=12;i.ipv6Context.addrList[0].validLifetime=11;
  for(unsigned k=1;k<IPV6_ADDR_LIST_SIZE;k++) {i.ipv6Context.addrList[k].permanent=FALSE;i.ipv6Context.addrList[k].state=k==1?IPV6_ADDR_STATE_PREFERRED:IPV6_ADDR_STATE_DEPRECATED;i.ipv6Context.addrList[k].validLifetime=INFINITE_DELAY;i.ipv6Context.addrList[k].timestamp=k;}
  slaacParsePrefixInfoOption(&c,&o);
  for(unsigned k=1;k<IPV6_ADDR_LIST_SIZE;k++) {assert(i.ipv6Context.addrList[k].preferredLifetime==300000);assert(i.ipv6Context.addrList[k].validLifetime==7200000);assert(i.ipv6Context.addrList[k].state==IPV6_ADDR_STATE_PREFERRED);assert(!i.ipv6Context.addrList[k].permanent);}
  assert(i.ipv6Context.addrList[1].timestamp==i.ipv6Context.addrList[2].timestamp);
  assert(i.ipv6Context.addrList[0].state==IPV6_ADDR_STATE_TENTATIVE&&i.ipv6Context.addrList[0].preferredLifetime==12&&i.ipv6Context.addrList[0].validLifetime==11);assert(!c.configUpdated);
  puts("UPDATES primary=1 matching_rows=2 preferred=300000 valid=7200000");
 }
 else if(!strcmp(argv[1],"accepted")) {for(unsigned k=0;k<8;k++){init(&c,&i,&o);o.validLifetime=htonl(k?600:0xffffffffU);o.preferredLifetime=htonl(k?300:0xffffffffU);NetInterface before=i;slaacParsePrefixInfoOption(&c,&o);assert(memcmp(&i,&before,sizeof(i))==0);assert(!c.configUpdated);}puts("ACCEPTED prefix=8 duplicate_permanent_rows=2");}
 else if(!strcmp(argv[1],"router")) {NdpRouterAdvMessage m={0};c.running=TRUE;i.ipv6Context.addrList[0].state=IPV6_ADDR_STATE_PREFERRED;for(unsigned k=0;k<2;k++){c.configUpdated=TRUE;c.manualDnsConfig=(bool_t)k;c.parseRouterAdvCallback=observe;slaacParseRouterAdv(&c,&m,sizeof(m));assert(!c.configUpdated&&c.manualDnsConfig); }assert(callbacks==2);puts("ROUTER empty=2 callbacks=2 reduced_length=0");}
 else if(!strcmp(argv[1],"create-boundary")){memset(i.ipv6Context.addrList,0,sizeof(i.ipv6Context.addrList));slaacParsePrefixInfoOption(&c,&o);abort();}
 else if(!strcmp(argv[1],"direct-set")){(void)ipv6SetAddr(NULL,0,NULL,IPV6_ADDR_STATE_INVALID,0,0,0);}
 else if(!strcmp(argv[1],"direct-dump")){slaacDumpConfig(NULL);}
 else if(!strcmp(argv[1],"false-prefix")){slaacParsePrefixInfoOption(NULL,NULL);assert(!"FALSE_PREFIX");}
 else if(!strcmp(argv[1],"false-router")){c.running=FALSE;slaacParseRouterAdv(&c,NULL,0);assert(!"FALSE_ROUTER");}
 else return 2;
 return 0;
}
