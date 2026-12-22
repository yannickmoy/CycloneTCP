/* SPDX-License-Identifier: GPL-2.0-or-later */
#include "core/ethernet.c"
#include "proof/frama-c/codebase/contexts/nic_initialized_pool.h"
void proofEvaGeneratedEntry(void)
{
   NetInterface *interface = proofInitializeInterfaces(0);
   MacAddr addr;
   osMemset(&addr, 0, sizeof(addr));
   addr.b[0]=1; addr.b[2]=0x5E; addr.b[3]=1; addr.b[4]=2; addr.b[5]=3;
   (void) ethAcceptMacAddr(interface, &addr);
}
