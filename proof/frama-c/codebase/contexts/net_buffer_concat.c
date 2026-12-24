/* Only active descriptor fields are initialized. Payload bytes are intentionally unwritten. */
#include "core/net_mem.c"
#include <__fc_builtin.h>
typedef struct { uint_t chunkCount; uint_t maxChunkCount; ChunkDesc chunk[4]; } ProofBuffer;
static void proofConcatEmptyChunks(void)
{
   ProofBuffer dest, source;
   uint8_t bytes[2];
   dest.chunkCount=0; dest.maxChunkCount=4;
   source.chunkCount=3;
   source.chunk[0].address=bytes; source.chunk[0].length=1;
   source.chunk[1].address=0;
   source.chunk[1].length=0;
   source.chunk[2].address=bytes+1; source.chunk[2].length=1;
   netBufferConcat((NetBuffer *)&dest,(NetBuffer *)&source,0,2);
   dest.chunkCount=0;
   source.chunk[1].address=bytes+2;
   netBufferConcat((NetBuffer *)&dest,(NetBuffer *)&source,0,2);
}
void proofEvaGeneratedEntry(void)
{
   ProofBuffer dest, source;
   uint8_t destBytes[32], sourceBytes[32];
   dest.chunkCount = Frama_C_interval(0,4);
   source.chunkCount = Frama_C_interval(0,4);
   dest.maxChunkCount = 4;
   for(uint_t i=0; i<4; i++)
   {
      if(i < dest.chunkCount)
      {
         dest.chunk[i].address = destBytes + 8*i;
         dest.chunk[i].length = Frama_C_interval(0,8);
      }
      if(i < source.chunkCount)
      {
         source.chunk[i].address = sourceBytes + 8*i;
         source.chunk[i].length = Frama_C_interval(0,8);
      }
   }
   netBufferConcat((NetBuffer *)&dest,
      Frama_C_interval(0,1) ? (NetBuffer *)&dest : (NetBuffer *)&source,
      Frama_C_interval(0,33),Frama_C_interval(0,40));
   proofConcatEmptyChunks();
}
