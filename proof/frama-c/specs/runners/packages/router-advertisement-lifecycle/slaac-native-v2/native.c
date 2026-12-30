#include "core/net.h"
#include "ipv6/slaac.h"
#include "ipv6/slaac_misc.h"
#include "ipv6/ipv6_misc.h"
#include <assert.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
_Static_assert(IPV6_ADDR_LIST_SIZE==3, "address profile");
_Static_assert(SLAAC_TRACE_LEVEL==0, "trace profile");
static void boundary(const char *s) { fprintf(stderr,"%s\n",s); abort(); }
error_t ipv6SetAddr(NetInterface *i,uint_t x,const Ipv6Addr *a,Ipv6AddrState st,systime_t v,systime_t p,bool_t b) { (void)i;(void)x;(void)a;(void)st;(void)v;(void)p;(void)b;boundary("EXCLUDED_SET_ADDR"); return ERROR_FAILURE; }
error_t slaacGenerateLinkLocalAddr(SlaacContext *c) { (void)c;boundary("EXCLUDED_GENERATE");return ERROR_FAILURE; }
static void initialize(NetContext *n, NetInterface *i,SlaacContext *c,unsigned mask,int manual) {
 memset(i,0x6a,sizeof(*i));memset(c,0xa5,sizeof(*c));c->netContext=n;c->interface=i;c->manualDnsConfig=manual;i->linkState=FALSE;
 for(unsigned k=0;k<3;k++) { i->ipv6Context.addrList[k].validLifetime=(mask>>k)&1; i->ipv6Context.addrList[k].permanent=TRUE; }
}
static void start(void) {
 unsigned calls=0;assert(slaacStart(NULL)==ERROR_INVALID_PARAMETER);calls++;
 for(unsigned mask=0;mask<8;mask++) for(unsigned j=0;j<3;j++) {
  NetContext n;NetInterface i,b;SlaacContext c,d;initialize(&n,&i,&c,mask,j==0?-1:(int)j);memcpy(&b,&i,sizeof(i));memcpy(&d,&c,sizeof(c));d.running=TRUE;
  assert(slaacStart(&c)==NO_ERROR);assert(memcmp(&c,&d,sizeof(c))==0);assert(memcmp(&i,&b,sizeof(i))==0);calls++;
 }
 assert(calls==25);puts("START restricted=25");
}
static void deinit(void) {
 slaacDeinit(NULL);
 for(unsigned v=0;v<32;v++) {
  NetContext n;NetInterface i,b;SlaacContext c;memset(&i,v,sizeof(i));memset(&c,v+17,sizeof(c));c.netContext=&n;c.interface=&i;memcpy(&b,&i,sizeof(i));b.slaacContext=NULL;
  slaacDeinit(&c);assert(memcmp(&i,&b,sizeof(i))==0);const unsigned char *q=(const unsigned char *)&c;for(size_t k=0;k<sizeof(c);k++)assert(q[k]==0);
 }
 puts("DEINIT restricted=33");
}
static void partial(void) {
 NetContext n;NetInterface i;SlaacContext c;c.netContext=&n;c.interface=&i;c.manualDnsConfig=TRUE;i.linkState=FALSE;
 for(unsigned k=0;k<3;k++)i.ipv6Context.addrList[k].validLifetime=0;
 assert(slaacStart(&c)==NO_ERROR);assert(c.running==TRUE);
 SlaacContext d;d.netContext=&n;d.interface=&i;slaacDeinit(&d);assert(i.slaacContext==NULL);assert(d.netContext==NULL&&d.interface==NULL&&d.running==FALSE);puts("PARTIAL restricted=2");
}
static void readonly(void) {
 static const NetInterface i={.linkState=FALSE};NetContext n;SlaacContext c;c.netContext=&n;c.interface=(NetInterface *)&i;c.manualDnsConfig=TRUE;assert(slaacStart(&c)==NO_ERROR&&c.running==TRUE);puts("READONLY restricted=1");
}
static void ordinary(void) {
 for(unsigned mask=0;mask<=7;mask+=7) { NetContext n;NetInterface i,b;SlaacContext c,d;initialize(&n,&i,&c,mask,FALSE);memcpy(&b,&i,sizeof(i));memset(b.ipv6Context.dnsServerList,0,sizeof(b.ipv6Context.dnsServerList));memcpy(&d,&c,sizeof(c));d.running=TRUE;assert(slaacStart(&c)==NO_ERROR);assert(memcmp(&i,&b,sizeof(i))==0);assert(memcmp(&c,&d,sizeof(c))==0); }
 puts("ORDINARY outside_manual_scope=2");
}
static void helpers(void) { NetContext n;static const NetInterface i={0};osAcquireMutex(NULL);osReleaseMutex(NULL);netLock(&n);netUnlock(&n);ipv6FlushAddrList((NetInterface *)&i);puts("HELPERS direct=5"); }
int main(int argc,char **argv) {
 assert(argc==2);const char *m=argv[1];
 if(!strcmp(m,"start"))start();else if(!strcmp(m,"deinit"))deinit();else if(!strcmp(m,"partial"))partial();else if(!strcmp(m,"readonly"))readonly();else if(!strcmp(m,"ordinary"))ordinary();else if(!strcmp(m,"helpers"))helpers();
 else if(!strcmp(m,"direct-set"))ipv6SetAddr(NULL,0,NULL,IPV6_ADDR_STATE_INVALID,0,0,FALSE);
 else if(!strcmp(m,"direct-generate"))slaacGenerateLinkLocalAddr(NULL);
 else if(!strcmp(m,"removable")||!strcmp(m,"linkup")) { NetContext n;NetInterface i;SlaacContext c;initialize(&n,&i,&c,1,TRUE);if(!strcmp(m,"removable"))i.ipv6Context.addrList[0].permanent=FALSE;else i.linkState=TRUE;(void)slaacStart(&c); }
 else if(!strcmp(m,"false-start")) { (void)slaacStart(NULL);boundary("FALSE_START"); }
 else if(!strcmp(m,"false-deinit")) { slaacDeinit(NULL);boundary("FALSE_DEINIT"); }
 else if(!strcmp(m,"false-mutex")) { osAcquireMutex(NULL);boundary("FALSE_MUTEX"); }
 else return 2;
 return 0;
}
