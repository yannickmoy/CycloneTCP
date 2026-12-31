#include "core/net.h"
#include "ipv6/slaac.h"
#include <assert.h>
#include <stdio.h>
#include <string.h>
#include <stdlib.h>
_Static_assert(SLAAC_TRACE_LEVEL == 0, "actual trace profile");
static void copiedLink(SlaacContext *c,NetInterface *i,bool_t up) {(void)c;(void)i;(void)up;fputs("CALLBACK_LINK\n",stderr);abort();}
static void copiedParse(SlaacContext *c,NdpRouterAdvMessage *m,size_t n) {(void)c;(void)m;(void)n;fputs("CALLBACK_PARSE\n",stderr);abort();}
static void falsePost(const char *s) {fputs(s,stderr);fputc('\n',stderr);abort();}
static void early(void) {
 SlaacContext c;SlaacSettings s;static const SlaacContext ro={0};
 assert(slaacInit(NULL,NULL)==ERROR_INVALID_PARAMETER);
 assert(slaacInit(NULL,&s)==ERROR_INVALID_PARAMETER);
 assert(slaacInit(&c,NULL)==ERROR_INVALID_PARAMETER);
 s.interface=NULL;assert(slaacInit(&c,&s)==ERROR_INVALID_PARAMETER);
 assert(slaacInit((SlaacContext *)&ro,&s)==ERROR_INVALID_PARAMETER);
 assert(slaacStop(NULL)==ERROR_INVALID_PARAMETER);
 puts("EARLY primary=6");
}
static void initCases(void) {
 const int flags[4]={0,1,-1,42};unsigned calls=0;
 for(unsigned f=0;f<4;f++)for(unsigned a=0;a<2;a++)for(unsigned b=0;b<2;b++)for(unsigned k=0;k<4;k++) {
  SlaacContext c,expected,other[2];SlaacSettings s,oldS;NetInterface i,expectedI;NetContext n,oldN;
  memset(&c,0xa5,sizeof c);memset(&expected,0,sizeof expected);memset(&i,0,sizeof i);memset(&n,0,sizeof n);memset(&s,0,sizeof s);
  i.netContext=&n;i.slaacContext=k==0?NULL:k==1?&c:&other[k-2];s.interface=&i;s.manualDnsConfig=flags[f];s.linkChangeEvent=a?copiedLink:NULL;s.parseRouterAdvCallback=b?copiedParse:NULL;
  memcpy(&oldS,&s,sizeof s);memcpy(&oldN,&n,sizeof n);memcpy(&expectedI,&i,sizeof i);expectedI.slaacContext=&c;
  expected.netContext=&n;expected.interface=&i;expected.manualDnsConfig=s.manualDnsConfig;expected.linkChangeEvent=s.linkChangeEvent;expected.parseRouterAdvCallback=s.parseRouterAdvCallback;expected.running=FALSE;
  assert(slaacInit(&c,&s)==NO_ERROR);assert(memcmp(&c,&expected,sizeof c)==0);assert(memcmp(&i,&expectedI,sizeof i)==0);assert(memcmp(&s,&oldS,sizeof s)==0);assert(memcmp(&n,&oldN,sizeof n)==0);calls++;
 }
 assert(calls==64);puts("INIT primary=64");
}
static void stopCases(void) {
 const int flags[4]={0,1,-1,42};unsigned calls=0;static const NetContext n={0};NetInterface i={0};
 for(unsigned a=0;a<4;a++)for(unsigned b=0;b<4;b++)for(unsigned k=0;k<4;k++) {
  SlaacContext c,expected;memset(&c,0x5a,sizeof c);c.netContext=(NetContext *)&n;c.interface=&i;c.manualDnsConfig=flags[b];c.running=flags[a];c.configUpdated=flags[(a+b)%4];c.linkChangeEvent=k&1?copiedLink:NULL;c.parseRouterAdvCallback=k&2?copiedParse:NULL;
  memcpy(&expected,&c,sizeof c);expected.running=FALSE;assert(slaacStop(&c)==NO_ERROR);assert(memcmp(&c,&expected,sizeof c)==0);calls++;
 }
 assert(calls==64);puts("STOP primary=64");
}
static void partial(void) {
 SlaacContext c;SlaacSettings s;NetInterface i;NetContext n;
 s.interface=&i;i.netContext=&n;s.manualDnsConfig=TRUE;s.linkChangeEvent=copiedLink;s.parseRouterAdvCallback=copiedParse;
 assert(slaacInit(&c,&s)==NO_ERROR);assert(c.running==FALSE&&c.configUpdated==FALSE&&c.interface==&i&&c.netContext==&n&&i.slaacContext==&c);assert(c.linkChangeEvent==copiedLink&&c.parseRouterAdvCallback==copiedParse);
 SlaacContext t;t.netContext=&n;assert(slaacStop(&t)==NO_ERROR);assert(t.running==FALSE);puts("PARTIAL primary=2");
}
static void readonlyCases(void) {
 static const NetContext n={0};static NetInterface i;static const SlaacSettings s={&i,TRUE,copiedLink,copiedParse};SlaacContext c;i.netContext=(NetContext *)&n;
 assert(slaacInit(&c,&s)==NO_ERROR);assert(i.slaacContext==&c&&c.netContext==&n&&c.manualDnsConfig==TRUE);assert(slaacStop(&c)==NO_ERROR);assert(c.running==FALSE);puts("READONLY primary=2");
}
static void helpers(void) {
 NetContext n;osAcquireMutex(NULL);osReleaseMutex(NULL);netLock(&n);netUnlock(&n);
 for(unsigned k=0;k<2;k++){SlaacSettings s,expected;memset(&s,k?0xa5:0x5a,sizeof s);memcpy(&expected,&s,sizeof s);expected.interface=NULL;expected.manualDnsConfig=FALSE;expected.linkChangeEvent=NULL;expected.parseRouterAdvCallback=NULL;slaacGetDefaultSettings(&s);assert(memcmp(&s,&expected,sizeof s)==0);}
 puts("HELPERS direct=6");
}
static void lifecycle(void) {
 unsigned calls=0;
 for(unsigned m=0;m<2;m++)for(unsigned k=0;k<4;k++){SlaacSettings s;SlaacContext c;NetInterface i;NetContext n;slaacGetDefaultSettings(&s);s.interface=&i;i.netContext=&n;s.manualDnsConfig=m;s.linkChangeEvent=k&1?copiedLink:NULL;s.parseRouterAdvCallback=k&2?copiedParse:NULL;assert(slaacInit(&c,&s)==NO_ERROR);assert(slaacStop(&c)==NO_ERROR);assert(c.running==FALSE&&i.slaacContext==&c);calls+=2;}
 assert(calls==16);puts("LIFECYCLE constructed_primary=16");
}
int main(int argc,char **argv) {
 assert(argc==2);const char *mode=argv[1];
 if(!strcmp(mode,"early"))early();else if(!strcmp(mode,"init"))initCases();else if(!strcmp(mode,"stop"))stopCases();else if(!strcmp(mode,"partial"))partial();else if(!strcmp(mode,"readonly"))readonlyCases();else if(!strcmp(mode,"helpers"))helpers();else if(!strcmp(mode,"lifecycle"))lifecycle();
 else if(!strcmp(mode,"direct-link"))copiedLink(NULL,NULL,FALSE);else if(!strcmp(mode,"direct-parse"))copiedParse(NULL,NULL,0);
 else if(!strcmp(mode,"false-init")){(void)slaacInit(NULL,NULL);falsePost("FALSE_INIT");}
 else if(!strcmp(mode,"false-stop")){(void)slaacStop(NULL);falsePost("FALSE_STOP");}
 else if(!strcmp(mode,"false-settings")){SlaacSettings s;slaacGetDefaultSettings(&s);falsePost("FALSE_SETTINGS");}
 else if(!strcmp(mode,"false-mutex")){osAcquireMutex(NULL);falsePost("FALSE_MUTEX");}
 else return 2;
 return 0;
}
