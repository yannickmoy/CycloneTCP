/* SPDX-License-Identifier: GPL-2.0-or-later */
/* A finite, initialized byte-buffer context, not all contract-allowed buffers. */
#include <__fc_builtin.h>
static uint8_t proofPayload[64];
void proofEvaGeneratedEntry(void)
{
   size_t length = Frama_C_interval(0, sizeof(proofPayload));
   Frama_C_make_unknown(proofPayload, sizeof(proofPayload));
   PROOF_CRC(proofPayload, length);
   if(length == 0)
      PROOF_CRC(NULL, 0);
}
