#include "core/net_mem.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <stdlib.h>
_Static_assert(sizeof(size_t)==8 && sizeof(uint_t)==4 && sizeof(((ChunkDesc *)0)->length)==2,"Reviewed descriptor widths");
void proofEvaGeneratedEntry(void) {
 NetBuffer empty;
 empty.chunkCount=UINT32_MAX;empty.maxChunkCount=0;
 error_t e=netBufferAppend(&empty,NULL,SIZE_MAX);
 /*@ assert inverted_capacity: e==ERROR_FAILURE && empty.chunkCount==UINT32_MAX && empty.maxChunkCount==0; */
 empty.chunkCount=0;
 e=netBufferAppend(&empty,NULL,0);
 /*@ assert zero_capacity: e==ERROR_FAILURE && empty.chunkCount==0; */
 NetBuffer *buffer=malloc(sizeof(NetBuffer)+2*sizeof(ChunkDesc));
 if(buffer==NULL)return;
 buffer->chunkCount=0;buffer->maxChunkCount=2;
 char opaque;void *p=&opaque+1;
 size_t n=Frama_C_unsigned_long_long_interval(0,SIZE_MAX);
 /*@ assert descriptor_unwritten: !\initialized(&buffer->chunk[0].address) && !\initialized(&buffer->chunk[0].length) && !\initialized(&buffer->chunk[0].size); */
 e=netBufferAppend(buffer,p,n);
 /*@ assert first_result: e==NO_ERROR && buffer->chunkCount==1; */
 /*@ assert first_address: buffer->chunk[0].address==p; */
 /*@ assert first_length: buffer->chunk[0].length==(uint16_t)n; */
 /*@ assert first_size: buffer->chunk[0].size==0; */
 /*@ assert first_initialized: \initialized(&buffer->chunk[0].address) && \initialized(&buffer->chunk[0].length) && \initialized(&buffer->chunk[0].size); */
 /*@ assert next_unwritten: !\initialized(&buffer->chunk[1].address) && !\initialized(&buffer->chunk[1].length) && !\initialized(&buffer->chunk[1].size); */
 e=netBufferAppend(buffer,NULL,65536);
 /*@ assert truncated_success: e==NO_ERROR && buffer->chunkCount==2 && buffer->chunk[1].length==0; */
 /*@ assert null_source: buffer->chunk[1].address==\null && buffer->chunk[1].size==0; */
 /*@ assert first_preserved: buffer->chunk[0].address==p && buffer->chunk[0].length==(uint16_t)n && buffer->chunk[0].size==0; */
 e=netBufferAppend(buffer,buffer,SIZE_MAX);
 /*@ assert full_result: e==ERROR_FAILURE && buffer->chunkCount==2; */
 /*@ assert last_preserved: buffer->chunk[1].address==\null && buffer->chunk[1].length==0 && buffer->chunk[1].size==0; */
 /*@ assert capacity_preserved: buffer->maxChunkCount==2; */
 /*@ assert opaque_unwritten: !\initialized(&opaque); */
 free(buffer);
}
