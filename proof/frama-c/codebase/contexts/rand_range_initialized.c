/* SPDX-License-Identifier: GPL-2.0-or-later */
/* Functional/RTE context: arbitrary initialized state bytes and entropy word,
 * arbitrary bounds, one concrete context object, plus supported null/default
 * calls. No claim about random-output distribution or generator security. */
#include "core/net_misc.c"
#include <__fc_builtin.h>

static NetContext proofContext;

void proofEvaGeneratedEntry(uint32_t min, uint32_t max)
{
   Frama_C_make_unknown(proofContext.randState.s,
      sizeof(proofContext.randState.s));
   Frama_C_make_unknown(&proofContext.entropy, sizeof(proofContext.entropy));
   (void) netGenerateRandRange(&proofContext, min, max);
   if(max <= min)
      (void) netGenerateRandRange(NULL, min, max);
}
