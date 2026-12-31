#include <limits.h>
#include "core/net.h"
#include "core/net_mem.h"
#include "ipv4/arp_cache.h"

void permanentSparse(void) {
   NetInterface i;
   for(uint_t k=0;k<ARP_CACHE_SIZE;k++) i.arpCache[k].state=ARP_STATE_PERMANENT;
   arpFlushCache(&i);
   //@ assert permanent_states: \forall integer k; 0 <= k < ARP_CACHE_SIZE ==> i.arpCache[k].state == ARP_STATE_PERMANENT;
}
void permanentFrame(void) {
   NetInterface i;
   for(uint_t k=0;k<ARP_CACHE_SIZE;k++) { i.arpCache[k].state=ARP_STATE_PERMANENT; i.arpCache[k].queueSize=UINT_MAX; i.arpCache[k].timestamp=31; }
   arpFlushCache(&i);
   //@ assert counts_untouched: \forall integer k; 0 <= k < ARP_CACHE_SIZE ==> i.arpCache[k].queueSize == UINT_MAX;
   //@ assert timestamps_untouched: \forall integer k; 0 <= k < ARP_CACHE_SIZE ==> i.arpCache[k].timestamp == 31;
}
void allNone(void) {
   NetInterface i; for(uint_t k=0;k<ARP_CACHE_SIZE;k++) i.arpCache[k].state=ARP_STATE_NONE;
   arpFlushCache(&i);
   //@ assert states_none: \forall integer k; 0 <= k < ARP_CACHE_SIZE ==> i.arpCache[k].state == ARP_STATE_NONE;
   //@ assert queues_empty: \forall integer k; 0 <= k < ARP_CACHE_SIZE ==> i.arpCache[k].queueSize == 0;
}
void allEmptyPending(void) {
   NetInterface i; for(uint_t k=0;k<ARP_CACHE_SIZE;k++) { i.arpCache[k].state=ARP_STATE_INCOMPLETE; i.arpCache[k].queueSize=0; }
   arpFlushCache(&i);
   //@ assert states_none: \forall integer k; 0 <= k < ARP_CACHE_SIZE ==> i.arpCache[k].state == ARP_STATE_NONE;
}
void mixedQuiet(void) {
   NetInterface i; for(uint_t k=0;k<ARP_CACHE_SIZE;k++) i.arpCache[k].state=(k%2)?ARP_STATE_PERMANENT:ARP_STATE_STALE;
   arpFlushCache(&i);
   //@ assert expected_states: \forall integer k; 0 <= k < ARP_CACHE_SIZE ==> i.arpCache[k].state == ((k%2)?ARP_STATE_PERMANENT:ARP_STATE_NONE);
}
void unknownStates(void) {
   NetInterface i; for(uint_t k=0;k<ARP_CACHE_SIZE;k++) i.arpCache[k].state=(ArpState)77;
   arpFlushCache(&i);
}
void firstEmpty(void) {
   NetInterface i; for(uint_t k=0;k<ARP_CACHE_SIZE;k++) i.arpCache[k].state=ARP_STATE_PERMANENT;
   i.arpCache[0].state=ARP_STATE_INCOMPLETE;i.arpCache[0].queueSize=0;arpFlushCache(&i);
}
void lastDynamic(void) {
   NetInterface i; for(uint_t k=0;k<ARP_CACHE_SIZE;k++) i.arpCache[k].state=ARP_STATE_PERMANENT;
   i.arpCache[ARP_CACHE_SIZE-1].state=ARP_STATE_PROBE;arpFlushCache(&i);
}
void actualAllocation(void) {
   NetInterface i; for(uint_t k=0;k<ARP_CACHE_SIZE;k++) i.arpCache[k].state=ARP_STATE_PERMANENT;
   NetBuffer *buffer=netBufferAlloc(16);if(buffer==NULL)return;
   i.arpCache[0].state=ARP_STATE_INCOMPLETE;i.arpCache[0].queueSize=1;i.arpCache[0].queue[0].buffer=buffer;
   arpFlushCache(&i);
   //@ assert released_count: i.arpCache[0].queueSize == 0;
}
void helperQuiet(void) { ArpCacheEntry e;e.state=ARP_STATE_STALE;arpFlushQueuedPackets(NULL,&e); }
void helperEmpty(void) { ArpCacheEntry e;e.state=ARP_STATE_INCOMPLETE;e.queueSize=0;arpFlushQueuedPackets(NULL,&e); }
void helperState(void) { ArpCacheEntry e;arpChangeState(&e,ARP_STATE_NONE); }
void helperLock(void) { NetContext c;netLock(&c);netUnlock(&c); }
void callerNull(void) { error_t e=arpEnable(NULL,FALSE);(void)e; }
void callerEnable(void) { NetInterface i;NetContext c;i.netContext=&c;error_t e=arpEnable(&i,7);(void)e; }
void callerDisablePermanent(void) {
   NetInterface i;NetContext c;i.netContext=&c;
   for(uint_t k=0;k<ARP_CACHE_SIZE;k++)i.arpCache[k].state=ARP_STATE_PERMANENT;
   error_t e=arpEnable(&i,FALSE);(void)e;
}
void callerDisableMixed(void) {
   NetInterface i;NetContext c;i.netContext=&c;
   for(uint_t k=0;k<ARP_CACHE_SIZE;k++)i.arpCache[k].state=(k%2)?ARP_STATE_PERMANENT:ARP_STATE_NONE;
   error_t e=arpEnable(&i,FALSE);(void)e;
}
/*@ ensures negative_post: \false; */
void falsePermanent(void) {
   NetInterface i;for(uint_t k=0;k<ARP_CACHE_SIZE;k++)i.arpCache[k].state=ARP_STATE_PERMANENT;arpFlushCache(&i);
}
/*@ ensures negative_post: \false; */
void falseMixed(void) {
   NetInterface i;for(uint_t k=0;k<ARP_CACHE_SIZE;k++)i.arpCache[k].state=ARP_STATE_PERMANENT;
   i.arpCache[0].state=ARP_STATE_NONE;arpFlushCache(&i);
}
void nullInterface(void) { arpFlushCache(NULL); }
void tinyInterface(void) { unsigned char bytes[1];arpFlushCache((NetInterface*)bytes); }
void missingState(void) { NetInterface i;for(uint_t k=1;k<ARP_CACHE_SIZE;k++)i.arpCache[k].state=ARP_STATE_PERMANENT;arpFlushCache(&i); }
void missingQueueCount(void) { NetInterface i;for(uint_t k=0;k<ARP_CACHE_SIZE;k++)i.arpCache[k].state=ARP_STATE_PERMANENT;i.arpCache[0].state=ARP_STATE_INCOMPLETE;arpFlushCache(&i); }
void excessiveQueue(void) { NetInterface i;for(uint_t k=0;k<ARP_CACHE_SIZE;k++)i.arpCache[k].state=ARP_STATE_PERMANENT;i.arpCache[0].state=ARP_STATE_INCOMPLETE;i.arpCache[0].queueSize=ARP_MAX_PENDING_PACKETS+1;arpFlushCache(&i); }
