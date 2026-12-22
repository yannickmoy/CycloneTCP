/* SPDX-License-Identifier: GPL-2.0-or-later */
/* Eva context only: this constructs storage, not a full-contract WP entry.
 * Link core/net_mem.c as well, so Eva analyzes the real netBufferAt body.
 */
#include "ipv6/ipv6_frag.c"
#include "__fc_builtin.h"

#define PROOF_CHUNK_COUNT (N(IPV6_MAX_FRAG_DATAGRAM_SIZE) + 1)

void proofEvaGeneratedEntry(size_t unfragPartLen, uint16_t first, uint16_t last, int withPrevious)
{
   Ipv6FragDesc frag = {0};
   uint8_t payload[PROOF_CHUNK_COUNT][NET_MEM_POOL_BUFFER_SIZE];
   uint_t i;

   /* Restrict the scalar entry state to the target's overflow precondition. */
   if(unfragPartLen > SIZE_MAX - UINT16_MAX - sizeof(Ipv6HoleDesc))
      return;

   /* Arbitrary initialized bytes, rather than a single all-zero payload. */
   Frama_C_make_unknown((char *)payload, sizeof(payload));
   frag.unfragPartLen = unfragPartLen;
   frag.buffer.maxChunkCount = PROOF_CHUNK_COUNT;
   frag.buffer.chunkCount = Frama_C_interval(0, PROOF_CHUNK_COUNT);

   for(i = 0; i < PROOF_CHUNK_COUNT; i++)
   {
      frag.buffer.chunk[i].address = payload[i];
      frag.buffer.chunk[i].length = Frama_C_interval(0, NET_MEM_POOL_BUFFER_SIZE);
      frag.buffer.chunk[i].size = NET_MEM_POOL_BUFFER_SIZE;
   }

   /* These are checked assertions, not assumptions of the target's result. */
   /*@ assert context_metadata_initialized: \initialized(&frag.buffer); */
   /*@ assert context_payload_initialized:
      \initialized((uint8_t *)payload + (0 .. sizeof(payload)-1));
   */
   Ipv6HoleDesc previous;
   Frama_C_make_unknown((char *)&previous, sizeof(previous));
   frag.firstHole = Frama_C_interval(0, UINT16_MAX);
   (void) ipv6InsertHole(&frag, withPrevious ? &previous : NULL, first, last);
}
