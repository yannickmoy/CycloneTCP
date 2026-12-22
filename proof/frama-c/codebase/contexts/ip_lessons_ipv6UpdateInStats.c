/* SPDX-License-Identifier: GPL-2.0-or-later */
#include "ipv6/ipv6_misc.c"
#include "proof/frama-c/codebase/contexts/ip_lessons_initialized.h"
void proofEvaGeneratedEntry(void)
{
   proofInitializeIpLists();
   Ipv6Addr address;
   size_t length;
   Frama_C_make_unknown((char *)&address, sizeof(address));
   Frama_C_make_unknown((char *)&length, sizeof(length));
   Frama_C_make_unknown((char *)&proofNetwork.ipv6SystemStats.inMcastPkts, sizeof(proofNetwork.ipv6SystemStats.inMcastPkts));
   Frama_C_make_unknown((char *)&proofNetwork.ipv6SystemStats.inMcastOctets, sizeof(proofNetwork.ipv6SystemStats.inMcastOctets));
   Frama_C_make_unknown((char *)&proofInterface.ipv6IfStats.inMcastPkts, sizeof(proofInterface.ipv6IfStats.inMcastPkts));
   Frama_C_make_unknown((char *)&proofInterface.ipv6IfStats.inMcastOctets, sizeof(proofInterface.ipv6IfStats.inMcastOctets));
   ipv6UpdateInStats(&proofInterface, &address, length);
}
