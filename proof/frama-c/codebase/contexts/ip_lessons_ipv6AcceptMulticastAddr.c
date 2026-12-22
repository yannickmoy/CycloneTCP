/* SPDX-License-Identifier: GPL-2.0-or-later */
#include "ipv6/ipv6_multicast.c"
#include "proof/frama-c/codebase/contexts/nic_initialized_pool.h"
void proofEvaGeneratedEntry(void)
{
   NetInterface *interface = proofInitializeInterfaces(0);
   Ipv6Addr group;
   osMemset(&group, 0, sizeof(group));
   group.b[0] = 0xFF; group.b[1] = 0x02; group.b[15] = 1;
   for(int i = 0; i < 3; i++)
      for(int j = 0; j < MAC_ADDR_FILTER_SIZE; j++)
         if(Frama_C_interval(0, 1))
         {
            proofInterfaces[i].macAddrFilter[j].addr.b[0] = 0x33;
            proofInterfaces[i].macAddrFilter[j].addr.b[1] = 0x33;
            proofInterfaces[i].macAddrFilter[j].addr.b[2] = 0;
            proofInterfaces[i].macAddrFilter[j].addr.b[3] = 0;
            proofInterfaces[i].macAddrFilter[j].addr.b[4] = 0;
            proofInterfaces[i].macAddrFilter[j].addr.b[5] = 1;
         }
   (void) ipv6AcceptMulticastAddr(interface, &group);
}
