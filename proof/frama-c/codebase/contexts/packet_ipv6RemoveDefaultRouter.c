#include "ipv6/ipv6_misc.c"
#include <__fc_builtin.h>

void proofEvaGeneratedEntry(void)
{
   NetInterface interface;
   Ipv6Addr address;
   osMemset(&interface, 0, sizeof(interface));
   Frama_C_make_unknown((char *)interface.ipv6Context.routerList,
      sizeof(interface.ipv6Context.routerList));
   Frama_C_make_unknown((char *)interface.ndpContext.destCache,
      sizeof(interface.ndpContext.destCache));
   Frama_C_make_unknown((char *)&address, sizeof(address));
   ipv6RemoveDefaultRouter(&interface, &address);
}
