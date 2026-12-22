/* SPDX-License-Identifier: GPL-2.0-or-later */
/* Finite Eva storage shape. See registered entry_context coverage. */
#include "core/net.h"
#include <__fc_builtin.h>
static NetContext proofNetwork;
static NetInterface proofInterface;
static void proofInitializeIpLists(void)
{
   int i;
   osMemset(&proofNetwork, 0, sizeof(proofNetwork));
   osMemset(&proofInterface, 0, sizeof(proofInterface));
   proofInterface.netContext = &proofNetwork;
   proofNetwork.interfaces = &proofInterface;
   proofNetwork.numInterfaces = 1;
   for(i = 0; i < IPV6_ADDR_LIST_SIZE; i++)
   {
      Frama_C_make_unknown((char *) &proofInterface.ipv6Context.addrList[i].addr, sizeof(Ipv6Addr));
      proofInterface.ipv6Context.addrList[i].state = Frama_C_interval(0, 3);
   }
   for(i = 0; i < IPV6_PREFIX_LIST_SIZE; i++)
   {
      Frama_C_make_unknown((char *) &proofInterface.ipv6Context.prefixList[i].prefix, sizeof(Ipv6Addr));
      Frama_C_make_unknown((char *) &proofInterface.ipv6Context.prefixList[i].validLifetime, sizeof(uint32_t));
      proofInterface.ipv6Context.prefixList[i].prefixLen = Frama_C_interval(0, 128);
      proofInterface.ipv6Context.prefixList[i].permanent = Frama_C_interval(0, 1);
   }
   for(i = 0; i < IPV6_ROUTER_LIST_SIZE; i++)
   {
      Frama_C_make_unknown((char *) &proofInterface.ipv6Context.routerList[i].addr, sizeof(Ipv6Addr));
      Frama_C_make_unknown((char *) &proofInterface.ipv6Context.routerList[i].lifetime, sizeof(uint32_t));
      proofInterface.ipv6Context.routerList[i].permanent = Frama_C_interval(0, 1);
   }
}
