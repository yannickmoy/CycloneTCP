#include "core/net_mem.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <stdlib.h>
_Static_assert(sizeof(size_t)==8 && sizeof(uint_t)==4 && sizeof(((ChunkDesc *)0)->length)==2,"Reviewed exact sum fits 64-bit size_t");
void proofEvaGeneratedEntry(void) {
 NetBuffer *buffer=malloc(sizeof(NetBuffer)+4*sizeof(ChunkDesc));
 if(buffer==NULL)return;
 buffer->chunkCount=0;size_t result=netBufferGetLength(buffer);
 /*@ assert empty: result==0; */
 /*@ assert length_unwritten: !\initialized(&buffer->chunk[0].length); */
 uint16_t x0=Frama_C_interval(0,65535);buffer->chunk[0].length=x0;
 uint16_t x1=Frama_C_interval(0,65535);buffer->chunk[1].length=x1;
 uint16_t x2=Frama_C_interval(0,65535);buffer->chunk[2].length=x2;
 uint16_t x3=Frama_C_interval(0,65535);buffer->chunk[3].length=x3;
 buffer->chunkCount=1;result=netBufferGetLength(buffer);
 /*@ assert sum_1: result==(integer)x0; */
 /*@ assert count_1: buffer->chunkCount==1; */
 buffer->chunkCount=2;result=netBufferGetLength(buffer);
 /*@ assert sum_2: result==(integer)x0+(integer)x1; */
 /*@ assert count_2: buffer->chunkCount==2; */
 buffer->chunkCount=3;result=netBufferGetLength(buffer);
 /*@ assert sum_3: result==(integer)x0+(integer)x1+(integer)x2; */
 /*@ assert count_3: buffer->chunkCount==3; */
 buffer->chunkCount=4;result=netBufferGetLength(buffer);
 /*@ assert sum_4: result==(integer)x0+(integer)x1+(integer)x2+(integer)x3; */
 /*@ assert count_4: buffer->chunkCount==4; */
 /*@ assert lengths_preserved: buffer->chunk[0].length==x0 && buffer->chunk[1].length==x1 && buffer->chunk[2].length==x2 && buffer->chunk[3].length==x3; */
 /*@ assert unwritten_address_0: !\initialized(&buffer->chunk[0].address); */
 /*@ assert unwritten_size_0: !\initialized(&buffer->chunk[0].size); */
 /*@ assert unwritten_address_1: !\initialized(&buffer->chunk[1].address); */
 /*@ assert unwritten_size_1: !\initialized(&buffer->chunk[1].size); */
 /*@ assert unwritten_address_2: !\initialized(&buffer->chunk[2].address); */
 /*@ assert unwritten_size_2: !\initialized(&buffer->chunk[2].size); */
 /*@ assert unwritten_address_3: !\initialized(&buffer->chunk[3].address); */
 /*@ assert unwritten_size_3: !\initialized(&buffer->chunk[3].size); */
 /*@ assert capacity_unwritten: !\initialized(&buffer->maxChunkCount); */
 buffer->chunk[0].length=UINT16_MAX;
 buffer->chunk[1].length=UINT16_MAX;
 buffer->chunk[2].length=UINT16_MAX;
 buffer->chunk[3].length=UINT16_MAX;
 result=netBufferGetLength(buffer);
 /*@ assert maximum_lengths: result==262140; */
 free(buffer);
}
