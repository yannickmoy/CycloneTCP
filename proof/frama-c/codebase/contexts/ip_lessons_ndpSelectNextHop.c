/* SPDX-License-Identifier: GPL-2.0-or-later */
/* Finite initialized interface context, including optional unreachable address. */
#include "ipv6/ndp_misc.c"
#include "proof/frama-c/codebase/contexts/ip_lessons_initialized.h"
void proofEvaGeneratedEntry(void)
{
   proofInitializeIpLists();
   Ipv6Addr destination, unreachable, output;
   Frama_C_make_unknown((char *)&destination, sizeof(destination));
   Frama_C_make_unknown((char *)&unreachable, sizeof(unreachable));
   osMemset(&output, 0, sizeof(output));
   for(int i = 0; i < NDP_NEIGHBOR_CACHE_SIZE; i++)
   {
      Frama_C_make_unknown((char *)&proofInterface.ndpContext.neighborCache[i].ipAddr, sizeof(Ipv6Addr));
      proofInterface.ndpContext.neighborCache[i].state = Frama_C_interval(0, 6);
   }
   const Ipv6Addr *bad = Frama_C_interval(0, 1) ? &unreachable : NULL;
   (void) ndpSelectNextHop(&proofInterface, &destination, bad, &output, Frama_C_interval(0, 1));
}
