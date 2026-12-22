/* SPDX-License-Identifier: GPL-2.0-or-later */
#include "core/ip.c"
#include "ipv4/ipv4_frag.h"
#include "__fc_builtin.h"

#define PROOF_CHECKSUM_CHUNKS (N(IPV4_MAX_FRAG_DATAGRAM_SIZE) + 1)

void proofEvaGeneratedEntry(size_t offset, size_t length)
{
   Ipv4FragDesc fragment = {0};
   uint32_t payload[PROOF_CHECKSUM_CHUNKS][384];
   uint_t i;
   Frama_C_make_unknown((char *)payload, sizeof(payload));
   fragment.buffer.maxChunkCount = PROOF_CHECKSUM_CHUNKS;
   fragment.buffer.chunkCount = Frama_C_interval(0, PROOF_CHECKSUM_CHUNKS);
   for(i = 0; i < PROOF_CHECKSUM_CHUNKS; i++)
   {
      uint_t start = Frama_C_interval(0, 3);
      fragment.buffer.chunk[i].address = (uint8_t *)payload[i] + start;
      fragment.buffer.chunk[i].length = Frama_C_interval(0, sizeof(payload[i])-start);
      fragment.buffer.chunk[i].size = sizeof(payload[i])-start;
   }
   /*@ assert metadata_initialized:
      netBufferChunkMetadataInitialized(&fragment.buffer.chunk[0], fragment.buffer.chunkCount);
   */
   /*@ assert payload_initialized:
      netBufferChunksInitialized(&fragment.buffer.chunk[0], fragment.buffer.chunkCount);
   */
#ifdef PROOF_UPPER_HEADER
   uint32_t header[10];
   Frama_C_make_unknown((char *)header, sizeof(header));
   size_t headerLength = Frama_C_interval(0, sizeof(header));
   (void) ipCalcUpperLayerChecksumEx(header, headerLength, (NetBuffer *)&fragment.buffer, offset, length);
#else
   (void) ipCalcChecksumEx((NetBuffer *)&fragment.buffer, offset, length);
#endif
}
