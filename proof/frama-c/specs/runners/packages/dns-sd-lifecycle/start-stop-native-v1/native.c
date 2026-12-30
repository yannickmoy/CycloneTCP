#define _GNU_SOURCE
#include <unistd.h>
#include <assert.h>
#include <stddef.h>
#include <stdint.h>
#include <stdlib.h>
#include <stdio.h>
#include <string.h>
#include <sys/mman.h>
#include "core/net.h"
#include "dns_sd/dns_sd_responder.h"

void __real_netLock(NetContext *);
void __real_netUnlock(NetContext *);
void __real_osAcquireMutex(OsMutex *);
void __real_osReleaseMutex(OsMutex *);
void __wrap_netLock(NetContext *);
void __wrap_netUnlock(NetContext *);
void __wrap_osAcquireMutex(OsMutex *);
void __wrap_osReleaseMutex(OsMutex *);
#define SAME(A,B) _Static_assert(__builtin_types_compatible_p(__typeof__(&(A)),__typeof__(&(B))),"delegate type")
SAME(netLock,__real_netLock); SAME(netLock,__wrap_netLock);
SAME(netUnlock,__real_netUnlock); SAME(netUnlock,__wrap_netUnlock);
SAME(osAcquireMutex,__real_osAcquireMutex); SAME(osAcquireMutex,__wrap_osAcquireMutex);
SAME(osReleaseMutex,__real_osReleaseMutex); SAME(osReleaseMutex,__wrap_osReleaseMutex);
_Static_assert(offsetof(DnsSdResponderService,state)==0,"state-first fixture");
_Static_assert(offsetof(DnsSdResponderContext,running)%_Alignof(DnsSdResponderService)==0,"unused-pointer fixture alignment");
static NetContext network;
static const NetContext readOnlyNetwork;
static NetContext *expectedNetwork;
static unsigned trace[4],traceCount,directMutex,lockCalls,unlockCalls;
static unsigned positives,startCalls,stopCalls,stateChecks;
static void record(unsigned x) { assert(traceCount<4); trace[traceCount++]=x; }
void __wrap_netLock(NetContext *n) { assert(n==expectedNetwork); record(1); lockCalls++; __real_netLock(n); }
void __wrap_osAcquireMutex(OsMutex *m) { if(directMutex){ __real_osAcquireMutex(m); return; } assert(m==&expectedNetwork->mutex); record(2); __real_osAcquireMutex(m); }
void __wrap_netUnlock(NetContext *n) { assert(n==expectedNetwork); record(3); unlockCalls++; __real_netUnlock(n); }
void __wrap_osReleaseMutex(OsMutex *m) { if(directMutex){ __real_osReleaseMutex(m); return; } assert(m==&expectedNetwork->mutex); record(4); __real_osReleaseMutex(m); }
static error_t call(unsigned stop,DnsSdResponderContext *c) { if(stop){stopCalls++;return dnsSdResponderStop(c);}startCalls++;return dnsSdResponderStart(c); }
static void checkTrace(void) { assert(traceCount==4&&trace[0]==1&&trace[1]==2&&trace[2]==3&&trace[3]==4); }
static void setup(DnsSdResponderContext *c,DnsSdResponderService *s,unsigned n,int running,unsigned state) {
 memset(c,0xA5,sizeof(*c)); memset(s,0x5A,3*sizeof(*s));
 c->netContext=&network; c->numServices=n; c->running=running;
 if(n)c->services=s;
 for(unsigned j=0;j<n;j++)s[j].state=(MdnsState)state;
 expectedNetwork=&network;traceCount=0;
}
static void checkCase(unsigned stop,DnsSdResponderContext *c,DnsSdResponderService *s,unsigned n) {
 unsigned char oldContext[sizeof(*c)],oldServices[3*sizeof(*s)];
 memcpy(oldContext,c,sizeof(*c));memcpy(oldServices,s,3*sizeof(*s));
 assert(call(stop,c)==NO_ERROR);checkTrace();assert(c->running==(stop?FALSE:TRUE));
 for(size_t j=0;j<sizeof(*c);j++)if(j<offsetof(DnsSdResponderContext,running)||j>=offsetof(DnsSdResponderContext,running)+sizeof(c->running))assert(((unsigned char *)c)[j]==oldContext[j]);
 for(unsigned k=0;k<3;k++)for(size_t j=0;j<sizeof(*s);j++) {
  if(k<n&&j<sizeof(s[k].state))continue;
  assert(((unsigned char *)&s[k])[j]==oldServices[k*sizeof(*s)+j]);
 }
 for(unsigned k=0;k<n;k++){assert(s[k].state==MDNS_STATE_INIT);stateChecks++;}
 positives++;
}
static void *readOnlyCopy(const void *src,size_t n) {
 long p=sysconf(_SC_PAGESIZE);assert(p>0&&n<=(size_t)p);void *m=mmap(NULL,(size_t)p,PROT_READ|PROT_WRITE,MAP_PRIVATE|MAP_ANONYMOUS,-1,0);assert(m!=MAP_FAILED);memcpy(m,src,n);assert(mprotect(m,(size_t)p,PROT_READ)==0);return m;
}
int main(int argc,char **argv) {
 unsigned mode=argc>1?(unsigned)strtoul(argv[1],NULL,10):0;unsigned stop=argc>2?(unsigned)strtoul(argv[2],NULL,10):0;
 if(mode==0) {
  const int initialRunning[3]={-7,0,9};const unsigned initialState[3]={MDNS_STATE_INIT,MDNS_STATE_PROBING,MDNS_STATE_ANNOUNCING};
  for(unsigned target=0;target<2;target++)for(unsigned n=0;n<4;n++)for(unsigned r=0;r<3;r++)for(unsigned st=0;st<3;st++) {
   DnsSdResponderContext c;DnsSdResponderService s[3];setup(&c,s,n,initialRunning[r],initialState[st]);checkCase(target,&c,s,n);
  }
  for(unsigned target=0;target<2;target++) {
   traceCount=0;assert(call(target,NULL)==ERROR_INVALID_PARAMETER&&traceCount==0);positives++;
   DnsSdResponderContext c;DnsSdResponderService s[3];setup(&c,s,2,7,MDNS_STATE_PROBING);c.netContext=(NetContext *)&readOnlyNetwork;expectedNetwork=c.netContext;checkCase(target,&c,s,2);
   setup(&c,s,0,7,MDNS_STATE_PROBING);c.services=(DnsSdResponderService *)&c.running;checkCase(target,&c,s,0);
  }
  directMutex=1;osAcquireMutex(NULL);osReleaseMutex(NULL);directMutex=0;
  assert(positives==78&&startCalls==39&&stopCalls==39&&lockCalls==76&&unlockCalls==76&&stateChecks==112);
  printf("POSITIVE=%u START=%u STOP=%u LOCK=%u UNLOCK=%u STATE_CHECKS=%u DIRECT_MUTEX=2\n",positives,startCalls,stopCalls,lockCalls,unlockCalls,stateChecks);return 0;
 }
 DnsSdResponderContext c;DnsSdResponderService s[3];setup(&c,s,1,7,MDNS_STATE_PROBING);
 if(mode==1){void *small=malloc(1);assert(small);call(stop,small);}
 else if(mode==2){c.netContext=NULL;expectedNetwork=NULL;call(stop,&c);}
 else if(mode==3){void *ro=readOnlyCopy(&c,sizeof(c));call(stop,ro);}
 else if(mode==4){void *small=malloc(1);assert(small);c.services=small;call(stop,&c);}
 else if(mode==5){c.services=readOnlyCopy(s,sizeof(s));call(stop,&c);}
 else if(mode==6){assert(call(stop,NULL)==NO_ERROR&&"FALSE_NULL_SUCCESS");}
 else if(mode==7){call(stop,&c);assert(c.running==(stop?TRUE:FALSE)&&"FALSE_RUNNING");}
 else if(mode==8){call(stop,&c);assert(s[0].state!=MDNS_STATE_INIT&&"FALSE_STATE");}
 else if(mode==9){call(stop,&c);assert(((unsigned char *)&c)[offsetof(DnsSdResponderContext,interface)]==0xA6&&"FALSE_FRAME");}
 else if(mode==10){directMutex=1;int x=3;osReleaseMutex(NULL);assert(x==4&&"FALSE_MUTEX_MUTATION");}
 else if(mode==11){c.services=(DnsSdResponderService *)&c.running;assert(call(stop,&c)==NO_ERROR);checkTrace();printf("ALIAS_RUNNING target=%u value=%d\n",stop,c.running);return 0;}
 else abort();
 fprintf(stderr,"CONTROL_RETURNED\n");return 99;
}
