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
   Frama_C_make_unknown((char *)&proofNetwork.ipv6SystemStats.outMcastPkts, sizeof(proofNetwork.ipv6SystemStats.outMcastPkts));
   Frama_C_make_unknown((char *)&proofNetwork.ipv6SystemStats.outMcastOctets, sizeof(proofNetwork.ipv6SystemStats.outMcastOctets));
   Frama_C_make_unknown((char *)&proofNetwork.ipv6SystemStats.outTransmits, sizeof(proofNetwork.ipv6SystemStats.outTransmits));
   Frama_C_make_unknown((char *)&proofNetwork.ipv6SystemStats.outOctets, sizeof(proofNetwork.ipv6SystemStats.outOctets));
   Frama_C_make_unknown((char *)&proofInterface.ipv6IfStats.outMcastPkts, sizeof(proofInterface.ipv6IfStats.outMcastPkts));
   Frama_C_make_unknown((char *)&proofInterface.ipv6IfStats.outMcastOctets, sizeof(proofInterface.ipv6IfStats.outMcastOctets));
   Frama_C_make_unknown((char *)&proofInterface.ipv6IfStats.outTransmits, sizeof(proofInterface.ipv6IfStats.outTransmits));
   Frama_C_make_unknown((char *)&proofInterface.ipv6IfStats.outOctets, sizeof(proofInterface.ipv6IfStats.outOctets));
   ipv6UpdateOutStats(&proofInterface, &address, length);
}
