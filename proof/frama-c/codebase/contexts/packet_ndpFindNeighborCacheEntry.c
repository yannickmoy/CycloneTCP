#include "ipv6/ndp_cache.c"
#include <__fc_builtin.h>

void proofEvaGeneratedEntry(void)
{
   NetInterface interface;
   Ipv6Addr address;
   osMemset(&interface, 0, sizeof(interface));
   for(unsigned i = 0; i < NDP_NEIGHBOR_CACHE_SIZE; ++i)
   {
      interface.ndpContext.neighborCache[i].state =
         Frama_C_interval(NDP_STATE_NONE, NDP_STATE_PERMANENT);
      Frama_C_make_unknown((char *)&interface.ndpContext.neighborCache[i].ipAddr,
         sizeof(Ipv6Addr));
   }
   Frama_C_make_unknown((char *)&address, sizeof(address));
   ndpFindNeighborCacheEntry(&interface, &address);
}
