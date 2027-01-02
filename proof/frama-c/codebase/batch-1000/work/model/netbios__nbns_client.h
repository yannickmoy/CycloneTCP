#include "@WORK@/model/netbios.h"
#include "core/net.h"
#include "dns/dns_cache.h"
#include "core/net_mem.h"
#include "@WORK@/model/netbuf_wp.h"
/*@ predicate cacheNames(NetContext *c) = (\forall integer k; 0 <= k < DNS_CACHE_SIZE ==> valid_read_string(&c->dnsCache[k].name[0]));
    predicate cacheReady(NetContext *c) = \valid(c) && \initialized(&c->dnsCache[0 .. DNS_CACHE_SIZE - 1]) && cacheNames(c);
    predicate cacheEntry(NetContext *c, DnsCacheEntry *e) = \exists integer k; 0 <= k < DNS_CACHE_SIZE && e == &c->dnsCache[k]; */
