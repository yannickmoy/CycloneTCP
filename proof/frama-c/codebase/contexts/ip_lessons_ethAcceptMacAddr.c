/* SPDX-License-Identifier: GPL-2.0-or-later */
#include "core/ethernet.c"
#include "proof/frama-c/codebase/contexts/nic_initialized_pool.h"
void proofEvaGeneratedEntry(void)
{
   NetInterface *interface = proofInitializeInterfaces(0);
   MacAddr addr;
   osMemset(&addr, 0, sizeof(addr));
   addr.b[0]=1; addr.b[2]=0x5E; addr.b[3]=1; addr.b[4]=2; addr.b[5]=3;
   /* Keep all three choices, but give each call a definite interface object.
    * A merged pointer to three offsets lost the non-null firstFreeEntry state
    * in Eva; separate call sites retain the free-slot insertion paths.
    */
   if(interface == &proofInterfaces[0])
      (void) ethAcceptMacAddr(&proofInterfaces[0], &addr);
   else if(interface == &proofInterfaces[1])
      (void) ethAcceptMacAddr(&proofInterfaces[1], &addr);
   else
      (void) ethAcceptMacAddr(&proofInterfaces[2], &addr);
}
