/* SPDX-License-Identifier: GPL-2.0-or-later */
#ifndef PROOF_AUTO_IP_CALLBACK_H
#define PROOF_AUTO_IP_CALLBACK_H
#include "core/net.h"
#include "ipv4/auto_ip.h"

/* Opt-in external environment model, never linked into the native library.
 * No application implementation is present or claimed verified. This symbol
 * represents a callback satisfying the following assumed contract. Reads and
 * value dependencies are deliberately unrestricted (no invented from clause).
 * Eva uses the separate arbitrary-state abstraction in auto_ip_callback_eva.c.
 */
/*@
   requires \valid(context);
   terminates \true;
   exits \false;
   assigns context->state;
   allocates \nothing;
   frees \nothing;
*/
extern void proofAutoIpStateChangeCallback(AutoIpContext *context,
   NetInterface *interface, AutoIpState newState);

#define FRAMAC_AUTO_IP_CALLBACK_MODEL 1
#endif
