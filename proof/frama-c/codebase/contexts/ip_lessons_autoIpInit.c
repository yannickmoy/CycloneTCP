/* SPDX-License-Identifier: GPL-2.0-or-later */
/* Constructed context: separate storage, null callbacks, link down.
 * Init includes null arguments and null-interface error paths. */
#include "ipv4/auto_ip.c"
#include <__fc_builtin.h>
static NetContext proofNetwork;
static NetInterface proofInterface;
void proofEvaGeneratedEntry(void)
{
   AutoIpContext context;
   osMemset(&proofNetwork, 0, sizeof(proofNetwork));
   osMemset(&proofInterface, 0, sizeof(proofInterface));
   osMemset(&context, 0, sizeof(context));
   proofInterface.netContext = &proofNetwork;
   proofNetwork.interfaces = &proofInterface;
   proofNetwork.numInterfaces = 1;
   AutoIpSettings settings;
   autoIpGetDefaultSettings(&settings);
   settings.interface = Frama_C_interval(0, 1) ? &proofInterface : NULL;
   (void) autoIpInit(Frama_C_interval(0, 1) ? &context : NULL,
      Frama_C_interval(0, 1) ? &settings : NULL);
}
