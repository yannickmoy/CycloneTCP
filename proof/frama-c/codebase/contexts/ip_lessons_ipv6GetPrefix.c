/* SPDX-License-Identifier: GPL-2.0-or-later */
#include "ipv6/ipv6.c"
#include "proof/frama-c/codebase/contexts/ip_lessons_initialized.h"
void proofEvaGeneratedEntry(void)
{
   proofInitializeIpLists();
   Ipv6Addr address;
   Frama_C_make_unknown((char *) &address, sizeof(address));
   uint_t index;
   Frama_C_make_unknown((char *) &index, sizeof(index));
   Ipv6Addr output;
   uint_t length;
   (void) ipv6GetPrefix(Frama_C_interval(0,1) ? &proofInterface : NULL, index, Frama_C_interval(0,1) ? &output : NULL, &length);
}
