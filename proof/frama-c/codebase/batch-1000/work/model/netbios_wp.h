#include "trace.h"
#include "os.h"
#include "nbns_names.h"
#include "netlock.h"
#include "endian.h"
#include "core/net_mem.h"
#include "core/udp.h"
#include "dns/dns_cache.h"
#include "netbuf_wp.h"
/*@ NB_ALLOC(*offset <= 128) */
NetBuffer *udpAllocBuffer(size_t length, size_t *offset);
/*@ requires \valid(addr); terminates \true; exits \false; assigns \result, *addr \from indirect:interface; ensures \initialized(addr); */
error_t ipv4GetBroadcastAddr(NetInterface *interface, Ipv4Addr *addr);
/*@ requires buffer == (NetBuffer *)&nbCell && \valid_read(destIpAddr) && \valid_read(ancillary); terminates \true; exits \false; assigns nbCell \from nbCell; assigns \result \from indirect:nbCell; */
error_t udpSendBuffer(NetContext *context, NetInterface *interface, const IpAddr *srcIpAddr, uint16_t srcPort, const IpAddr *destIpAddr, uint16_t destPort,
   NetBuffer *buffer, size_t offset, NetTxAncillary *ancillary);
/* DNS cache: names of all entries are terminated strings (kept by every writer in dns/ and netbios/). */
/*@ predicate cacheNames(NetContext *c) = (\forall integer k; 0 <= k < DNS_CACHE_SIZE ==> valid_read_string(&c->dnsCache[k].name[0]));
    predicate cacheReady(NetContext *c) = \valid(c) && \initialized(&c->dnsCache[0 .. DNS_CACHE_SIZE - 1]) && cacheNames(c);
    predicate cacheEntry(NetContext *c, DnsCacheEntry *e) = \exists integer k; 0 <= k < DNS_CACHE_SIZE && e == &c->dnsCache[k]; */
/*@ requires \valid_read(interface) && \initialized(&interface->netContext) && cacheReady(interface->netContext) && valid_read_string(name);
    terminates \true; exits \false; assigns \result \from interface, interface->netContext, indirect:name[0..], type, protocol; ensures \result == \null || cacheEntry(interface->netContext, \result); */
DnsCacheEntry *dnsFindEntry(NetInterface *interface, const char_t *name, HostType type, HostnameResolver protocol);
/*@ requires cacheReady(context); terminates \true; exits \false; assigns context->dnsCache[0 .. DNS_CACHE_SIZE - 1] \from \nothing; assigns \result \from context;
    ensures cacheReady(context) && cacheEntry(context, \result); */
DnsCacheEntry *dnsCreateEntry(NetContext *context);
/*@ requires \valid(entry) && \initialized(entry); terminates \true; exits \false; assigns entry->state \from \nothing; ensures \initialized(&entry->state); */
void dnsDeleteEntry(DnsCacheEntry *entry);
