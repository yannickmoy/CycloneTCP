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
_Static_assert(_Generic(&arpCreateEntry,ArpCacheEntry*(*)(NetInterface*):1,default:0),"Exact borrowed-slot target");
systime_t __real_osGetSystemTime(void);systime_t __wrap_osGetSystemTime(void);
void __real_osFreeMem(void*);void __wrap_osFreeMem(void*);
#define CHECK_OBSERVER(n) _Static_assert(__builtin_types_compatible_p(__typeof__(&n),__typeof__(&__real_##n)),"Exact real type"); _Static_assert(__builtin_types_compatible_p(__typeof__(&n),__typeof__(&__wrap_##n)),"Exact observer type")
CHECK_OBSERVER(osGetSystemTime);CHECK_OBSERVER(osFreeMem);
static unsigned total,calls,frees,active,expected_free_count,control_mode;
static uintptr_t expected_free[64];
static systime_t samples[2],clock_step;
static NetInterface *observed;
static int selected;
static ArpState prior_state;
systime_t __wrap_osGetSystemTime(void){
 systime_t value=__real_osGetSystemTime();
 if(active){assert(calls<2);samples[calls]=value;if(calls==1){assert(selected>=0 && observed->arpCache[selected].state==prior_state);assert(observed->arpCache[selected].queueSize==0 && frees==expected_free_count);}}
 if(control_mode && calls==0)fprintf(stderr,"ACTUAL_CLOCK_PREFIX=%u\n",(unsigned)value);
 /* Simulated external tick advance AFTER an actual sample; no fabricated return. */
 if(active && calls==0)systemTicks+=clock_step;
 calls++;return value;
}
void __wrap_osFreeMem(void *p){if(active)assert(frees<expected_free_count && expected_free[frees]==(uintptr_t)p);frees++;__real_osFreeMem(p);}
static void setup(NetInterface *i){memset(i,0xA5,sizeof(*i));for(uint_t k=0;k<ARP_CACHE_SIZE;k++)i->arpCache[k].state=ARP_STATE_PERMANENT;}
static NetBuffer *allocate(size_t length){NetBuffer *b=netBufferAlloc(length);assert(b);return b;}
static void expect_free_buffer(NetBuffer *b){
 assert(b && b->chunkCount<=b->maxChunkCount);
 for(uint_t j=0;j<b->chunkCount;j++)if(b->chunk[j].size){assert(expected_free_count<64);expected_free[expected_free_count++]=(uintptr_t)b->chunk[j].address;}
 assert(expected_free_count<64);expected_free[expected_free_count++]=(uintptr_t)b;
}
/* Two-pass priority-class oracle, independent of production's incremental selection. */
static int oracle(const NetInterface *i,systime_t time){
 int stale=0,chosen=-1;
 for(uint_t k=0;k<ARP_CACHE_SIZE;k++){if(i->arpCache[k].state==ARP_STATE_NONE)return (int)k;if(i->arpCache[k].state==ARP_STATE_STALE)stale=1;}
 for(uint_t k=0;k<ARP_CACHE_SIZE;k++){
  const ArpCacheEntry *e=&i->arpCache[k];
  if(e->state==ARP_STATE_PERMANENT || (stale && e->state!=ARP_STATE_STALE))continue;
  if(chosen<0)chosen=(int)k;
  else if((uint32_t)(time-e->timestamp)>(uint32_t)(time-i->arpCache[chosen].timestamp))chosen=(int)k;
 }
 return chosen;
}
static void run_case(NetInterface *i,systime_t seed){
 unsigned char before[sizeof(*i)];memcpy(before,i,sizeof(*i));selected=oracle(i,seed);observed=i;
 unsigned first=selected>=0 && i->arpCache[selected].state==ARP_STATE_NONE;
 expected_free_count=0;calls=frees=0;prior_state=selected>=0?i->arpCache[selected].state:ARP_STATE_PERMANENT;
 if(selected>=0 && prior_state==ARP_STATE_INCOMPLETE){ArpCacheEntry *e=&i->arpCache[selected];assert(e->queueSize<=ARP_MAX_PENDING_PACKETS);for(uint_t j=0;j<e->queueSize;j++)expect_free_buffer(e->queue[j].buffer);}
 systemTicks=seed;clock_step=seed&1?3:UINT32_C(0x80000000);active=1;
 ArpCacheEntry *result=arpCreateEntry(i);active=0;
 assert(result==(selected<0?NULL:&i->arpCache[selected]));assert(samples[0]==seed);assert(calls==(selected>=0&&!first?2U:1U));assert(frees==expected_free_count);
 if(calls==2)assert(samples[1]==(systime_t)(seed+clock_step));
 size_t begin=selected<0?sizeof(*i):offsetof(NetInterface,arpCache)+(size_t)selected*sizeof(ArpCacheEntry),end=selected<0?sizeof(*i):begin+sizeof(ArpCacheEntry);
 for(size_t k=0;k<sizeof(*i);k++){unsigned char value=((unsigned char*)i)[k];if(k>=begin&&k<end)assert(value==0);else assert(value==before[k]);}
 total++;
}
static void positive(void){
 NetInterface i;const systime_t seeds[]={0,1,UINT32_MAX,UINT32_C(0x80000000)};
 for(uint_t pos=0;pos<ARP_CACHE_SIZE;pos++)for(unsigned t=0;t<4;t++){
  memset(&i,0xA5,sizeof(i));for(uint_t k=0;k<pos;k++){i.arpCache[k].state=k&1?ARP_STATE_STALE:ARP_STATE_REACHABLE;i.arpCache[k].timestamp=k*17;}
  i.arpCache[pos].state=ARP_STATE_NONE;run_case(&i,seeds[t]);
 }
 for(unsigned t=0;t<4;t++){setup(&i);run_case(&i,seeds[t]);}
 for(unsigned mask=0;mask<256;mask++)for(unsigned t=0;t<4;t++){
  setup(&i);for(uint_t k=0;k<ARP_CACHE_SIZE;k++){i.arpCache[k].state=mask&(1U<<k)?ARP_STATE_STALE:ARP_STATE_REACHABLE;i.arpCache[k].timestamp=(systime_t)(mask*UINT32_C(0x1020304)+k*UINT32_C(0x40000001));}
  run_case(&i,seeds[t]);
 }
 const ArpState states[]={ARP_STATE_INCOMPLETE,ARP_STATE_REACHABLE,ARP_STATE_STALE,ARP_STATE_DELAY,ARP_STATE_PROBE,(ArpState)77};
 for(unsigned s=0;s<6;s++)for(unsigned t=0;t<4;t++){
  setup(&i);for(uint_t k=0;k<ARP_CACHE_SIZE;k++){i.arpCache[k].state=states[s];i.arpCache[k].timestamp=k*19;if(states[s]==ARP_STATE_INCOMPLETE)i.arpCache[k].queueSize=0;}
  run_case(&i,seeds[t]);
 }
 for(unsigned x=0;x<8;x++)for(unsigned y=x+1;y<8;y++)for(unsigned flags=0;flags<4;flags++)for(unsigned t=0;t<4;t++){
  setup(&i);i.arpCache[x].state=flags&1?ARP_STATE_STALE:ARP_STATE_REACHABLE;i.arpCache[y].state=flags&2?ARP_STATE_STALE:ARP_STATE_REACHABLE;i.arpCache[x].timestamp=i.arpCache[y].timestamp=seeds[t];run_case(&i,seeds[t]);
 }
 for(unsigned x=0;x<4;x++)for(unsigned y=0;y<4;y++)for(unsigned t=0;t<4;t++){
  setup(&i);i.arpCache[1].state=i.arpCache[6].state=ARP_STATE_REACHABLE;i.arpCache[1].timestamp=seeds[x];i.arpCache[6].timestamp=seeds[y];run_case(&i,seeds[t]);
 }
 for(uint_t k=0;k<ARP_CACHE_SIZE;k++)for(unsigned count=0;count<=2;count++)for(unsigned length=0;length<2;length++){
  setup(&i);i.arpCache[k].state=ARP_STATE_INCOMPLETE;i.arpCache[k].queueSize=count;
  for(unsigned j=0;j<count;j++)i.arpCache[k].queue[j].buffer=allocate(length?1537:16);
  run_case(&i,1);
 }
 setup(&i);for(uint_t k=0;k<ARP_CACHE_SIZE;k++){i.arpCache[k].state=ARP_STATE_INCOMPLETE;i.arpCache[k].timestamp=k*20;i.arpCache[k].queueSize=2;for(unsigned j=0;j<2;j++)i.arpCache[k].queue[j].buffer=allocate(16);}
 run_case(&i,100);for(uint_t k=0;k<ARP_CACHE_SIZE;k++)if((int)k!=selected)for(unsigned j=0;j<2;j++)netBufferFree(i.arpCache[k].queue[j].buffer);
 long raw=sysconf(_SC_PAGESIZE);assert(raw>0);size_t page=(size_t)raw,extent=(sizeof(NetInterface)+page-1)/page*page;
 void *storage=mmap(NULL,extent,PROT_READ|PROT_WRITE,MAP_PRIVATE|MAP_ANONYMOUS,-1,0);assert(storage!=MAP_FAILED);setup(storage);assert(mprotect(storage,extent,PROT_READ)==0);run_case(storage,UINT32_MAX);assert(munmap(storage,extent)==0);
 assert(total==1646);puts("POSITIVE=1646 FIRST=32 PERMANENT=4 MASKS=1024 HOMOGENEOUS=24 TIES=448 WRAP=64 PENDING=48 ALL_PENDING=1 READONLY=1");
}
static void control(unsigned mode){
 control_mode=mode;active=0;calls=frees=0;systemTicks=1;
 if(mode==1){(void)arpCreateEntry(NULL);}
 else if(mode==2){void *p=calloc(1,1);assert(p);(void)arpCreateEntry(p);}
 else if(mode==3){long raw=sysconf(_SC_PAGESIZE);assert(raw>0);size_t page=(size_t)raw,extent=(sizeof(NetInterface)+page-1)/page*page;void *p=mmap(NULL,extent,PROT_READ|PROT_WRITE,MAP_PRIVATE|MAP_ANONYMOUS,-1,0);assert(p!=MAP_FAILED);setup(p);((NetInterface*)p)->arpCache[0].state=ARP_STATE_NONE;assert(mprotect(p,extent,PROT_READ)==0);(void)arpCreateEntry(p);}
 else if(mode==4){void *p=malloc(sizeof(NetInterface));assert(p);setup(p);volatile uintptr_t saved=(uintptr_t)p;free(p);(void)arpCreateEntry((NetInterface*)saved);}
 else if(mode==5){NetInterface i;setup(&i);NetBuffer *b=allocate(16);i.arpCache[0].state=ARP_STATE_INCOMPLETE;i.arpCache[0].queueSize=2;i.arpCache[0].queue[0].buffer=i.arpCache[0].queue[1].buffer=b;(void)arpCreateEntry(&i);}
 else if(mode==6){NetInterface i;setup(&i);i.arpCache[0].state=ARP_STATE_INCOMPLETE;i.arpCache[0].queueSize=ARP_MAX_PENDING_PACKETS+1;for(unsigned j=0;j<ARP_MAX_PENDING_PACKETS;j++)i.arpCache[0].queue[j].buffer=allocate(16);(void)arpCreateEntry(&i);}
 else if(mode==7){NetInterface i;setup(&i);NetBuffer b;memset(&b,0,sizeof(b));i.arpCache[0].state=ARP_STATE_INCOMPLETE;i.arpCache[0].queueSize=1;i.arpCache[0].queue[0].buffer=&b;(void)arpCreateEntry(&i);}
 else if(mode==8){NetInterface i;setup(&i);i.arpCache[0].state=ARP_STATE_NONE;assert(arpCreateEntry(&i)==&i.arpCache[1] && "FALSE_SECOND_EMPTY");}
 else if(mode==9){NetInterface i;setup(&i);assert(arpCreateEntry(&i)!=NULL && "FALSE_PERMANENT_AVAILABLE");}
 else if(mode==10){NetInterface i;setup(&i);i.arpCache[0].state=ARP_STATE_REACHABLE;i.arpCache[0].timestamp=0;i.arpCache[1].state=ARP_STATE_STALE;i.arpCache[1].timestamp=1;assert(arpCreateEntry(&i)==&i.arpCache[0] && "FALSE_AGE_BEATS_STALE");}
 else if(mode==11){NetInterface i;setup(&i);i.arpCache[0].state=i.arpCache[1].state=ARP_STATE_STALE;i.arpCache[0].timestamp=i.arpCache[1].timestamp=0;assert(arpCreateEntry(&i)==&i.arpCache[1] && "FALSE_LATER_TIE");}
 else if(mode==12){NetInterface i;setup(&i);i.arpCache[0].state=ARP_STATE_STALE;ArpCacheEntry *p=arpCreateEntry(&i);assert(p && p->timestamp==1 && "FALSE_CLOCK_PRESERVED_AFTER_CLEAR");}
 else if(mode==13){NetInterface i;setup(&i);i.arpCache[0].state=ARP_STATE_NONE;(void)arpCreateEntry(&i);assert(calls==0 && "FALSE_EMPTY_SKIPS_CLOCK");}
 else if(mode==14){NetInterface i;setup(&i);i.arpCache[0].state=ARP_STATE_NONE;i.arpCache[1].state=ARP_STATE_INCOMPLETE;i.arpCache[1].queueSize=1;i.arpCache[1].queue[0].buffer=allocate(16);(void)arpCreateEntry(&i);assert(frees>0 && "FALSE_LATER_QUEUE_FREED");}
 else abort();
 fputs("CONTROL_RETURNED\n",stderr);exit(99);
}
int main(int argc,char **argv){if(argc==2)control((unsigned)strtoul(argv[1],NULL,10));else{assert(argc==1);positive();}return 0;}
