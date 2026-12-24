/* Focused controls for the actual shared ACSL predicates. */
#include "core/net.h"
#include "core/ip.h"
/*@ terminates \true; exits \false; assigns \nothing; */
void range_controls(void)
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
   /*@ assert single_payload: netBufferChunkRangeInitialized(&chunks[0],4,4); */
   /*@ assert rejects_prefix: !netBufferChunkRangeInitialized(&chunks[0],3,4); */
   /*@ assert rejects_suffix: !netBufferChunkRangeInitialized(&chunks[1],0,5); */
   /*@ assert empty_range: netBufferChunkRangeInitialized(&chunks[0],0,0); */
   /*@ assert past_end: netBufferChunkRangeInitialized(&chunks[0],8,100); */
   /*@ assert tail_payload: netBufferRangeInitializedTail(&chunks[0],2,4,8); */
   /*@ assert tail_rejects_prefix: !netBufferRangeInitializedTail(&chunks[0],2,3,8); */
   /*@ assert tail_rejects_suffix: !netBufferRangeInitializedTail(&chunks[0],2,4,9); */
   /*@ assert tail_empty: netBufferRangeInitializedTail(&chunks[0],2,0,0); */
   /*@ assert no_chunks: netBufferRangeInitializedTail(&chunks[0],0,0,100); */
   /*@ assert skip_first: netBufferRangeInitializedTail(&chunks[0],2,8,4); */
   /*@ assert skip_all: netBufferRangeInitializedTail(&chunks[0],2,16,100); */
}
