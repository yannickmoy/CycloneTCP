/* SPDX-License-Identifier: GPL-2.0-or-later */
#include "ipv4/auto_ip_misc.c"
#include <__fc_builtin.h>

/* Separate initialized storage, both callback choices and interface choices.
 * Scalar entry arguments are unrestricted. This context does not cover every
 * aliasing arrangement allowed by the independent WP contract.
 */
void proofEvaGeneratedEntry(AutoIpState newState, systime_t delay)
{
   AutoIpContext context;
   NetContext network;
   NetInterface interface;
   osMemset(&context, 0, sizeof(context));
   osMemset(&network, 0, sizeof(network));
   osMemset(&interface, 0, sizeof(interface));
   context.netContext = &network;
   context.interface = Frama_C_interval(0, 1) ? &interface : NULL;
   context.stateChangeEvent = Frama_C_interval(0, 1) ?
      proofAutoIpStateChangeCallback : NULL;
   autoIpChangeState(&context, newState, delay);
}
