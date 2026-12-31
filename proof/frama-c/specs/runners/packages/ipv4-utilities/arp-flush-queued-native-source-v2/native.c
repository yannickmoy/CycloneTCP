#define _DEFAULT_SOURCE 1
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <limits.h>
#include "core/net.h"
#include "core/net_mem.h"
#include "ipv4/arp_cache.h"
#include "debug.h"
_Static_assert(NET_RTOS_SUPPORT==DISABLED && NET_MEM_POOL_SUPPORT==DISABLED && MEM_TRACE_LEVEL<TRACE_LEVEL_DEBUG,"Measured backend");
_Static_assert(ARP_MAX_PENDING_PACKETS==2 && sizeof(uint_t)==4 && sizeof(size_t)==8,"Measured profile");
_Static_assert(_Generic(&arpFlushQueuedPackets,void(*)(NetInterface*,ArpCacheEntry*):1,default:0),"Exact target declaration");
_Static_assert(_Generic(&netBufferFree,void(*)(NetBuffer*):1,default:0),"Exact actual helper");
void __real_free(void*);
void __wrap_free(void*);
_Static_assert(__builtin_types_compatible_p(__typeof__(&free),__typeof__(&__real_free)),"Exact delegated free");
_Static_assert(__builtin_types_compatible_p(__typeof__(&free),__typeof__(&__wrap_free)),"Exact observer type");
static unsigned tracking,got,wanted,total;
static uintptr_t observed[32],expected[32];
void __wrap_free(void *p){if(tracking){assert(got<32);observed[got++]=(uintptr_t)p;}__real_free(p);}
static void begin(void){got=0;wanted=0;tracking=1;}
static void expect(void *p){assert(wanted<32);expected[wanted++]=(uintptr_t)p;}
static void end(void){tracking=0;assert(got==wanted);for(unsigned n=0;n<got;n++)assert(observed[n]==expected[n]);}
static void expect_buffer(NetBuffer *b){for(uint_t j=0;j<b->chunkCount;j++)if(b->chunk[j].size>0 && b->chunk[j].address!=NULL)expect(b->chunk[j].address);expect(b);}
static void quiet(ArpState state,uint_t count,unsigned alias){ArpCacheEntry e;memset(&e,0xA5,sizeof(e));e.state=state;e.queueSize=count;unsigned char before[sizeof(e)];memcpy(before,&e,sizeof(e));begin();arpFlushQueuedPackets(alias?(NetInterface*)&e:NULL,&e);end();assert(e.queueSize==0&&e.state==state);memset(before+offsetof(ArpCacheEntry,queueSize),0,sizeof(e.queueSize));assert(memcmp(before,&e,sizeof(e))==0);total++;}
static void owned(size_t length,uint_t count,unsigned alias){ArpCacheEntry e;memset(&e,0xA5,sizeof(e));e.state=ARP_STATE_INCOMPLETE;e.queueSize=count;e.retransmitCount=17;for(uint_t k=0;k<count;k++){e.queue[k].buffer=netBufferAlloc(length);assert(e.queue[k].buffer);}begin();for(uint_t k=0;k<count;k++)expect_buffer(e.queue[k].buffer);arpFlushQueuedPackets(alias?(NetInterface*)&e:NULL,&e);end();assert(e.queueSize==0&&e.state==ARP_STATE_INCOMPLETE&&e.retransmitCount==17);total++;}
static NetBuffer *sparse(unsigned kind){NetBuffer *b=malloc(sizeof(NetBuffer)+(kind?sizeof(ChunkDesc):0));assert(b);/* Unused native bytes are poison; Eva contexts separately leave them uninitialized. */memset(b,0xA5,sizeof(NetBuffer)+(kind?sizeof(ChunkDesc):0));b->chunkCount=kind?1:0;if(kind){b->chunk[0].size=kind==1?0:5;if(kind==2){b->chunk[0].address=malloc(5);assert(b->chunk[0].address);}}return b;}
static void sparse_case(unsigned kind,uint_t count,unsigned alias){ArpCacheEntry e;e.state=ARP_STATE_INCOMPLETE;e.queueSize=count;for(uint_t k=0;k<count;k++)e.queue[k].buffer=sparse(kind);begin();for(uint_t k=0;k<count;k++)expect_buffer(e.queue[k].buffer);arpFlushQueuedPackets(alias?(NetInterface*)&e:NULL,&e);end();assert(e.queueSize==0&&e.state==ARP_STATE_INCOMPLETE);total++;}
static void caller(unsigned mode){NetInterface i;memset(&i,0xA5,sizeof(i));for(uint_t k=0;k<ARP_CACHE_SIZE;k++)i.arpCache[k].state=ARP_STATE_PERMANENT;if(mode){i.arpCache[0].state=mode==1?ARP_STATE_NONE:ARP_STATE_INCOMPLETE;if(mode>=2)i.arpCache[0].queueSize=mode==2?0:1;if(mode==3){i.arpCache[0].queue[0].buffer=netBufferAlloc(2000);assert(i.arpCache[0].queue[0].buffer);}}begin();if(mode==3)expect_buffer(i.arpCache[0].queue[0].buffer);arpFlushCache(&i);end();if(mode){assert(i.arpCache[0].state==ARP_STATE_NONE&&i.arpCache[0].queueSize==0);}for(uint_t k=mode?1:0;k<ARP_CACHE_SIZE;k++)assert(i.arpCache[k].state==ARP_STATE_PERMANENT);total++;}
static void positive(void){const uint_t counts[]={0,1,2,17,UINT_MAX};for(unsigned s=0;s<=6;s++)if(s!=ARP_STATE_INCOMPLETE)for(unsigned j=0;j<5;j++)for(unsigned a=0;a<2;a++)quiet((ArpState)s,counts[j],a);for(unsigned a=0;a<2;a++)quiet(ARP_STATE_INCOMPLETE,0,a);const size_t lengths[]={0,1,100,1536,2500,4096};for(unsigned l=0;l<6;l++)for(uint_t n=1;n<=2;n++)for(unsigned a=0;a<2;a++)owned(lengths[l],n,a);for(unsigned k=0;k<3;k++)for(uint_t n=1;n<=2;n++)for(unsigned a=0;a<2;a++)sparse_case(k,n,a);for(unsigned m=0;m<4;m++)caller(m);assert(total==102);puts("POSITIVE=102 QUIET=60 EMPTY=2 OWNED=24 SPARSE=12 CALLER=4");}
static void control(unsigned mode){
 if(mode==1){arpFlushQueuedPackets(NULL,NULL);}
 else if(mode==2){void *e=calloc(1,1);assert(e);arpFlushQueuedPackets(NULL,(ArpCacheEntry*)e);}
 else if(mode==3){ArpCacheEntry e;e.state=ARP_STATE_INCOMPLETE;e.queueSize=1;e.queue[0].buffer=NULL;arpFlushQueuedPackets(NULL,&e);}
 else if(mode==4){ArpCacheEntry e;NetBuffer *b=netBufferAlloc(0);assert(b);e.state=ARP_STATE_INCOMPLETE;e.queueSize=2;e.queue[0].buffer=b;e.queue[1].buffer=b;arpFlushQueuedPackets(NULL,&e);}
 else if(mode==5){size_t off=(sizeof(NetBuffer)+_Alignof(ArpCacheEntry)-1)/_Alignof(ArpCacheEntry)*_Alignof(ArpCacheEntry);NetBuffer *b=malloc(off+sizeof(ArpCacheEntry));assert(b);b->chunkCount=0;ArpCacheEntry *e=(ArpCacheEntry*)((unsigned char*)b+off);e->state=ARP_STATE_INCOMPLETE;e->queueSize=1;e->queue[0].buffer=b;arpFlushQueuedPackets(NULL,e);}
 else if(mode==6){NetBuffer *b=malloc(sizeof(NetBuffer));assert(b);b->chunkCount=1;ArpCacheEntry e;e.state=ARP_STATE_INCOMPLETE;e.queueSize=1;e.queue[0].buffer=b;arpFlushQueuedPackets(NULL,&e);}
 else if(mode==7){NetBuffer *b=netBufferAlloc(0);assert(b);ArpCacheEntry e;e.state=ARP_STATE_NONE;e.queueSize=1;e.queue[0].buffer=b;begin();arpFlushQueuedPackets(NULL,&e);tracking=0;assert(got>0&&"FALSE_NONPENDING_FREE");}
 else if(mode==8){ArpCacheEntry e;e.state=ARP_STATE_INCOMPLETE;e.queueSize=0;arpFlushQueuedPackets(NULL,&e);assert(e.state==ARP_STATE_NONE&&"FALSE_STATE_CHANGE");}
 else if(mode==9){ArpCacheEntry e;e.state=ARP_STATE_STALE;e.queueSize=UINT_MAX;arpFlushQueuedPackets(NULL,&e);assert(e.queueSize==UINT_MAX&&"FALSE_COUNT_PRESERVED");}
 else if(mode==10){ArpCacheEntry e;e.state=ARP_STATE_INCOMPLETE;e.queueSize=1;e.queue[0].buffer=netBufferAlloc(0);assert(e.queue[0].buffer);begin();arpFlushQueuedPackets(NULL,&e);tracking=0;assert(got==0&&"FALSE_PENDING_NOT_FREED");}
 else abort();
 fputs("CONTROL_RETURNED\n",stderr);exit(99);
}
int main(int argc,char **argv){if(argc==2)control((unsigned)strtoul(argv[1],NULL,10));else{assert(argc==1);positive();}return 0;}
