/* SPDX-License-Identifier: GPL-2.0-or-later */
/* Finite context: both argument branches and enable values, all cache states.
 * Slot zero can own one queued heap buffer with zero or one data chunk; other
 * queues are empty. Allocation failures are retained. Other ownership graphs,
 * multiple pending packets and larger/multipart buffers are not covered. */
#include "ipv4/arp.c"
#include <__fc_builtin.h>
#include <stdlib.h>
static NetContext proofNetwork;
static NetInterface proofInterface;
void proofEvaGeneratedEntry(void)
{
   bool_t enable = Frama_C_interval(0, 1);
   osMemset(&proofNetwork, 0, sizeof(proofNetwork));
   osMemset(&proofInterface, 0, sizeof(proofInterface));
   proofInterface.netContext = &proofNetwork;
   proofNetwork.interfaces = &proofInterface;
   proofNetwork.numInterfaces = 1;
   proofInterface.enableArp = Frama_C_interval(0, 1);
   for(int i = 0; i < ARP_CACHE_SIZE; i++)
   {
      proofInterface.arpCache[i].state = Frama_C_interval(ARP_STATE_NONE,
         ARP_STATE_PERMANENT);
      proofInterface.arpCache[i].queueSize = 0;
   }
   // One uniquely allocated queued buffer with one uniquely allocated chunk.
   if(proofInterface.arpCache[0].state == ARP_STATE_INCOMPLETE &&
      Frama_C_interval(0, 1))
   {
      NetBuffer *buffer = malloc(sizeof(NetBuffer) + sizeof(ChunkDesc));
      if(buffer != NULL)
      {
         osMemset(buffer, 0, sizeof(NetBuffer) + sizeof(ChunkDesc));
         buffer->maxChunkCount = 1;
         buffer->chunk[0].address = malloc(16);
         if(buffer->chunk[0].address != NULL)
         {
            buffer->chunkCount = 1;
            buffer->chunk[0].size = 16;
            buffer->chunk[0].length = 16;
         }
         proofInterface.arpCache[0].queue[0].buffer = buffer;
         proofInterface.arpCache[0].queueSize = 1;
      }
   }
   if(Frama_C_interval(0, 1))
      (void) arpEnable(NULL, enable);
   else
      (void) arpEnable(&proofInterface, enable);
}
