#include <limits.h>
#include "core/net.h"
#include "core/net_mem.h"
#include "ipv4/arp.h"
#include "ipv4/arp_cache.h"

void absentZero(void) {
 error_t r=arpEnable(NULL,FALSE);(void)r;
 //@ assert rejected: r == ERROR_INVALID_PARAMETER;
}
void absentNonzero(void) {
 error_t r=arpEnable(NULL,INT_MIN);(void)r;
 //@ assert rejected: r == ERROR_INVALID_PARAMETER;
}
void enableSparse(void) {
 NetInterface i;NetContext c;i.netContext=&c;
 error_t r=arpEnable(&i,7);(void)r;
 //@ assert returned: r == NO_ERROR;
 //@ assert exact_flag: i.enableArp == 7;
 //@ assert context_preserved: i.netContext == &c;
}
void enableNegative(void) {
 NetInterface i;NetContext c;i.netContext=&c;error_t r=arpEnable(&i,-3);(void)r;
 //@ assert exact_flag: i.enableArp == -3;
}
void enableMaximum(void) {
 NetInterface i;NetContext c;i.netContext=&c;error_t r=arpEnable(&i,INT_MAX);(void)r;
 //@ assert exact_flag: i.enableArp == INT_MAX;
}
void disablePermanent(void) {
 NetInterface i;NetContext c;i.netContext=&c;
 for(uint_t k=0;k<ARP_CACHE_SIZE;k++)i.arpCache[k].state=ARP_STATE_PERMANENT;
 error_t r=arpEnable(&i,0);(void)r;
 //@ assert returned: r == NO_ERROR;
 //@ assert flag_disabled: i.enableArp == 0;
 //@ assert untouched: \forall integer k; 0 <= k < ARP_CACHE_SIZE ==> i.arpCache[k].state == ARP_STATE_PERMANENT;
}
void disableNone(void) {
 NetInterface i;NetContext c;i.netContext=&c;
 for(uint_t k=0;k<ARP_CACHE_SIZE;k++)i.arpCache[k].state=ARP_STATE_NONE;
 error_t r=arpEnable(&i,0);(void)r;
 //@ assert empty: \forall integer k; 0 <= k < ARP_CACHE_SIZE ==> i.arpCache[k].queueSize == 0;
}
void disableEmpty(void) {
 NetInterface i;NetContext c;i.netContext=&c;
 for(uint_t k=0;k<ARP_CACHE_SIZE;k++){i.arpCache[k].state=ARP_STATE_INCOMPLETE;i.arpCache[k].queueSize=0;}
 error_t r=arpEnable(&i,0);(void)r;
 //@ assert cleared: \forall integer k; 0 <= k < ARP_CACHE_SIZE ==> i.arpCache[k].state == ARP_STATE_NONE;
}
void disableMixed(void) {
 NetInterface i;NetContext c;i.netContext=&c;
 for(uint_t k=0;k<ARP_CACHE_SIZE;k++)i.arpCache[k].state=(k%2)?ARP_STATE_PERMANENT:ARP_STATE_STALE;
 error_t r=arpEnable(&i,0);(void)r;
 //@ assert expected: \forall integer k; 0 <= k < ARP_CACHE_SIZE ==> i.arpCache[k].state == ((k%2)?ARP_STATE_PERMANENT:ARP_STATE_NONE);
}
void disableUnknown(void) {
 NetInterface i;NetContext c;i.netContext=&c;
 for(uint_t k=0;k<ARP_CACHE_SIZE;k++)i.arpCache[k].state=(ArpState)77;
 error_t r=arpEnable(&i,0);(void)r;
}
void actualAllocation(void) {
 NetInterface i;NetContext c;i.netContext=&c;
 for(uint_t k=0;k<ARP_CACHE_SIZE;k++)i.arpCache[k].state=ARP_STATE_PERMANENT;
 NetBuffer *buffer=netBufferAlloc(16);if(buffer==NULL)return;
 i.arpCache[0].state=ARP_STATE_INCOMPLETE;i.arpCache[0].queueSize=1;i.arpCache[0].queue[0].buffer=buffer;
 error_t r=arpEnable(&i,0);(void)r;
 //@ assert released_count: i.arpCache[0].queueSize == 0;
}
void helperQuiet(void){ArpCacheEntry e;e.state=ARP_STATE_STALE;arpFlushQueuedPackets(NULL,&e);}
void helperEmpty(void){ArpCacheEntry e;e.state=ARP_STATE_INCOMPLETE;e.queueSize=0;arpFlushQueuedPackets(NULL,&e);}
void helperState(void){ArpCacheEntry e;arpChangeState(&e,ARP_STATE_NONE);}
void helperLock(void){NetContext c;netLock(&c);netUnlock(&c);}
/*@ ensures negative_post: \false; */
void falseAbsent(void){error_t r=arpEnable(NULL,0);(void)r;}
/*@ ensures negative_post: \false; */
void falseEnable(void){NetInterface i;NetContext c;i.netContext=&c;error_t r=arpEnable(&i,7);(void)r;}
/*@ ensures negative_post: \false; */
void falseDisable(void){NetInterface i;NetContext c;i.netContext=&c;for(uint_t k=0;k<ARP_CACHE_SIZE;k++)i.arpCache[k].state=ARP_STATE_PERMANENT;error_t r=arpEnable(&i,0);(void)r;}
void tinyInterface(void){unsigned char b[1];error_t r=arpEnable((NetInterface*)b,7);(void)r;}
void missingContext(void){NetInterface i;error_t r=arpEnable(&i,7);(void)r;}
void nullContext(void){NetInterface i;i.netContext=NULL;error_t r=arpEnable(&i,7);(void)r;}
void missingState(void){NetInterface i;NetContext c;i.netContext=&c;for(uint_t k=1;k<ARP_CACHE_SIZE;k++)i.arpCache[k].state=ARP_STATE_PERMANENT;error_t r=arpEnable(&i,0);(void)r;}
void missingQueueCount(void){NetInterface i;NetContext c;i.netContext=&c;for(uint_t k=0;k<ARP_CACHE_SIZE;k++)i.arpCache[k].state=ARP_STATE_PERMANENT;i.arpCache[0].state=ARP_STATE_INCOMPLETE;error_t r=arpEnable(&i,0);(void)r;}
void excessiveQueue(void){NetInterface i;NetContext c;i.netContext=&c;for(uint_t k=0;k<ARP_CACHE_SIZE;k++)i.arpCache[k].state=ARP_STATE_PERMANENT;i.arpCache[0].state=ARP_STATE_INCOMPLETE;i.arpCache[0].queueSize=ARP_MAX_PENDING_PACKETS+1;error_t r=arpEnable(&i,0);(void)r;}
