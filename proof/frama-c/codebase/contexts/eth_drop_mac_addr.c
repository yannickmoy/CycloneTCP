/* SPDX-License-Identifier: GPL-2.0-or-later */
#include "core/ethernet.c"
#include "proof/frama-c/codebase/contexts/nic_initialized_pool.h"
error_t proofEvaGeneratedEntry(void)
{
   NetInterface *interface = proofInitializeInterfaces(0);
   MacAddr addr;
   osMemset(&addr, 0, sizeof(addr));
   addr.b[0] = 0x01; addr.b[1] = 0x00; addr.b[2] = 0x5E;
   addr.b[3] = 0x01; addr.b[4] = 0x02; addr.b[5] = 0x03;
   return ethDropMacAddr(interface, &addr);
}
