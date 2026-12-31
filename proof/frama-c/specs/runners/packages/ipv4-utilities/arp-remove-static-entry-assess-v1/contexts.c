#include "core/net.h"
#include "ipv4/arp.h"
#include "ipv4/arp_cache.h"
_Static_assert(ARP_CACHE_SIZE==8,"Measured cache size");
static NetContext remove_global_context;
static const NetInterface remove_readonly_empty={.netContext=&remove_global_context};
static const NetInterface remove_readonly_permanent={.netContext=&remove_global_context,.arpCache={{.state=ARP_STATE_PERMANENT,.ipAddr=777}}};
error_t remove_observed;
void removeNull(void){remove_observed=arpRemoveStaticEntry(NULL,777);/*@ assert remove_observed==ERROR_INVALID_PARAMETER; */}
void removeEmpty(void){NetInterface iface;NetContext ctx;iface.netContext=&ctx;for(unsigned k=0;k<ARP_CACHE_SIZE;k++)iface.arpCache[k].state=ARP_STATE_NONE;remove_observed=arpRemoveStaticEntry(&iface,777);/*@ assert remove_observed==ERROR_NOT_FOUND; */}
void removeStatic(void){NetInterface iface;NetContext ctx;iface.netContext=&ctx;iface.arpCache[0].state=ARP_STATE_PERMANENT;iface.arpCache[0].ipAddr=777;systemTicks=123;remove_observed=arpRemoveStaticEntry(&iface,777);/*@ assert remove_observed==NO_ERROR; */ /*@ assert iface.arpCache[0].state==ARP_STATE_NONE; */}
void removeDynamic(void){NetInterface iface;NetContext ctx;iface.netContext=&ctx;iface.arpCache[0].state=ARP_STATE_REACHABLE;iface.arpCache[0].ipAddr=777;remove_observed=arpRemoveStaticEntry(&iface,777);/*@ assert remove_observed==ERROR_NOT_FOUND; */ /*@ assert iface.arpCache[0].state==ARP_STATE_REACHABLE; */}
void removeLateStatic(void){NetInterface iface;NetContext ctx;iface.netContext=&ctx;for(unsigned k=0;k<7;k++)iface.arpCache[k].state=ARP_STATE_NONE;iface.arpCache[7].state=ARP_STATE_PERMANENT;iface.arpCache[7].ipAddr=777;systemTicks=123;remove_observed=arpRemoveStaticEntry(&iface,777);/*@ assert remove_observed==NO_ERROR; */ /*@ assert iface.arpCache[7].state==ARP_STATE_NONE; */}
void removeNoMatch(void){NetInterface iface;NetContext ctx;iface.netContext=&ctx;for(unsigned k=0;k<ARP_CACHE_SIZE;k++){iface.arpCache[k].state=ARP_STATE_PERMANENT;iface.arpCache[k].ipAddr=100+k;}remove_observed=arpRemoveStaticEntry(&iface,777);/*@ assert remove_observed==ERROR_NOT_FOUND; */}
void removeDuplicateDynamic(void){NetInterface iface;NetContext ctx;iface.netContext=&ctx;iface.arpCache[0].state=ARP_STATE_REACHABLE;iface.arpCache[0].ipAddr=777;iface.arpCache[1].state=ARP_STATE_PERMANENT;iface.arpCache[1].ipAddr=777;remove_observed=arpRemoveStaticEntry(&iface,777);/*@ assert remove_observed==ERROR_NOT_FOUND; */ /*@ assert iface.arpCache[1].state==ARP_STATE_PERMANENT; */}
void removeReadonlyNoMatch(void){remove_observed=arpRemoveStaticEntry((NetInterface*)&remove_readonly_empty,777);/*@ assert remove_observed==ERROR_NOT_FOUND; */}
void removeMissingContext(void){NetInterface iface;remove_observed=arpRemoveStaticEntry(&iface,777);}
void removeMissingState(void){NetInterface iface;NetContext ctx;iface.netContext=&ctx;remove_observed=arpRemoveStaticEntry(&iface,777);}
void removeMissingIp(void){NetInterface iface;NetContext ctx;iface.netContext=&ctx;iface.arpCache[0].state=ARP_STATE_PERMANENT;remove_observed=arpRemoveStaticEntry(&iface,777);}
void removeReadonlyPermanent(void){systemTicks=123;remove_observed=arpRemoveStaticEntry((NetInterface*)&remove_readonly_permanent,777);}
/*@ ensures negative_post: \false; */
void removeFalseNull(void){removeNull();}
/*@ ensures negative_post: \false; */
void removeFalseStatic(void){removeStatic();}
