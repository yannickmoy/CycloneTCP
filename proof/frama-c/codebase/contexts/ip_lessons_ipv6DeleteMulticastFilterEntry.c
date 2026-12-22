/* SPDX-License-Identifier: GPL-2.0-or-later */
#include "ipv6/ipv6_multicast.c"
#include "proof/frama-c/codebase/contexts/ip_lessons_initialized.h"
void proofEvaGeneratedEntry(void)
{
   proofInitializeIpLists();
   Ipv6Addr address;
   Frama_C_make_unknown((char *) &address, sizeof(address));
   uint_t index;
   Frama_C_make_unknown((char *) &index, sizeof(index));
   for(int i = 0; i < IPV6_MULTICAST_FILTER_SIZE; i++)
      Frama_C_make_unknown((char *) &proofInterface.ipv6Context.multicastFilter[i].addr, sizeof(Ipv6Addr));
   (void) ipv6DeleteMulticastFilterEntry(&proofInterface.ipv6Context.multicastFilter[Frama_C_interval(0, IPV6_MULTICAST_FILTER_SIZE-1)]);
}
