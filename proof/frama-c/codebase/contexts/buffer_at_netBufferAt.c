#include "core/net_mem.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <stdlib.h>
_Static_assert(sizeof(size_t)==8 && sizeof(uint_t)==4 && sizeof(((ChunkDesc *)0)->length)==2,"Reviewed descriptor widths");
void proofEvaGeneratedEntry(void) {
 NetBuffer empty;empty.chunkCount=0;
 size_t large=Frama_C_unsigned_long_long_interval(0,SIZE_MAX);
 void *result=netBufferAt(&empty,large,0);
 /*@ assert empty_result: result==\null; */
 /*@ assert unused_capacity: !\initialized(&empty.maxChunkCount); */
 NetBuffer *buffer=malloc(sizeof(NetBuffer)+3*sizeof(ChunkDesc));if(buffer==NULL)return;
 uint8_t bytes[32];uint8_t marker=Frama_C_interval(0,255);bytes[31]=marker;
 buffer->chunkCount=1;buffer->chunk[0].address=bytes;buffer->chunk[0].length=16;buffer->chunk[0].size=0;
 result=netBufferAt(buffer,0,16);
 /*@ assert whole_first: result==&bytes[0]; */
 /*@ assert readable: \valid_read((uint8_t *)result+(0 .. 15)); */
 /*@ assert payload_unwritten: !\initialized(&bytes[0]); */
 result=netBufferAt(buffer,15,1);
 /*@ assert last_byte: result==&bytes[15]; */
 result=netBufferAt(buffer,15,2);
 /*@ assert crossing: result==\null; */
 result=netBufferAt(buffer,0,0);
 /*@ assert empty_inside: result==&bytes[0]; */
 result=netBufferAt(buffer,16,0);
 /*@ assert empty_at_end: result==\null; */
 buffer->chunkCount=3;buffer->chunk[0].address=NULL;buffer->chunk[0].length=0;
 buffer->chunk[1].address=bytes;buffer->chunk[1].length=7;buffer->chunk[1].size=0;
 buffer->chunk[2].address=bytes+7;buffer->chunk[2].length=9;buffer->chunk[2].size=65535;
 result=netBufferAt(buffer,0,7);
 /*@ assert skip_empty: result==&bytes[0]; */
 result=netBufferAt(buffer,7,9);
 /*@ assert next_chunk: result==&bytes[7]; */
 result=netBufferAt(buffer,6,2);
 /*@ assert no_cross_chunk: result==\null; */
 result=netBufferAt(buffer,16,0);
 /*@ assert final_end: result==\null; */
 result=netBufferAt(buffer,SIZE_MAX,0);
 /*@ assert huge_offset: result==\null; */
 result=netBufferAt(buffer,0,SIZE_MAX);
 /*@ assert huge_length: result==\null; */
 buffer->chunkCount=1;buffer->chunk[0].address=&buffer->chunkCount;buffer->chunk[0].length=sizeof(buffer->chunkCount);
 result=netBufferAt(buffer,0,sizeof(buffer->chunkCount));
 /*@ assert metadata_payload: result==&buffer->chunkCount; */
 /*@ assert metadata_preserved: buffer->chunkCount==1 && buffer->chunk[0].length==sizeof(buffer->chunkCount) && buffer->chunk[0].size==0; */
 /*@ assert metadata_initialized: \initialized(&buffer->chunkCount); */
 /*@ assert marker_preserved: bytes[31]==marker; */
 /*@ assert capacity_still_unwritten: !\initialized(&buffer->maxChunkCount); */
 free(buffer);
}
