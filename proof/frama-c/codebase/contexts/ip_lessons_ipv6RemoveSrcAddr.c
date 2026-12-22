/* SPDX-License-Identifier: GPL-2.0-or-later */
#include "ipv6/ipv6_multicast.c"
#include "proof/frama-c/codebase/contexts/ip_lessons_initialized.h"
void proofEvaGeneratedEntry(void)
{
   Ipv6SrcAddrList list;
   Ipv6Addr address;
   osMemset(&list, 0, sizeof(list));
   Frama_C_make_unknown((char *) &address, sizeof(address));
   list.numSources = Frama_C_interval(0, IPV6_MAX_MULTICAST_SOURCES);
   for(int i = 0; i < IPV6_MAX_MULTICAST_SOURCES; i++)
      Frama_C_make_unknown((char *) &list.sources[i], sizeof(Ipv6Addr));
   (void) ipv6RemoveSrcAddr(&list, &address);
}
