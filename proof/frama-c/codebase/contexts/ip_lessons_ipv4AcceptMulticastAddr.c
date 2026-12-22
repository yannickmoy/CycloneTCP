/* SPDX-License-Identifier: GPL-2.0-or-later */
#include "ipv4/ipv4_multicast.c"
#include "proof/frama-c/codebase/contexts/nic_initialized_pool.h"
void proofEvaGeneratedEntry(void)
{
   NetInterface *interface = proofInitializeInterfaces(0);
   (void) ipv4AcceptMulticastAddr(interface, HTONL(0xE0010203));
}
