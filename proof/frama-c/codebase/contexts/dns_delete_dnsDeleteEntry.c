#include "dns/dns_cache.c"
#include <__fc_builtin.h>
#include <stdint.h>
static unsigned invoked;
static void callback(NetInterface *i,const IpPseudoHeader *p,const UdpHeader *h,const NetBuffer *b,size_t o,const NetRxAncillary *a,void *v){invoked++;}
void proofEvaGeneratedEntry(void) {
 NetContext ctx;NetInterface iface;DnsCacheEntry e;
 dnsDeleteEntry(NULL);
 e.state=DNS_STATE_NONE;dnsDeleteEntry(&e);
 /*@ assert passive: e.state==DNS_STATE_NONE && e.refCount==0 && !\initialized(&e.port) && !\initialized(&e.interface); */
 e.state=(DnsState)Frama_C_interval(2,INT32_MAX);dnsDeleteEntry(&e);
 /*@ assert arbitrary_passive: e.state==DNS_STATE_NONE && e.refCount==0; */
 e.state=DNS_STATE_IN_PROGRESS;e.port=0;dnsDeleteEntry(&e);
 /*@ assert zero_port: e.state==DNS_STATE_NONE && e.refCount==0 && !\initialized(&e.interface); */
 e.state=DNS_STATE_IN_PROGRESS;e.port=55;e.interface=NULL;dnsDeleteEntry(&e);
 /*@ assert null_interface: e.state==DNS_STATE_NONE && e.refCount==0; */
 /*@
  loop invariant 0<=k<=UDP_CALLBACK_TABLE_SIZE;
  loop invariant \forall integer j;0<=j<k ==> ctx.udpCallbackTable[j].callback==\null;
  loop invariant \forall integer j;0<=j<k ==> \initialized(&ctx.udpCallbackTable[j].callback);
  loop assigns k,ctx.udpCallbackTable[0 .. UDP_CALLBACK_TABLE_SIZE-1].callback;
  loop variant UDP_CALLBACK_TABLE_SIZE-k;
 */
 for(unsigned k=0;k<UDP_CALLBACK_TABLE_SIZE;k++)ctx.udpCallbackTable[k].callback=NULL;
 iface.netContext=&ctx;e.state=DNS_STATE_IN_PROGRESS;e.interface=&iface;dnsDeleteEntry(&e);
 /*@ assert empty: e.state==DNS_STATE_NONE && e.refCount==0 && !\initialized(&ctx.udpCallbackTable[0].port); */
 ctx.udpCallbackTable[0].callback=callback;ctx.udpCallbackTable[0].port=55;ctx.udpCallbackTable[0].interface=&iface;
 ctx.udpCallbackTable[UDP_CALLBACK_TABLE_SIZE-1].callback=callback;ctx.udpCallbackTable[UDP_CALLBACK_TABLE_SIZE-1].port=55;ctx.udpCallbackTable[UDP_CALLBACK_TABLE_SIZE-1].interface=&iface;
 ctx.dnsCache[0].state=DNS_STATE_IN_PROGRESS;ctx.dnsCache[0].port=55;ctx.dnsCache[0].interface=&iface;dnsDeleteEntry(&ctx.dnsCache[0]);
 /*@ assert duplicate: ctx.dnsCache[0].state==DNS_STATE_NONE && ctx.dnsCache[0].refCount==0 && ctx.udpCallbackTable[0].callback==\null && ctx.udpCallbackTable[UDP_CALLBACK_TABLE_SIZE-1].callback==\null && invoked==0; */
 static const NetContext readonly_context={0};iface.netContext=(NetContext *)&readonly_context;e.state=DNS_STATE_IN_PROGRESS;dnsDeleteEntry(&e);
 /*@ assert readonly_empty: e.state==DNS_STATE_NONE && e.refCount==0; */
}
