/* SPDX-License-Identifier: GPL-2.0-or-later */
/* Finite Eva context, not a restriction on production contracts. */
#include "core/net.h"
#include <__fc_builtin.h>
static NetContext proofNetContext;
static NetInterface proofInterfaces[3];
static const NicDriver proofPhysicalDriver = {0};

static NetInterface *proofInitializeInterfaces(int withPhysicalDriver)
{
   int i;
   int j;
   int n;
   osMemset(&proofNetContext, 0, sizeof(proofNetContext));
   osMemset(proofInterfaces, 0, sizeof(proofInterfaces));
   n = 3;
   proofNetContext.interfaces = proofInterfaces;
   proofNetContext.numInterfaces = n;
   for(i = 0; i < 3; i++)
   {
      proofInterfaces[i].netContext = &proofNetContext;
      if(withPhysicalDriver && Frama_C_interval(0, 1))
         proofInterfaces[i].nicDriver = &proofPhysicalDriver;
#if (ETH_VIRTUAL_IF_SUPPORT == ENABLED || ETH_VLAN_SUPPORT == ENABLED || ETH_PORT_TAGGING_SUPPORT == ENABLED)
      j = Frama_C_interval(0, n);
      proofInterfaces[i].parent = j == n ? NULL : &proofInterfaces[j];
#endif
#if (ETH_SUPPORT == ENABLED)
      for(j = 0; j < MAC_ADDR_FILTER_SIZE; j++)
      {
         /* Include both matching and nonmatching slots and refcount paths. */
         if(Frama_C_interval(0, 1))
         {
            proofInterfaces[i].macAddrFilter[j].addr.b[0] = 0x01;
            proofInterfaces[i].macAddrFilter[j].addr.b[1] = 0x00;
            proofInterfaces[i].macAddrFilter[j].addr.b[2] = 0x5E;
            proofInterfaces[i].macAddrFilter[j].addr.b[3] = 0x01;
            proofInterfaces[i].macAddrFilter[j].addr.b[4] = 0x02;
            proofInterfaces[i].macAddrFilter[j].addr.b[5] = 0x03;
         }
         proofInterfaces[i].macAddrFilter[j].refCount = Frama_C_interval(0, 3);
      }
#endif
   }
   i = n == 0 ? 0 : Frama_C_interval(0, n - 1);
   return &proofInterfaces[i];
}
