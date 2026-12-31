#define _GNU_SOURCE
#include <unistd.h>
#include "core/net.h"
#include "core/net_mem.h"
#include "ipv4/arp.h"
#include "ipv4/arp_cache.h"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/mman.h>
_Static_assert(ARP_CACHE_SIZE==8 && ARP_MAX_PENDING_PACKETS==2,"Measured table sizes");
_Static_assert(NET_RTOS_SUPPORT==DISABLED && sizeof(systime_t)==4,"Measured clock backend");
#if defined(ARP_CHANGE_STATE_HOOK)
#error Unmeasured state hook
#endif
static NetInterface native_iface;
static NetContext native_context;
static unsigned positive,clocks;
static int observe;
systime_t __real_osGetSystemTime(void);
systime_t __wrap_osGetSystemTime(void){if(observe)clocks++;return __real_osGetSystemTime();}
_Static_assert(_Generic(&arpRemoveStaticEntry,error_t(*)(NetInterface*,Ipv4Addr):1,default:0),"Target prototype");
_Static_assert(__builtin_types_compatible_p(__typeof__(&osGetSystemTime),__typeof__(&__real_osGetSystemTime)),"Actual clock declaration");
_Static_assert(__builtin_types_compatible_p(__typeof__(&osGetSystemTime),__typeof__(&__wrap_osGetSystemTime)),"Exact delegate type");
_Static_assert(_Generic(&systemTicks,volatile systime_t*:1,default:0),"Actual volatile clock object");
static void setup(void){
 memset(&native_iface,0xa5,sizeof(native_iface));memset(&native_context,0xa5,sizeof(native_context));
 native_iface.netContext=&native_context;systemTicks=123;clocks=0;observe=0;
 for(unsigned k=0;k<ARP_CACHE_SIZE;k++){
  native_iface.arpCache[k].state=ARP_STATE_PERMANENT;native_iface.arpCache[k].ipAddr=100+k;
  native_iface.arpCache[k].timestamp=40+k;native_iface.arpCache[k].queueSize=0;
 }
}
static void check(unsigned slot,ArpState state,Ipv4Addr ip){
 setup();native_iface.arpCache[slot].state=state;native_iface.arpCache[slot].ipAddr=ip;
 NetInterface expected;NetContext ctx;memcpy(&expected,&native_iface,sizeof(expected));memcpy(&ctx,&native_context,sizeof(ctx));
 if(state==ARP_STATE_PERMANENT){expected.arpCache[slot].state=ARP_STATE_NONE;expected.arpCache[slot].timestamp=123;}
 observe=1;error_t r=arpRemoveStaticEntry(&native_iface,ip);observe=0;
 assert(r==(state==ARP_STATE_PERMANENT?NO_ERROR:ERROR_NOT_FOUND));
 assert(clocks==(state==ARP_STATE_PERMANENT?1u:0u));
 assert(memcmp(&expected,&native_iface,sizeof(expected))==0);assert(memcmp(&ctx,&native_context,sizeof(ctx))==0);positive++;
}
static void queued_canaries(void){
 setup();NetBuffer *q0=malloc(sizeof(*q0));NetBuffer *q1=malloc(sizeof(*q1));assert(q0 && q1);
 memset(q0,0,sizeof(*q0));memset(q1,0,sizeof(*q1));
 native_iface.arpCache[0].ipAddr=777;native_iface.arpCache[0].queueSize=2;native_iface.arpCache[0].queue[0].buffer=q0;native_iface.arpCache[0].queue[1].buffer=q1;
 NetInterface expected;memcpy(&expected,&native_iface,sizeof(expected));expected.arpCache[0].state=ARP_STATE_NONE;expected.arpCache[0].timestamp=123;
 observe=1;assert(arpRemoveStaticEntry(&native_iface,777)==NO_ERROR);observe=0;
 assert(clocks==1 && memcmp(&expected,&native_iface,sizeof(expected))==0);assert(q0->chunkCount==0 && q1->chunkCount==0);
 /* The target never dereferences these storage canaries. They are not factory-created packets. */
 free(q0);free(q1);positive++;
}
static void quiet(void){
 assert(arpRemoveStaticEntry(NULL,0)==ERROR_INVALID_PARAMETER);positive++;
 assert(arpRemoveStaticEntry(NULL,UINT32_MAX)==ERROR_INVALID_PARAMETER);positive++;
 setup();for(unsigned k=0;k<ARP_CACHE_SIZE;k++)native_iface.arpCache[k].state=ARP_STATE_NONE;
 NetInterface expected;memcpy(&expected,&native_iface,sizeof(expected));observe=1;assert(arpRemoveStaticEntry(&native_iface,777)==ERROR_NOT_FOUND);observe=0;
 assert(clocks==0 && memcmp(&expected,&native_iface,sizeof(expected))==0);positive++;
 setup();memcpy(&expected,&native_iface,sizeof(expected));observe=1;assert(arpRemoveStaticEntry(&native_iface,777)==ERROR_NOT_FOUND);observe=0;
 assert(clocks==0 && memcmp(&expected,&native_iface,sizeof(expected))==0);positive++;
 setup();native_iface.arpCache[0].state=ARP_STATE_REACHABLE;native_iface.arpCache[0].ipAddr=777;native_iface.arpCache[1].ipAddr=777;
 memcpy(&expected,&native_iface,sizeof(expected));observe=1;assert(arpRemoveStaticEntry(&native_iface,777)==ERROR_NOT_FOUND);observe=0;
 assert(clocks==0 && memcmp(&expected,&native_iface,sizeof(expected))==0);positive++;
 setup();native_iface.arpCache[0].ipAddr=777;native_iface.arpCache[1].ipAddr=777;memcpy(&expected,&native_iface,sizeof(expected));expected.arpCache[0].state=ARP_STATE_NONE;expected.arpCache[0].timestamp=123;
 observe=1;assert(arpRemoveStaticEntry(&native_iface,777)==NO_ERROR);observe=0;assert(clocks==1 && memcmp(&expected,&native_iface,sizeof(expected))==0);positive++;
 setup();static const NetInterface readonly_empty={.netContext=&native_context};observe=1;assert(arpRemoveStaticEntry((NetInterface*)&readonly_empty,777)==ERROR_NOT_FOUND);observe=0;assert(clocks==0);positive++;
 setup();static const NetInterface readonly_dynamic={.netContext=&native_context,.arpCache={{.state=ARP_STATE_REACHABLE,.ipAddr=777}}};observe=1;assert(arpRemoveStaticEntry((NetInterface*)&readonly_dynamic,777)==ERROR_NOT_FOUND);observe=0;assert(clocks==0);positive++;
 setup();NetInterface sparse;NetContext sparse_ctx;sparse.netContext=&sparse_ctx;sparse.arpCache[0].state=ARP_STATE_PERMANENT;sparse.arpCache[0].ipAddr=777;
 observe=1;assert(arpRemoveStaticEntry(&sparse,777)==NO_ERROR);observe=0;assert(clocks==1 && sparse.arpCache[0].state==ARP_STATE_NONE && sparse.arpCache[0].timestamp==123);positive++;
 queued_canaries();
}
static void controls(int m){
 setup();native_iface.arpCache[0].ipAddr=777;
 if(m==1){void *p=malloc(1);assert(p);arpRemoveStaticEntry(p,777);}
 else if(m==2){native_iface.netContext=NULL;arpRemoveStaticEntry(&native_iface,777);}
 else if(m==3){long page=sysconf(_SC_PAGESIZE);assert(page>0);size_t extent=((sizeof(native_iface)+(size_t)page-1)/(size_t)page)*(size_t)page;void *p=mmap(NULL,extent,PROT_READ|PROT_WRITE,MAP_PRIVATE|MAP_ANONYMOUS,-1,0);assert(p!=MAP_FAILED);memcpy(p,&native_iface,sizeof(native_iface));assert(mprotect(p,extent,PROT_READ)==0);arpRemoveStaticEntry(p,777);}
 else if(m==4){NetInterface *p=malloc(sizeof(*p));assert(p);memcpy(p,&native_iface,sizeof(*p));osFreeMem(p);arpRemoveStaticEntry(p,777);}
 else if(m==5){check(0,ARP_STATE_PERMANENT,777);assert(native_iface.arpCache[0].state==ARP_STATE_PERMANENT && "FALSE_PERMANENT_RETAINED");}
 else if(m==6){check(0,ARP_STATE_REACHABLE,777);assert(clocks==1 && "FALSE_ALWAYS_CLOCK");}
 else if(m==7){assert(arpRemoveStaticEntry(NULL,777)==NO_ERROR && "FALSE_NULL_SUCCESS");}
 else if(m==8){native_iface.arpCache[0].state=ARP_STATE_REACHABLE;native_iface.arpCache[1].ipAddr=777;assert(arpRemoveStaticEntry(&native_iface,777)==NO_ERROR && "FALSE_DUPLICATE_SKIPPED");}
 else if(m==9){queued_canaries();assert(native_iface.arpCache[0].queueSize==0 && "FALSE_QUEUE_CLEANUP");}
 else if(m==10){check(0,ARP_STATE_PERMANENT,777);assert(native_iface.arpCache[1].state!=ARP_STATE_PERMANENT && "FALSE_OTHER_SLOT_CHANGED");}
 else abort();
 fputs("CONTROL_RETURNED\n",stderr);exit(99);
}
int main(int argc,char **argv){
 if(argc>1){controls(atoi(argv[1]));return 99;}quiet();
 const ArpState states[]={ARP_STATE_INCOMPLETE,ARP_STATE_REACHABLE,ARP_STATE_STALE,ARP_STATE_DELAY,ARP_STATE_PROBE,ARP_STATE_PERMANENT,(ArpState)77};
 const Ipv4Addr ips[]={0,777,UINT32_MAX};
 for(unsigned k=0;k<ARP_CACHE_SIZE;k++)for(unsigned s=0;s<7;s++)for(unsigned ip=0;ip<3;ip++)check(k,states[s],ips[ip]);
 assert(positive==178);printf("POSITIVE=%u QUIET=10 MATRIX=168\n",positive);return 0;
}
