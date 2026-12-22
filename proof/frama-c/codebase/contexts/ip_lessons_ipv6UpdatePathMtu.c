/* SPDX-License-Identifier: GPL-2.0-or-later */
#include "ipv6/ipv6_pmtu.c"
#include "proof/frama-c/codebase/contexts/ip_lessons_initialized.h"
void proofEvaGeneratedEntry(void)
{
   proofInitializeIpLists();
   Ipv6Addr address;
   Frama_C_make_unknown((char *) &address, sizeof(address));
   uint_t index;
   Frama_C_make_unknown((char *) &index, sizeof(index));
   size_t mtu;
   Frama_C_make_unknown((char *) &mtu, sizeof(mtu));
   Frama_C_make_unknown((char *) &proofInterface.ipv6Context.linkMtu, sizeof(size_t));
   for(int i = 0; i < NDP_DEST_CACHE_SIZE; i++)
   {
      Frama_C_make_unknown((char *) &proofInterface.ndpContext.destCache[i].destAddr, sizeof(Ipv6Addr));
      Frama_C_make_unknown((char *) &proofInterface.ndpContext.destCache[i].pathMtu, sizeof(size_t));
   }
   (void) ipv6UpdatePathMtu(&proofInterface, &address, mtu);
}
