/* SPDX-License-Identifier: GPL-2.0-or-later */
#include "core/nic.c"
#include "proof/frama-c/codebase/contexts/nic_initialized_pool.h"
NetInterface *proofEvaGeneratedEntry(void)
{
   NetInterface *interface = proofInitializeInterfaces(1);
   return nicGetPhysicalInterface(interface);
}
