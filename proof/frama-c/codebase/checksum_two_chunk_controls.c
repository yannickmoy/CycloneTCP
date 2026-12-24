/* Controls use the production predicates; bytes outside the slice stay unwritten. */
#include "core/net.h"
#include "core/ip.h"

/*@ terminates \true; exits \false; assigns \nothing; */
void two_chunk_controls(void)
{
   uint8_t bytes[16];
   ChunkDesc chunks[2] = {{bytes,8,8},{bytes+8,8,8}};
   bytes[4] = 42;
   bytes[5] = 42;
   bytes[6] = 42;
   bytes[7] = 42;
   bytes[8] = 42;
   bytes[9] = 42;
   bytes[10] = 42;
   bytes[11] = 42;
   /*@ assert payload: netBufferTwoChunkRangeInitialized(&chunks[0],4,8); */
   /*@ assert rejects_prefix: !netBufferTwoChunkRangeInitialized(&chunks[0],3,8); */
   /*@ assert rejects_suffix: !netBufferTwoChunkRangeInitialized(&chunks[0],4,9); */
   /*@ assert empty: netBufferTwoChunkRangeInitialized(&chunks[0],0,0); */
   /*@ assert skip_first: netBufferTwoChunkRangeInitialized(&chunks[0],8,4); */
   /*@ assert skip_all: netBufferTwoChunkRangeInitialized(&chunks[0],16,100); */
}

/*@
   requires netBufferChunkMetadataReadable(chunks,2);
   requires netBufferChunkMetadataInitialized(&chunks[0],2);
   terminates \true;
   exits \false;
   assigns \nothing;
   ensures netBufferTwoChunkRangeInitialized(&chunks[0],offset,length) <==>
      netBufferRangeInitializedTail(chunks,2,offset,length);
*/
void two_chunk_equivalence(ChunkDesc *chunks, size_t offset, size_t length)
{
}
