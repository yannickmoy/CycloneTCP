#define _DEFAULT_SOURCE 1
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/mman.h>
#include <unistd.h>
#include "core/net.h"
#include "ipv4/arp_cache.h"
_Static_assert(NET_RTOS_SUPPORT==DISABLED && NET_MEM_POOL_SUPPORT==DISABLED,"Measured backend");
_Static_assert(ARP_CACHE_SIZE==8 && sizeof(systime_t)==4,"Measured profile");
_Static_assert(offsetof(ArpCacheEntry,state)==0 && offsetof(ArpCacheEntry,timestamp)==16,"Measured layout");
_Static_assert(_Generic(&arpChangeState,void(*)(ArpCacheEntry*,ArpState):1,default:0),"Exact target type");
_Static_assert(_Generic(&systemTicks,volatile systime_t*:1,default:0),"Actual volatile clock");
systime_t __real_osGetSystemTime(void);
systime_t __wrap_osGetSystemTime(void);
_Static_assert(__builtin_types_compatible_p(__typeof__(&osGetSystemTime),__typeof__(&__real_osGetSystemTime)),"Exact real clock type");
_Static_assert(__builtin_types_compatible_p(__typeof__(&osGetSystemTime),__typeof__(&__wrap_osGetSystemTime)),"Exact observer type");
static unsigned calls,total;
static systime_t sampled;
systime_t __wrap_osGetSystemTime(void){systime_t result=__real_osGetSystemTime();sampled=result;calls++;return result;}
static void direct(ArpState next,systime_t seed,unsigned same){
 ArpCacheEntry e;memset(&e,0xA5,sizeof(e));e.state=same?next:ARP_STATE_NONE;e.timestamp=42;
 unsigned char expected[sizeof(e)];memcpy(expected,&e,sizeof(e));systemTicks=seed;calls=0;
 arpChangeState(&e,next);assert(calls==1 && e.state==next && e.timestamp==sampled);
 memcpy(expected+offsetof(ArpCacheEntry,state),&next,sizeof(next));
 memcpy(expected+offsetof(ArpCacheEntry,timestamp),&sampled,sizeof(sampled));
 assert(memcmp(expected,&e,sizeof(e))==0);total++;
}
static void readonly_tail(ArpState next){
 long raw=sysconf(_SC_PAGESIZE);assert(raw>0);size_t page=(size_t)raw;
 unsigned char *storage=mmap(NULL,page*2,PROT_READ|PROT_WRITE,MAP_PRIVATE|MAP_ANONYMOUS,-1,0);assert(storage!=MAP_FAILED);
 ArpCacheEntry *e=(ArpCacheEntry*)(storage+page-24);assert(sizeof(*e)<page);memset(e,0xA5,sizeof(*e));
 assert(mprotect(storage+page,page,PROT_READ)==0);systemTicks=17;calls=0;
 arpChangeState(e,next);assert(calls==1 && e->state==next && e->timestamp==sampled);
 assert(munmap(storage,page*2)==0);total++;
}
static void helper(systime_t seed){systemTicks=seed;calls=0;systime_t value=osGetSystemTime();assert(calls==1 && value==sampled);total++;}
static void caller(unsigned mode){
 NetInterface i;memset(&i,0xA5,sizeof(i));for(uint_t k=0;k<ARP_CACHE_SIZE;k++)i.arpCache[k].state=ARP_STATE_PERMANENT;
 if(mode){i.arpCache[0].state=mode==1?ARP_STATE_NONE:ARP_STATE_INCOMPLETE;if(mode==2)i.arpCache[0].queueSize=0;}
 systemTicks=9;calls=0;arpFlushCache(&i);assert(calls==(mode?1U:0U));
 if(mode)assert(i.arpCache[0].state==ARP_STATE_NONE && i.arpCache[0].timestamp==sampled && i.arpCache[0].queueSize==0);
 for(uint_t k=mode?1:0;k<ARP_CACHE_SIZE;k++)assert(i.arpCache[k].state==ARP_STATE_PERMANENT);
 total++;
}
static void positive(void){
 const ArpState states[]={ARP_STATE_NONE,ARP_STATE_INCOMPLETE,ARP_STATE_REACHABLE,ARP_STATE_STALE,ARP_STATE_DELAY,ARP_STATE_PROBE,ARP_STATE_PERMANENT,(ArpState)77};
 const systime_t seeds[]={0,1,UINT32_MAX,UINT32_C(0x80000000)};
 for(unsigned s=0;s<8;s++)for(unsigned t=0;t<4;t++)for(unsigned a=0;a<2;a++)direct(states[s],seeds[t],a);
 readonly_tail(ARP_STATE_NONE);readonly_tail((ArpState)77);helper(0);helper(UINT32_MAX);for(unsigned m=0;m<3;m++)caller(m);
 assert(total==71);puts("POSITIVE=71 DIRECT=64 READONLY_TAIL=2 HELPER=2 CALLER=3");
}
static void control(unsigned mode){
 systemTicks=1;calls=0;
 if(mode==1){arpChangeState(NULL,ARP_STATE_NONE);}
 else if(mode==2){void *p=calloc(1,1);assert(p);arpChangeState((ArpCacheEntry*)p,ARP_STATE_NONE);}
 else if(mode==3){long raw=sysconf(_SC_PAGESIZE);assert(raw>0);size_t page=(size_t)raw;void *p=mmap(NULL,page,PROT_READ|PROT_WRITE,MAP_PRIVATE|MAP_ANONYMOUS,-1,0);assert(p!=MAP_FAILED);assert(mprotect(p,page,PROT_READ)==0);arpChangeState((ArpCacheEntry*)p,ARP_STATE_NONE);}
 else if(mode==4){void *p=malloc(sizeof(ArpCacheEntry));assert(p);volatile uintptr_t saved=(uintptr_t)p;free(p);arpChangeState((ArpCacheEntry*)saved,ARP_STATE_NONE);}
 else if(mode==5){ArpCacheEntry e;e.state=ARP_STATE_NONE;arpChangeState(&e,ARP_STATE_REACHABLE);assert(e.state==ARP_STATE_NONE && "FALSE_STATE_UNCHANGED");}
 else if(mode==6){ArpCacheEntry e;e.state=ARP_STATE_NONE;e.timestamp=42;arpChangeState(&e,ARP_STATE_NONE);assert(e.timestamp==42 && "FALSE_SAME_STATE_NO_REFRESH");}
 else if(mode==7){ArpCacheEntry e;arpChangeState(&e,ARP_STATE_NONE);assert(e.timestamp!=sampled && "FALSE_TIMESTAMP");}
 else if(mode==8){ArpCacheEntry e;e.retransmitCount=17;arpChangeState(&e,ARP_STATE_NONE);assert(e.retransmitCount!=17 && "FALSE_UNRELATED_FIELD_CHANGE");}
 else abort();
 fputs("CONTROL_RETURNED\n",stderr);exit(99);
}
int main(int argc,char **argv){if(argc==2)control((unsigned)strtoul(argv[1],NULL,10));else{assert(argc==1);positive();}return 0;}
