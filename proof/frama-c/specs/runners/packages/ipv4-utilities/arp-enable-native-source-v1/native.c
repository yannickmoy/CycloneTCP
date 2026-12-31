#define _DEFAULT_SOURCE 1
#include <assert.h>
#include <limits.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/mman.h>
#include <unistd.h>
#include "core/net.h"
#include "core/net_mem.h"
#include "ipv4/arp_cache.h"
_Static_assert(NET_RTOS_SUPPORT==DISABLED && NET_MEM_POOL_SUPPORT==DISABLED,"Measured backend");
_Static_assert(ARP_CACHE_SIZE==8 && ARP_MAX_PENDING_PACKETS==2 && sizeof(systime_t)==4,"Measured profile");
_Static_assert(_Generic(&arpEnable,error_t(*)(NetInterface*,bool_t):1,default:0),"Exact target type");
systime_t __real_osGetSystemTime(void);systime_t __wrap_osGetSystemTime(void);
void __real_osFreeMem(void*);void __wrap_osFreeMem(void*);
void __real_netLock(NetContext*);void __wrap_netLock(NetContext*);
void __real_netUnlock(NetContext*);void __wrap_netUnlock(NetContext*);
#define CHECK_OBSERVER(n) _Static_assert(__builtin_types_compatible_p(__typeof__(&n),__typeof__(&__real_##n)),"Exact real type"); _Static_assert(__builtin_types_compatible_p(__typeof__(&n),__typeof__(&__wrap_##n)),"Exact observer type")
CHECK_OBSERVER(osGetSystemTime);CHECK_OBSERVER(osFreeMem);CHECK_OBSERVER(netLock);CHECK_OBSERVER(netUnlock);
static unsigned total,calls,frees,locks,unlocks,active,slot_count,expected_free_count;
static unsigned slots[ARP_CACHE_SIZE],free_prefix[ARP_CACHE_SIZE];
static ArpState prior_state[ARP_CACHE_SIZE];
static systime_t samples[ARP_CACHE_SIZE];
static uintptr_t expected_free[64];
static NetInterface *observed;
static NetContext *observed_context;
systime_t __wrap_osGetSystemTime(void){
 systime_t value=__real_osGetSystemTime();
 if(active){assert(observed->enableArp==FALSE);assert(calls<slot_count);unsigned k=slots[calls];assert(observed->arpCache[k].state==prior_state[k]);assert(observed->arpCache[k].queueSize==0);assert(frees==free_prefix[calls]);samples[k]=value;}
 calls++;return value;
}
void __wrap_osFreeMem(void *p){if(active){assert(observed->enableArp==FALSE);assert(frees<expected_free_count && expected_free[frees]==(uintptr_t)p);}frees++;__real_osFreeMem(p);}
void __wrap_netLock(NetContext *p){if(active)assert(p==observed_context);locks++;__real_netLock(p);}
void __wrap_netUnlock(NetContext *p){if(active)assert(p==observed_context);unlocks++;__real_netUnlock(p);}
static void setup(NetInterface *i){memset(i,0xA5,sizeof(*i));i->netContext=observed_context;for(uint_t k=0;k<ARP_CACHE_SIZE;k++)i->arpCache[k].state=ARP_STATE_PERMANENT;}
static void expect_free_buffer(NetBuffer *b){
 assert(b && b->chunkCount<=b->maxChunkCount);
 for(uint_t j=0;j<b->chunkCount;j++)if(b->chunk[j].size){assert(expected_free_count<64);expected_free[expected_free_count++]=(uintptr_t)b->chunk[j].address;}
 assert(expected_free_count<64);expected_free[expected_free_count++]=(uintptr_t)b;
}
static void ignore_bytes(unsigned char *mask,size_t offset,size_t size){assert(offset+size<=sizeof(NetInterface));memset(mask+offset,1,size);}
static void run_case(NetInterface *i){
 unsigned char before[sizeof(*i)],skip[sizeof(*i)];memcpy(before,i,sizeof(*i));memset(skip,0,sizeof(skip));
 observed=i;slot_count=expected_free_count=0;calls=frees=locks=unlocks=0;
 for(uint_t k=0;k<ARP_CACHE_SIZE;k++){
  ArpCacheEntry *e=&i->arpCache[k];prior_state[k]=e->state;
  if(e->state==ARP_STATE_PERMANENT)continue;
  if(e->state==ARP_STATE_INCOMPLETE){
   assert(e->queueSize<=ARP_MAX_PENDING_PACKETS);
   for(uint_t j=0;j<e->queueSize;j++){
    expect_free_buffer(e->queue[j].buffer);
    /* Do not inspect a pointer value after its pointee lifetime ends. */
    ignore_bytes(skip,(size_t)((unsigned char*)&e->queue[j].buffer-(unsigned char*)i),sizeof(e->queue[j].buffer));
   }
  }
  slots[slot_count]=k;free_prefix[slot_count]=expected_free_count;slot_count++;
  ignore_bytes(skip,(size_t)((unsigned char*)&e->state-(unsigned char*)i),sizeof(e->state));
  ignore_bytes(skip,(size_t)((unsigned char*)&e->timestamp-(unsigned char*)i),sizeof(e->timestamp));
  ignore_bytes(skip,(size_t)((unsigned char*)&e->queueSize-(unsigned char*)i),sizeof(e->queueSize));
 }
 ignore_bytes(skip,offsetof(NetInterface,enableArp),sizeof(i->enableArp));
 active=1;
 error_t error=arpEnable(i,FALSE);assert(error==NO_ERROR && i->enableArp==FALSE);
 active=0;
 assert(calls==slot_count && frees==expected_free_count && locks==1 && unlocks==1);
 for(uint_t k=0;k<ARP_CACHE_SIZE;k++)if(prior_state[k]!=ARP_STATE_PERMANENT)assert(i->arpCache[k].state==ARP_STATE_NONE && i->arpCache[k].queueSize==0 && i->arpCache[k].timestamp==samples[k]);
 for(size_t k=0;k<sizeof(*i);k++)if(!skip[k])assert(before[k]==((unsigned char*)i)[k]);
 total++;
}
static NetBuffer *allocate(size_t length){NetBuffer *b=netBufferAlloc(length);assert(b);return b;}
static void positive(void){
 NetInterface i;NetContext c;memset(&c,0xA5,sizeof(c));observed_context=&c;
 const ArpState states[]={ARP_STATE_NONE,ARP_STATE_INCOMPLETE,ARP_STATE_REACHABLE,ARP_STATE_STALE,ARP_STATE_DELAY,ARP_STATE_PROBE,ARP_STATE_PERMANENT,(ArpState)77};
 const systime_t seeds[]={0,1,UINT32_MAX,UINT32_C(0x80000000)};
 for(unsigned mask=0;mask<256;mask++){
  setup(&i);for(uint_t k=0;k<ARP_CACHE_SIZE;k++)if(mask&(1U<<k))i.arpCache[k].state=ARP_STATE_STALE;
  systemTicks=mask;run_case(&i);
 }
 for(unsigned s=0;s<8;s++)for(unsigned t=0;t<4;t++){
  setup(&i);for(uint_t k=0;k<ARP_CACHE_SIZE;k++){i.arpCache[k].state=states[s];if(states[s]==ARP_STATE_INCOMPLETE)i.arpCache[k].queueSize=0;}
  systemTicks=seeds[t];run_case(&i);
 }
 for(uint_t k=0;k<ARP_CACHE_SIZE;k++)for(unsigned count=0;count<=2;count++)for(unsigned length=0;length<2;length++){
  setup(&i);i.arpCache[k].state=ARP_STATE_INCOMPLETE;i.arpCache[k].queueSize=count;
  for(unsigned j=0;j<count;j++)i.arpCache[k].queue[j].buffer=allocate(length?1537:16);
  run_case(&i);
 }
 setup(&i);for(uint_t k=0;k<ARP_CACHE_SIZE;k++){i.arpCache[k].state=ARP_STATE_INCOMPLETE;i.arpCache[k].queueSize=2;for(unsigned j=0;j<2;j++)i.arpCache[k].queue[j].buffer=allocate(16);}run_case(&i);
 const bool_t values[]={1,7,-3,INT_MIN,INT_MAX};
 for(unsigned v=0;v<5;v++){
  memset(&i,0xA5,sizeof(i));i.netContext=&c;unsigned char before[sizeof(i)];memcpy(before,&i,sizeof(i));calls=frees=locks=unlocks=0;
  assert(arpEnable(&i,values[v])==NO_ERROR && i.enableArp==values[v]);
  assert(calls==0 && frees==0 && locks==1 && unlocks==1);
  for(size_t k=0;k<sizeof(i);k++)if(k<offsetof(NetInterface,enableArp)||k>=offsetof(NetInterface,enableArp)+sizeof(i.enableArp))assert(before[k]==((unsigned char*)&i)[k]);
  total++;
 }
 for(unsigned v=0;v<5;v++){
  calls=frees=locks=unlocks=0;
  assert(arpEnable(NULL,v?values[v]:0)==ERROR_INVALID_PARAMETER && calls==0 && frees==0 && locks==0 && unlocks==0);total++;
 }
 /* Actual noRTOS bodies do not write mutex storage; outside inherited writable-context contract. */
 long raw=sysconf(_SC_PAGESIZE);assert(raw>0);size_t page=(size_t)raw,extent=(sizeof(NetContext)+page-1)/page*page;
 void *storage=mmap(NULL,extent,PROT_READ|PROT_WRITE,MAP_PRIVATE|MAP_ANONYMOUS,-1,0);assert(storage!=MAP_FAILED);memset(storage,0xA5,sizeof(NetContext));assert(mprotect(storage,extent,PROT_READ)==0);
 setup(&i);i.netContext=storage;calls=frees=locks=unlocks=0;assert(arpEnable(&i,7)==NO_ERROR && i.enableArp==7 && locks==1 && unlocks==1 && calls==0 && frees==0);assert(munmap(storage,extent)==0);total++;
 assert(total==348);puts("POSITIVE=348 MASKS=256 HOMOGENEOUS=32 PENDING=48 ALL_PENDING=1 ENABLE=5 ABSENT=5 READONLY_CONTEXT=1");
}
static void control(unsigned mode){
 active=0;calls=frees=locks=unlocks=0;systemTicks=1;NetContext c;observed_context=&c;
 if(mode==1){NetInterface i;setup(&i);i.netContext=NULL;(void)arpEnable(&i,7);}
 else if(mode==2){void *p=calloc(1,1);assert(p);(void)arpEnable(p,7);}
 else if(mode==3){long raw=sysconf(_SC_PAGESIZE);assert(raw>0);size_t page=(size_t)raw,extent=(sizeof(NetInterface)+page-1)/page*page;void *p=mmap(NULL,extent,PROT_READ|PROT_WRITE,MAP_PRIVATE|MAP_ANONYMOUS,-1,0);assert(p!=MAP_FAILED);setup(p);((NetInterface*)p)->arpCache[0].state=ARP_STATE_NONE;assert(mprotect(p,extent,PROT_READ)==0);(void)arpEnable(p,7);}
 else if(mode==4){void *p=malloc(sizeof(NetInterface));assert(p);setup(p);volatile uintptr_t saved=(uintptr_t)p;free(p);(void)arpEnable((NetInterface*)saved,7);}
 else if(mode==5){NetInterface i;setup(&i);NetBuffer *b=allocate(16);for(unsigned k=0;k<2;k++){i.arpCache[k].state=ARP_STATE_INCOMPLETE;i.arpCache[k].queueSize=1;i.arpCache[k].queue[0].buffer=b;}(void)arpEnable(&i,0);}
 else if(mode==6){NetInterface i;setup(&i);i.arpCache[0].state=ARP_STATE_INCOMPLETE;i.arpCache[0].queueSize=ARP_MAX_PENDING_PACKETS+1;for(unsigned j=0;j<ARP_MAX_PENDING_PACKETS;j++)i.arpCache[0].queue[j].buffer=allocate(16);(void)arpEnable(&i,0);}
 else if(mode==7){NetInterface i;setup(&i);NetBuffer b;memset(&b,0,sizeof(b));i.arpCache[0].state=ARP_STATE_INCOMPLETE;i.arpCache[0].queueSize=1;i.arpCache[0].queue[0].buffer=&b;(void)arpEnable(&i,0);}
 else if(mode==8){NetInterface i;setup(&i);(void)arpEnable(&i,0);assert(i.arpCache[0].state==ARP_STATE_NONE && "FALSE_PERMANENT_REMOVED");}
 else if(mode==9){NetInterface i;setup(&i);i.arpCache[0].state=ARP_STATE_STALE;(void)arpEnable(&i,0);assert(i.arpCache[0].state==ARP_STATE_STALE && "FALSE_DYNAMIC_UNCHANGED");}
 else if(mode==10){NetInterface i;setup(&i);i.arpCache[0].state=ARP_STATE_NONE;i.arpCache[0].queueSize=2;(void)arpEnable(&i,0);assert(frees>0 && "FALSE_QUIET_QUEUE_FREED");}
 else if(mode==11){NetInterface i;setup(&i);(void)arpEnable(&i,0);assert(calls>0 && "FALSE_PERMANENT_CLOCK");}
 else if(mode==12){NetInterface i;NetContext c;setup(&i);i.netContext=&c;assert(arpEnable(&i,7)==NO_ERROR);assert(i.enableArp==TRUE && "FALSE_ENABLE_NORMALIZED");}
 else abort();
 fputs("CONTROL_RETURNED\n",stderr);exit(99);
}
int main(int argc,char **argv){if(argc==2)control((unsigned)strtoul(argv[1],NULL,10));else{assert(argc==1);positive();}return 0;}
