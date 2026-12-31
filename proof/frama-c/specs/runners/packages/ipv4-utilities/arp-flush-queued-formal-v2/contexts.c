#include "core/net.h"
#include "core/net_mem.h"
#include "ipv4/arp_cache.h"
#include <stdlib.h>
#include <limits.h>

void quietNone(void) { ArpCacheEntry e; e.state=ARP_STATE_NONE; arpFlushQueuedPackets(NULL,&e); /*@ assert emptied: e.queueSize==0; */ }
void quietPermanent(void) { ArpCacheEntry e; e.state=ARP_STATE_PERMANENT; arpFlushQueuedPackets(NULL,&e); /*@ assert unchanged_state: e.state==ARP_STATE_PERMANENT; */ }
void quietHuge(void) { ArpCacheEntry e; e.state=ARP_STATE_STALE; e.queueSize=UINT_MAX; arpFlushQueuedPackets(NULL,&e); /*@ assert emptied: e.queueSize==0; */ }
void emptyPending(void) { ArpCacheEntry e; e.state=ARP_STATE_INCOMPLETE; e.queueSize=0; arpFlushQueuedPackets(NULL,&e); /*@ assert emptied: e.queueSize==0; */ }
void unusedInterfaceAlias(void) { ArpCacheEntry e; e.state=ARP_STATE_NONE; arpFlushQueuedPackets((NetInterface*)&e,&e); /*@ assert emptied: e.queueSize==0; */ }
void queueOne(void) { ArpCacheEntry e; NetBuffer *b=netBufferAlloc(0); if(b!=NULL) { e.state=ARP_STATE_INCOMPLETE; e.queueSize=1; e.queue[0].buffer=b; arpFlushQueuedPackets(NULL,&e); /*@ assert emptied: e.queueSize==0; */ } }
void queueTwo(void) { ArpCacheEntry e; NetBuffer *a=netBufferAlloc(1); if(a!=NULL) { NetBuffer *b=netBufferAlloc(2000); if(b!=NULL) { e.state=ARP_STATE_INCOMPLETE; e.queueSize=2; e.queue[0].buffer=a; e.queue[1].buffer=b; arpFlushQueuedPackets(NULL,&e); /*@ assert emptied: e.queueSize==0; */ } else netBufferFree(a); } }
void queueSparseZero(void) { ArpCacheEntry e; NetBuffer *b=malloc(sizeof(NetBuffer)); if(b!=NULL) { b->chunkCount=0; e.state=ARP_STATE_INCOMPLETE; e.queueSize=1; e.queue[0].buffer=b; arpFlushQueuedPackets(NULL,&e); /*@ assert emptied: e.queueSize==0; */ } }
void queueSparseChunk(void) { ArpCacheEntry e; NetBuffer *b=malloc(sizeof(NetBuffer)+sizeof(ChunkDesc)); if(b!=NULL) { b->chunkCount=1; b->chunk[0].size=0; e.state=ARP_STATE_INCOMPLETE; e.queueSize=1; e.queue[0].buffer=b; arpFlushQueuedPackets(NULL,&e); /*@ assert emptied: e.queueSize==0; */ } }
void queueOwnedChunk(void) { ArpCacheEntry e; NetBuffer *b=malloc(sizeof(NetBuffer)+sizeof(ChunkDesc)); if(b!=NULL) { void *p=malloc(7); if(p!=NULL) { b->chunkCount=1; b->maxChunkCount=1; b->chunk[0].size=7; b->chunk[0].length=7; b->chunk[0].address=p; e.state=ARP_STATE_INCOMPLETE; e.queueSize=1; e.queue[0].buffer=b; arpFlushQueuedPackets(NULL,&e); /*@ assert emptied: e.queueSize==0; */ } else free(b); } }
void helperFreeNull(void) { memPoolFree(NULL); }
void helperSetLengthZero(void) { NetBuffer *b=malloc(sizeof(NetBuffer)); if(b!=NULL) { b->chunkCount=0; b->maxChunkCount=0; error_t e=netBufferSetLength(b,0); /*@ assert zero_success: e==NO_ERROR; */ (void)e; free(b); } }
void helperFreeSparse(void) { NetBuffer *b=malloc(sizeof(NetBuffer)); if(b!=NULL) { b->chunkCount=0; netBufferFree(b); } }
void callerAllPermanent(void) { NetInterface i; uint_t k; for(k=0;k<ARP_CACHE_SIZE;k++) i.arpCache[k].state=ARP_STATE_PERMANENT; arpFlushCache(&i); /*@ assert kept: i.arpCache[0].state==ARP_STATE_PERMANENT; */ }
void callerOneNone(void) { NetInterface i; uint_t k; for(k=0;k<ARP_CACHE_SIZE;k++) i.arpCache[k].state=ARP_STATE_PERMANENT; i.arpCache[0].state=ARP_STATE_NONE; arpFlushCache(&i); /*@ assert emptied: i.arpCache[0].queueSize==0; */ }
void callerOneEmpty(void) { NetInterface i; uint_t k; for(k=0;k<ARP_CACHE_SIZE;k++) i.arpCache[k].state=ARP_STATE_PERMANENT; i.arpCache[0].state=ARP_STATE_INCOMPLETE; i.arpCache[0].queueSize=0; arpFlushCache(&i); /*@ assert changed: i.arpCache[0].state==ARP_STATE_NONE; */ }
/*@ ensures negative_post: \false; */
void falseQuiet(void) { ArpCacheEntry e; e.state=ARP_STATE_NONE; arpFlushQueuedPackets(NULL,&e); }
/*@ ensures negative_post: \false; */
void falseEmpty(void) { ArpCacheEntry e; e.state=ARP_STATE_INCOMPLETE; e.queueSize=0; arpFlushQueuedPackets(NULL,&e); }
void missingState(void) { ArpCacheEntry e; arpFlushQueuedPackets(NULL,&e); }
void missingCount(void) { ArpCacheEntry e; e.state=ARP_STATE_INCOMPLETE; arpFlushQueuedPackets(NULL,&e); }
void missingBuffer(void) { ArpCacheEntry e; e.state=ARP_STATE_INCOMPLETE; e.queueSize=1; arpFlushQueuedPackets(NULL,&e); }
void missingNull(void) { arpFlushQueuedPackets(NULL,NULL); }
void oversizedQueue(void) { ArpCacheEntry e; e.state=ARP_STATE_INCOMPLETE; e.queueSize=ARP_MAX_PENDING_PACKETS+1; arpFlushQueuedPackets(NULL,&e); }
void queueNullBuffer(void) { ArpCacheEntry e; e.state=ARP_STATE_INCOMPLETE; e.queueSize=1; e.queue[0].buffer=NULL; arpFlushQueuedPackets(NULL,&e); }
void queueDuplicate(void) { ArpCacheEntry e; NetBuffer *b=netBufferAlloc(0); if(b!=NULL) { e.state=ARP_STATE_INCOMPLETE; e.queueSize=2; e.queue[0].buffer=b; e.queue[1].buffer=b; arpFlushQueuedPackets(NULL,&e); } }
