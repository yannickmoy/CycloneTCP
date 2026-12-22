/* SPDX-License-Identifier: GPL-2.0-or-later */
/* One initialized chunk; arbitrary bytes, length and in-range offset.
 * This is a finite entry context, not a full-contract proof harness. */
#include "ipv6/icmpv6.c"
#include "ipv4/ipv4_frag.h"
#include "proof/frama-c/codebase/contexts/ip_lessons_initialized.h"
void proofEvaGeneratedEntry(void)
{
   proofInitializeIpLists();
   Ipv4FragDesc fragment;
   osMemset(&fragment, 0, sizeof(fragment));
   uint32_t payload[64];
   Ipv6PseudoHeader pseudoHeader;
   Frama_C_make_unknown((char *)payload, sizeof(payload));
   Frama_C_make_unknown((char *)&pseudoHeader, sizeof(pseudoHeader));
   fragment.buffer.maxChunkCount = 1;
   fragment.buffer.chunkCount = 1;
   fragment.buffer.chunk[0].address = payload;
   fragment.buffer.chunk[0].length = Frama_C_interval(0, sizeof(payload));
   fragment.buffer.chunk[0].size = sizeof(payload);
   size_t offset = Frama_C_interval(0, fragment.buffer.chunk[0].length);
   /*@ assert context_payload_initialized:
      \initialized((uint8_t *)payload + (0 .. sizeof(payload)-1)); */
   NetRxAncillary ancillary = {0};
   icmpv6ProcessMessage(&proofInterface, &pseudoHeader, (NetBuffer *)&fragment.buffer, offset, &ancillary);
}
