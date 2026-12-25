#include "ppp/ppp.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <stdlib.h>
_Static_assert(sizeof(size_t)==8 && sizeof(uint_t)==4,"Reviewed chunk-counter profile");
void proofEvaGeneratedEntry(void) {
 NetBuffer *buffer=malloc(sizeof(NetBuffer)+3*sizeof(ChunkDesc));
 if(buffer==NULL)return;
 uint8_t bytes[6];
 bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);
 bytes[4]=Frama_C_interval(0,255);bytes[5]=Frama_C_interval(0,255);
 uint8_t a=bytes[1],b=bytes[2],c=bytes[4],d=bytes[5];
 buffer->chunkCount=UINT32_MAX;
 uint16_t result=pppCalcFcsEx(buffer,SIZE_MAX,0);
 /*@ assert empty_length: result==0; */
 /*@ assert empty_metadata_unwritten: !\initialized(&buffer->chunk[0].length); */
 buffer->chunkCount=0;result=pppCalcFcsEx(buffer,SIZE_MAX,SIZE_MAX);
 /*@ assert empty_count: result==0; */
 buffer->chunkCount=3;
 buffer->chunk[0].address=bytes;buffer->chunk[0].length=3;
 buffer->chunk[1].address=NULL;buffer->chunk[1].length=0;
 buffer->chunk[2].address=bytes+3;buffer->chunk[2].length=3;
 result=pppCalcFcsEx(buffer,1,2);
 /*@ assert selected_bytes_preserved: bytes[1]==a && bytes[2]==b && bytes[4]==c && bytes[5]==d; */
 result=pppCalcFcsEx(buffer,4,SIZE_MAX);
 /*@ assert tail_bytes_preserved: bytes[1]==a && bytes[2]==b && bytes[4]==c && bytes[5]==d; */
 result=pppCalcFcsEx(buffer,SIZE_MAX,SIZE_MAX);
 /*@ assert beyond_end: result==0; */
 /*@ assert unrequested_prefix: !\initialized(&bytes[0]); */
 /*@ assert skipped_prefix: !\initialized(&bytes[3]); */
 /*@ assert size_unwritten: !\initialized(&buffer->chunk[0].size); */
 /*@ assert capacity_unwritten: !\initialized(&buffer->maxChunkCount); */
 /*@ assert count_preserved: buffer->chunkCount==3; */
 /*@ assert lengths_preserved: buffer->chunk[0].length==3 && buffer->chunk[1].length==0 && buffer->chunk[2].length==3; */
 /*@ assert addresses_preserved: buffer->chunk[0].address==&bytes[0] && buffer->chunk[1].address==\null && buffer->chunk[2].address==&bytes[3]; */
 free(buffer);
}
