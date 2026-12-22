/* SPDX-License-Identifier: GPL-2.0-or-later */
#include "proof/frama-c/models/auto_ip_callback.h"
#include <__fc_builtin.h>

/* EVA-ONLY ABSTRACTION, not an application callback implementation.
 * Havoc the entire state representation to cover every possible resulting
 * state. The builtin's entropy bookkeeping is analysis-only. No production
 * memory outside state is modified. WP sees only the assumed declaration.
 */
void proofAutoIpStateChangeCallback(AutoIpContext *context,
   NetInterface *interface, AutoIpState newState)
{
   Frama_C_make_unknown((char *)&context->state, sizeof(context->state));
}
