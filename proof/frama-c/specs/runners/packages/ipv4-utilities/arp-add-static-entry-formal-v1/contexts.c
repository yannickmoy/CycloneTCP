#include "core/net.h"
#include "core/net_mem.h"
#include "ipv4/arp.h"
#include "ipv4/arp_cache.h"
static NetInterface add_fixture_iface;
static NetContext add_fixture_context;
static void setup(void){add_fixture_iface.netContext=&add_fixture_context;add_fixture_context.interfaces=&add_fixture_iface;add_fixture_context.numInterfaces=1;add_fixture_iface.macAddr.b[0]=2;}
void addNullInterface(void){MacAddr mac;error_t add_error=arpAddStaticEntry(NULL,0,&mac);(void)add_error;
 /*@ assert early_error: add_error==ERROR_INVALID_PARAMETER; */
}
void addNullMacInitialized(void){NetInterface iface;NetContext ctx;iface.netContext=&ctx;error_t add_error=arpAddStaticEntry(&iface,0,NULL);(void)add_error;
 /*@ assert early_error: add_error==ERROR_INVALID_PARAMETER; */
}
void addNullMacUnused(void){NetInterface iface;error_t add_error=arpAddStaticEntry(&iface,0,NULL);(void)add_error;
 /*@ assert early_error: add_error==ERROR_INVALID_PARAMETER; */
}
void addNullMacReadonly(void){static const NetInterface iface={0};error_t add_error=arpAddStaticEntry((NetInterface*)&iface,0,NULL);(void)add_error;
 /*@ assert early_error: add_error==ERROR_INVALID_PARAMETER; */
}
void addExisting(void){setup();MacAddr mac={.b={2,3,4,5,6,7}};add_fixture_iface.arpCache[0].state=ARP_STATE_STALE;add_fixture_iface.arpCache[0].ipAddr=777;error_t add_error=arpAddStaticEntry(&add_fixture_iface,777,&mac);(void)add_error;
 /*@ assert existing_success: add_error==NO_ERROR; */
 /*@ assert existing_permanent: add_fixture_iface.arpCache[0].state==ARP_STATE_PERMANENT; */
 /*@ assert copied_byte: add_fixture_iface.arpCache[0].macAddr.b[5]==7; */
}
void addSparseExisting(void){NetInterface iface;NetContext ctx;MacAddr mac={.b={2,3,4,5,6,7}};iface.netContext=&ctx;iface.arpCache[0].state=ARP_STATE_REACHABLE;iface.arpCache[0].ipAddr=777;error_t add_error=arpAddStaticEntry(&iface,777,&mac);(void)add_error;
 /*@ assert sparse_success: add_error==NO_ERROR; */
}
void addFirstFree(void){setup();MacAddr mac={.b={2,3,4,5,6,7}};error_t add_error=arpAddStaticEntry(&add_fixture_iface,777,&mac);(void)add_error;
 /*@ assert free_success: add_error==NO_ERROR; */
 /*@ assert free_permanent: add_fixture_iface.arpCache[0].state==ARP_STATE_PERMANENT; */
}
void addAliasFree(void){setup();add_fixture_iface.arpCache[0].macAddr.b[0]=2;error_t add_error=arpAddStaticEntry(&add_fixture_iface,777,&add_fixture_iface.arpCache[0].macAddr);(void)add_error;
 /*@ assert alias_success: add_error==NO_ERROR; */
 /*@ assert alias_cleared: add_fixture_iface.arpCache[0].macAddr.b[0]==0; */
}
void addAliasExisting(void){setup();add_fixture_iface.arpCache[0].state=ARP_STATE_REACHABLE;add_fixture_iface.arpCache[0].ipAddr=777;add_fixture_iface.arpCache[0].macAddr.b[0]=2;error_t add_error=arpAddStaticEntry(&add_fixture_iface,777,&add_fixture_iface.arpCache[0].macAddr);(void)add_error;
 /*@ assert alias_existing_success: add_error==NO_ERROR; */
 /*@ assert alias_existing_byte: add_fixture_iface.arpCache[0].macAddr.b[0]==2; */
}
void addNoSlot(void){NetInterface iface;NetContext ctx;MacAddr unused;iface.netContext=&ctx;for(unsigned k=0;k<ARP_CACHE_SIZE;k++){iface.arpCache[k].state=ARP_STATE_PERMANENT;iface.arpCache[k].ipAddr=100+k;}error_t add_error=arpAddStaticEntry(&iface,777,&unused);(void)add_error;
 /*@ assert no_slot: add_error==ERROR_OUT_OF_RESOURCES; */
}
void addEviction(void){setup();MacAddr mac={.b={2,3,4,5,6,7}};for(unsigned k=0;k<ARP_CACHE_SIZE;k++){add_fixture_iface.arpCache[k].state=ARP_STATE_PERMANENT;add_fixture_iface.arpCache[k].ipAddr=100+k;}add_fixture_iface.arpCache[3].state=ARP_STATE_STALE;error_t add_error=arpAddStaticEntry(&add_fixture_iface,777,&mac);(void)add_error;
 /*@ assert eviction_success: add_error==NO_ERROR; */
 /*@ assert eviction_permanent: add_fixture_iface.arpCache[3].state==ARP_STATE_PERMANENT; */
}
void addEmptyPending(void){setup();MacAddr mac={.b={2,3,4,5,6,7}};add_fixture_iface.arpCache[0].state=ARP_STATE_INCOMPLETE;add_fixture_iface.arpCache[0].ipAddr=777;error_t add_error=arpAddStaticEntry(&add_fixture_iface,777,&mac);(void)add_error;
 /*@ assert empty_success: add_error==NO_ERROR; */
}
static void pending(unsigned count){setup();MacAddr mac={.b={2,3,4,5,6,7}};ArpCacheEntry *e=&add_fixture_iface.arpCache[0];e->state=ARP_STATE_INCOMPLETE;e->ipAddr=777;for(unsigned k=0;k<count;k++){NetBuffer *b=netBufferAlloc(64);if(b==NULL){arpFlushQueuedPackets(&add_fixture_iface,e);return;}e->queue[k].buffer=b;e->queue[k].offset=14;e->queueSize++;}error_t add_error=arpAddStaticEntry(&add_fixture_iface,777,&mac);(void)add_error;
 /*@ assert pending_success: add_error==NO_ERROR; */
 /*@ assert pending_empty: e->queueSize==0; */
}
void addOnePending(void){pending(1);}
void addTwoPending(void){pending(2);}
/*@ ensures negative_post: \false; */
void addFalseNull(void){addNullInterface();}
/*@ ensures negative_post: \false; */
void addFalseExisting(void){addExisting();}
void addMissingContext(void){NetInterface iface;MacAddr mac={.b={2,3,4,5,6,7}};arpAddStaticEntry(&iface,777,&mac);}
void addNullContext(void){NetInterface iface;MacAddr mac={.b={2,3,4,5,6,7}};iface.netContext=NULL;arpAddStaticEntry(&iface,777,&mac);}
void addMissingState(void){NetInterface iface;NetContext ctx;MacAddr mac={.b={2,3,4,5,6,7}};iface.netContext=&ctx;arpAddStaticEntry(&iface,777,&mac);}
void addMissingIp(void){NetInterface iface;NetContext ctx;MacAddr mac={.b={2,3,4,5,6,7}};iface.netContext=&ctx;iface.arpCache[0].state=ARP_STATE_REACHABLE;arpAddStaticEntry(&iface,777,&mac);}
void addMissingMac(void){setup();MacAddr unused;add_fixture_iface.arpCache[0].state=ARP_STATE_REACHABLE;add_fixture_iface.arpCache[0].ipAddr=777;arpAddStaticEntry(&add_fixture_iface,777,&unused);}
void addReadonlyOrdinary(void){static const NetInterface iface={0};MacAddr mac={.b={2,3,4,5,6,7}};arpAddStaticEntry((NetInterface*)&iface,777,&mac);}
