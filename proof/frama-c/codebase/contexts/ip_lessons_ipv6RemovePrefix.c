/* SPDX-License-Identifier: GPL-2.0-or-later */
#include "ipv6/ipv6_misc.c"
#include "proof/frama-c/codebase/contexts/ip_lessons_initialized.h"
void proofEvaGeneratedEntry(void)
{
   proofInitializeIpLists();
   Ipv6Addr address;
   Frama_C_make_unknown((char *) &address, sizeof(address));
   uint_t index;
   Frama_C_make_unknown((char *) &index, sizeof(index));
   (void) ipv6RemovePrefix(&proofInterface, &address, index);
}
