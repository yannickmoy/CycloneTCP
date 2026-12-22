/* SPDX-License-Identifier: GPL-2.0-or-later */
#include "core/nic.c"
#include "proof/frama-c/codebase/contexts/nic_initialized_pool.h"
error_t proofEvaGeneratedEntry(void)
{
   return nicUpdateMacAddrFilter(proofInitializeInterfaces(0));
}
