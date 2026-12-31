#include "core/net.h"
#include "ipv4/arp.h"
#include "ipv4/arp_cache.h"
_Static_assert(ARP_CACHE_SIZE == 8, "Measured cache size");
static const NetInterface readonly_pending = {.arpCache={{.state=ARP_STATE_INCOMPLETE,.ipAddr=777}}};
static const MacAddr readonly_mac = {.b={0}};
error_t resolve_observed;

void resolveDisabled(void) {
   NetInterface iface;
   for(unsigned k=0;k<ARP_CACHE_SIZE;k++) iface.arpCache[k].state=ARP_STATE_NONE;
   iface.enableArp=FALSE;
   resolve_observed=arpResolve(&iface,777,NULL);
   /*@ assert resolve_observed==ERROR_INVALID_ADDRESS; */
}
void resolvePending(void) {
   NetInterface iface;
   iface.arpCache[0].state=ARP_STATE_INCOMPLETE;iface.arpCache[0].ipAddr=777;
   resolve_observed=arpResolve(&iface,777,NULL);
   /*@ assert resolve_observed==ERROR_IN_PROGRESS; */
}
void resolveReadonlyPending(void) {
   resolve_observed=arpResolve((NetInterface*)&readonly_pending,777,NULL);
   /*@ assert resolve_observed==ERROR_IN_PROGRESS; */
}
void resolveCached(void) {
   NetInterface iface;MacAddr out;
   iface.arpCache[0].state=ARP_STATE_REACHABLE;iface.arpCache[0].ipAddr=777;
   for(unsigned j=0;j<sizeof(MacAddr);j++)iface.arpCache[0].macAddr.b[j]=j+1;
   resolve_observed=arpResolve(&iface,777,&out);
   /*@ assert resolve_observed==NO_ERROR; */
   /*@ assert out.b[0]==1 && out.b[5]==6; */
}
void resolveStale(void) {
   NetInterface iface;MacAddr out;
   iface.arpCache[0].state=ARP_STATE_STALE;iface.arpCache[0].ipAddr=777;
   for(unsigned j=0;j<sizeof(MacAddr);j++)iface.arpCache[0].macAddr.b[j]=j+1;
   systemTicks=123;resolve_observed=arpResolve(&iface,777,&out);
   /*@ assert resolve_observed==NO_ERROR; */
   /*@ assert iface.arpCache[0].state==ARP_STATE_DELAY; */
   /*@ assert iface.arpCache[0].timeout==ARP_DELAY_FIRST_PROBE_TIME; */
}
void resolveSelf(void) {
   NetInterface iface;
   iface.arpCache[0].state=ARP_STATE_REACHABLE;iface.arpCache[0].ipAddr=777;
   for(unsigned j=0;j<sizeof(MacAddr);j++)iface.arpCache[0].macAddr.b[j]=j+1;
   resolve_observed=arpResolve(&iface,777,&iface.arpCache[0].macAddr);
   /*@ assert resolve_observed==NO_ERROR; */
   /*@ assert iface.arpCache[0].macAddr.b[0]==1; */
}
void resolveLate(void) {
   NetInterface iface;MacAddr out;
   for(unsigned k=0;k<7;k++)iface.arpCache[k].state=ARP_STATE_NONE;
   iface.arpCache[7].state=ARP_STATE_PERMANENT;iface.arpCache[7].ipAddr=777;
   for(unsigned j=0;j<sizeof(MacAddr);j++)iface.arpCache[7].macAddr.b[j]=j+1;
   resolve_observed=arpResolve(&iface,777,&out);
   /*@ assert resolve_observed==NO_ERROR; */
}
void resolveDuplicate(void) {
   NetInterface iface;
   iface.arpCache[0].state=ARP_STATE_INCOMPLETE;iface.arpCache[0].ipAddr=777;
   iface.arpCache[1].state=ARP_STATE_PERMANENT;iface.arpCache[1].ipAddr=777;
   resolve_observed=arpResolve(&iface,777,NULL);
   /*@ assert resolve_observed==ERROR_IN_PROGRESS; */
   /*@ assert iface.arpCache[1].state==ARP_STATE_PERMANENT; */
}
void resolveFullPermanent(void) {
   NetInterface iface;
   for(unsigned k=0;k<ARP_CACHE_SIZE;k++){iface.arpCache[k].state=ARP_STATE_PERMANENT;iface.arpCache[k].ipAddr=100+k;}
   iface.enableArp=TRUE;systemTicks=123;
   resolve_observed=arpResolve(&iface,777,NULL);
   /*@ assert resolve_observed==ERROR_OUT_OF_RESOURCES; */
}
void resolveCreateNoInterfaces(void) {
   NetInterface iface;NetContext context;
   for(unsigned k=0;k<ARP_CACHE_SIZE;k++)iface.arpCache[k].state=ARP_STATE_NONE;
   iface.enableArp=TRUE;iface.netContext=&context;context.numInterfaces=0;
   systemTicks=123;resolve_observed=arpResolve(&iface,777,NULL);
   /*@ assert resolve_observed==ERROR_IN_PROGRESS; */
   /*@ assert iface.arpCache[0].state==ARP_STATE_INCOMPLETE; */
   /*@ assert iface.arpCache[0].ipAddr==777; */
}
void resolveMissingState(void){NetInterface iface;resolve_observed=arpResolve(&iface,777,NULL);}
void resolveMissingIp(void){NetInterface iface;iface.arpCache[0].state=ARP_STATE_INCOMPLETE;resolve_observed=arpResolve(&iface,777,NULL);}
void resolveMissingOutput(void){NetInterface iface;iface.arpCache[0].state=ARP_STATE_PERMANENT;iface.arpCache[0].ipAddr=777;for(unsigned j=0;j<sizeof(MacAddr);j++)iface.arpCache[0].macAddr.b[j]=j;resolve_observed=arpResolve(&iface,777,(MacAddr*)&readonly_mac);}
void resolveNullInterface(void){resolve_observed=arpResolve(NULL,777,NULL);}
/*@ ensures negative_post: \false; */
void resolveFalsePending(void){resolvePending();}
