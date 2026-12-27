#include "core/ethernet_misc.c"
#include <__fc_builtin.h>
_Static_assert(ETH_MIN_FRAME_SIZE-ETH_CRC_SIZE==60,"Padding threshold");
void proofEvaGeneratedEntry(void) {
size_t n=Frama_C_unsigned_long_long_interval(60,18446744073709551615ULL);
 error_t error=ethPadFrame(NULL,&n);
 /*@ assert sufficient: error==NO_ERROR && n>=60; */
 const size_t readonlyLength=60;
 error=ethPadFrame(NULL,(size_t*)&readonlyLength);
 /*@ assert readonly_sufficient: error==NO_ERROR && readonlyLength==60; */
 union { NetBuffer buffer;struct { uint_t chunkCount,maxChunkCount;ChunkDesc chunk[2]; } fields; } obj;
 obj.fields.chunkCount=4294967295U;obj.fields.maxChunkCount=0;
 n=Frama_C_interval(0,59);size_t old=n;
 error=ethPadFrame(&obj.buffer,&n);
 /*@ assert full: error==ERROR_FAILURE && n<60 && obj.fields.chunkCount==4294967295U; */
 const size_t readonlyShort=1;
 error=ethPadFrame(&obj.buffer,(size_t*)&readonlyShort);
 /*@ assert readonly_full: error==ERROR_FAILURE && readonlyShort==1; */
obj.fields.chunkCount=0;obj.fields.maxChunkCount=4294967295U;n=0;
error=ethPadFrame(&obj.buffer,&n);
/*@ assert padded_0: error==NO_ERROR && n==60 && obj.fields.chunkCount==1 && obj.fields.chunk[0].length==60 && obj.fields.chunk[0].size==0; */
/*@ assert zero_0: ((uint8_t*)obj.fields.chunk[0].address)[0]==0; */
obj.fields.chunkCount=0;obj.fields.maxChunkCount=4294967295U;n=1;
error=ethPadFrame(&obj.buffer,&n);
/*@ assert padded_1: error==NO_ERROR && n==60 && obj.fields.chunkCount==1 && obj.fields.chunk[0].length==59 && obj.fields.chunk[0].size==0; */
/*@ assert zero_1: ((uint8_t*)obj.fields.chunk[0].address)[0]==0; */
obj.fields.chunkCount=0;obj.fields.maxChunkCount=4294967295U;n=59;
error=ethPadFrame(&obj.buffer,&n);
/*@ assert padded_59: error==NO_ERROR && n==60 && obj.fields.chunkCount==1 && obj.fields.chunk[0].length==1 && obj.fields.chunk[0].size==0; */
/*@ assert zero_59: ((uint8_t*)obj.fields.chunk[0].address)[0]==0; */
/*@ assert unused: !\initialized(&obj.fields.chunk[1].address); */

}
