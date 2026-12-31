#include <stdint.h>
#include "core/net.h"
#include "core/net_mem.h"
#include "ipv4/arp_cache.h"
static void permanent(NetInterface *i){for(uint_t k=0;k<ARP_CACHE_SIZE;k++)i->arpCache[k].state=ARP_STATE_PERMANENT;}
void firstEmpty(void){NetInterface i;i.arpCache[0].state=ARP_STATE_NONE;ArpCacheEntry *r=arpCreateEntry(&i);(void)r;
 /*@ assert first_slot: r == &i.arpCache[0]; */
 /*@ assert first_cleared: i.arpCache[0].state == ARP_STATE_NONE; */
}
void laterEmpty(void){NetInterface i;i.arpCache[0].state=ARP_STATE_PERMANENT;i.arpCache[1].state=ARP_STATE_INCOMPLETE;i.arpCache[2].state=ARP_STATE_NONE;ArpCacheEntry *r=arpCreateEntry(&i);(void)r;
 /*@ assert later_slot: r == &i.arpCache[2]; */
 /*@ assert unused_pending: i.arpCache[1].state == ARP_STATE_INCOMPLETE; */
}
void comparedThenEmpty(void){NetInterface i;i.arpCache[0].state=i.arpCache[1].state=ARP_STATE_REACHABLE;i.arpCache[0].timestamp=i.arpCache[1].timestamp=0;i.arpCache[2].state=ARP_STATE_NONE;ArpCacheEntry *r=arpCreateEntry(&i);(void)r;
 /*@ assert empty_beats_eviction: r == &i.arpCache[2]; */
}
void permanentTable(void){NetInterface i;permanent(&i);ArpCacheEntry *r=arpCreateEntry(&i);(void)r;
 /*@ assert no_slot: r == \null; */
}
void readonlyPermanent(void){static const NetInterface i={.arpCache={{.state=ARP_STATE_PERMANENT},{.state=ARP_STATE_PERMANENT},{.state=ARP_STATE_PERMANENT},{.state=ARP_STATE_PERMANENT},{.state=ARP_STATE_PERMANENT},{.state=ARP_STATE_PERMANENT},{.state=ARP_STATE_PERMANENT},{.state=ARP_STATE_PERMANENT}}};ArpCacheEntry *r=arpCreateEntry((NetInterface*)&i);(void)r;
 /*@ assert readonly_no_slot: r == \null; */
}
void singleReachable(void){NetInterface i;permanent(&i);i.arpCache[3].state=ARP_STATE_REACHABLE;ArpCacheEntry *r=arpCreateEntry(&i);(void)r;
 /*@ assert single_slot: r == &i.arpCache[3]; */
}
void singleStale(void){NetInterface i;permanent(&i);i.arpCache[5].state=ARP_STATE_STALE;ArpCacheEntry *r=arpCreateEntry(&i);(void)r;
 /*@ assert stale_slot: r == &i.arpCache[5]; */
}
void singleIncomplete(void){NetInterface i;permanent(&i);i.arpCache[4].state=ARP_STATE_INCOMPLETE;i.arpCache[4].queueSize=0;ArpCacheEntry *r=arpCreateEntry(&i);(void)r;
 /*@ assert incomplete_slot: r == &i.arpCache[4]; */
}
void stalePriority(void){NetInterface i;permanent(&i);i.arpCache[1].state=ARP_STATE_REACHABLE;i.arpCache[6].state=ARP_STATE_STALE;ArpCacheEntry *r=arpCreateEntry(&i);(void)r;
 /*@ assert stale_priority: r == &i.arpCache[6]; */
}
void staleFirst(void){NetInterface i;permanent(&i);i.arpCache[1].state=ARP_STATE_STALE;i.arpCache[6].state=ARP_STATE_REACHABLE;ArpCacheEntry *r=arpCreateEntry(&i);(void)r;
 /*@ assert stale_first: r == &i.arpCache[1]; */
}
void equalTies(void){NetInterface i;permanent(&i);i.arpCache[1].state=i.arpCache[6].state=ARP_STATE_STALE;i.arpCache[1].timestamp=i.arpCache[6].timestamp=0;ArpCacheEntry *r=arpCreateEntry(&i);(void)r;
 /*@ assert first_tie: r == &i.arpCache[1]; */
}
void wrappedAge(void){NetInterface i;permanent(&i);i.arpCache[1].state=i.arpCache[6].state=ARP_STATE_REACHABLE;i.arpCache[1].timestamp=0;i.arpCache[6].timestamp=UINT32_MAX;systemTicks=0;ArpCacheEntry *r=arpCreateEntry(&i);(void)r;
 /* Volatile clock is not equated to the preceding store by assumption. */
 /*@ assert wrap_candidates: r == &i.arpCache[1] || r == &i.arpCache[6]; */
}
void actualAllocation(void){NetInterface i;NetBuffer *b=netBufferAlloc(16);if(b==NULL)return;permanent(&i);i.arpCache[2].state=ARP_STATE_INCOMPLETE;i.arpCache[2].queueSize=1;i.arpCache[2].queue[0].buffer=b;ArpCacheEntry *r=arpCreateEntry(&i);(void)r;
 /*@ assert owned_slot: r == &i.arpCache[2]; */
}
void allIncompleteEmpty(void){NetInterface i;for(uint_t k=0;k<ARP_CACHE_SIZE;k++){i.arpCache[k].state=ARP_STATE_INCOMPLETE;i.arpCache[k].queueSize=0;i.arpCache[k].timestamp=0;}ArpCacheEntry *r=arpCreateEntry(&i);(void)r;
 /*@ assert first_incomplete_tie: r == &i.arpCache[0]; */
}
void helperQuiet(void){ArpCacheEntry e;e.state=ARP_STATE_STALE;arpFlushQueuedPackets(NULL,&e);
 /*@ assert quiet_count: e.queueSize == 0; */
}
void helperState(void){ArpCacheEntry e;arpChangeState(&e,ARP_STATE_NONE);
 /*@ assert state_value: e.state == ARP_STATE_NONE; */
}
/*@ ensures negative_post: \false; */
void falseFirst(void){firstEmpty();}
/*@ ensures negative_post: \false; */
void falsePermanent(void){permanentTable();}
/*@ ensures negative_post: \false; */
void falsePriority(void){stalePriority();}
void nullInterface(void){(void)arpCreateEntry(NULL);}
void tinyInterface(void){unsigned char one;(void)arpCreateEntry((NetInterface*)&one);}
void missingState(void){NetInterface i;(void)arpCreateEntry(&i);}
void missingTimestamp(void){NetInterface i;permanent(&i);i.arpCache[0].state=i.arpCache[1].state=ARP_STATE_REACHABLE;(void)arpCreateEntry(&i);}
void missingQueueCount(void){NetInterface i;permanent(&i);i.arpCache[0].state=ARP_STATE_INCOMPLETE;(void)arpCreateEntry(&i);}
void readonlyFirst(void){static const NetInterface i={0};(void)arpCreateEntry((NetInterface*)&i);}
void callerAddNew(void){NetInterface i;NetContext c;const MacAddr m={.b={2,3,4,5,6,7}};i.netContext=&c;for(uint_t k=0;k<ARP_CACHE_SIZE;k++)i.arpCache[k].state=ARP_STATE_NONE;error_t r=arpAddStaticEntry(&i,17,&m);(void)r;
 /*@ assert caller_success: r == NO_ERROR; */
 /*@ assert caller_static: i.arpCache[0].state == ARP_STATE_PERMANENT; */
}
void callerAddFull(void){NetInterface i;NetContext c;const MacAddr m={.b={2,3,4,5,6,7}};i.netContext=&c;for(uint_t k=0;k<ARP_CACHE_SIZE;k++){i.arpCache[k].state=ARP_STATE_PERMANENT;i.arpCache[k].ipAddr=k;}error_t r=arpAddStaticEntry(&i,17,&m);(void)r;
 /*@ assert caller_full: r == ERROR_OUT_OF_RESOURCES; */
}
void callerAddNull(void){error_t r=arpAddStaticEntry(NULL,17,NULL);(void)r;
 /*@ assert caller_null: r == ERROR_INVALID_PARAMETER; */
}
