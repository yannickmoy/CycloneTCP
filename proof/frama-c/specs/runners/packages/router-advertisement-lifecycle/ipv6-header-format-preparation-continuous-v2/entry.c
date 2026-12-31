#include "core/net.h"
#include <stdlib.h>
void hopEarly(void) {
 const size_t offset=7;
 error_t error=ipv6FormatHopByHopOptHeader(NULL,NULL,(size_t *)&offset);
 /*@ assert early_error: error == ERROR_INVALID_PARAMETER; */
 /*@ assert early_unchanged: offset == 7; */
}
void fragmentEarly(void) {
 const size_t offset=0;
 error_t error=ipv6FormatFragmentHeader(UINT32_MAX,SIZE_MAX,NULL,NULL,(size_t *)&offset);
 /*@ assert early_error: error == ERROR_INVALID_PARAMETER; */
}
void hopActive(void) {
 NetBuffer *buffer=malloc(sizeof(NetBuffer)+sizeof(ChunkDesc));
 if(buffer==NULL) return;
 uint8_t bytes[32]; size_t offset=16; uint8_t next=17;
 buffer->chunkCount=1; buffer->chunk[0].address=bytes; buffer->chunk[0].length=32;
 error_t error=ipv6FormatHopByHopOptHeader(&next,buffer,&offset);
 /*@ assert encoded: error == NO_ERROR && offset == 8 && next == 0; */
 /*@ assert fields: bytes[8] == 17 && bytes[9] == 0 && bytes[10] == 5 && bytes[11] == 2 && bytes[12] == 0 && bytes[13] == 0 && bytes[14] == 1 && bytes[15] == 0; */
 free(buffer);
}
void fragmentActive(void) {
 NetBuffer *buffer=malloc(sizeof(NetBuffer)+sizeof(ChunkDesc));
 if(buffer==NULL) return;
 uint8_t bytes[32]; size_t offset=16; uint8_t next=17;
 buffer->chunkCount=1; buffer->chunk[0].address=bytes; buffer->chunk[0].length=32;
 error_t error=ipv6FormatFragmentHeader(0x12345678,0x9abc,&next,buffer,&offset);
 /*@ assert encoded: error == NO_ERROR && offset == 8 && next == 44; */
 /*@ assert fields: bytes[8] == 17 && bytes[9] == 0 && bytes[10] == 0x9a && bytes[11] == 0xbc && bytes[12] == 0x12 && bytes[13] == 0x34 && bytes[14] == 0x56 && bytes[15] == 0x78; */
 free(buffer);
}
void helperFirst(void) {
 NetBuffer *buffer=malloc(sizeof(NetBuffer)+sizeof(ChunkDesc));
 if(buffer==NULL) return;
 uint8_t bytes[32]; buffer->chunkCount=1;
 buffer->chunk[0].address=bytes; buffer->chunk[0].length=32;
 void *result=netBufferAt(buffer,8,0);
 /*@ assert returned: result == bytes+8; */
 free(buffer);
}
void helperSwap(void) { (void)swapInt16(0x1234); (void)swapInt32(0x12345678); }
/*@ ensures false_control: \false; */
void falseHop(void) { hopEarly(); }
/*@ ensures false_control: \false; */
void falseFragment(void) { fragmentEarly(); }
/*@ ensures false_control: \false; */
void falseAt(void) {
 uint8_t bytes[16]; NetBuffer1 buffer;
 buffer.chunkCount=1; buffer.chunk[0].address=bytes; buffer.chunk[0].length=16;
 (void)netBufferAt((NetBuffer *)&buffer,0,0);
}
void negativeOffsetPointer(void) { (void)ipv6FormatHopByHopOptHeader(NULL,NULL,NULL); }
void negativeOffsetInitialized(void) { size_t offset; (void)ipv6FormatHopByHopOptHeader(NULL,NULL,&offset); }
void negativeNext(void) {
 uint8_t bytes[16]; NetBuffer1 buffer; size_t offset=8;
 buffer.chunkCount=1; buffer.chunk[0].address=bytes; buffer.chunk[0].length=16;
 (void)ipv6FormatFragmentHeader(0,0,NULL,(NetBuffer *)&buffer,&offset);
}
void negativeExtent(void) {
 uint8_t bytes[4]; NetBuffer1 buffer; size_t offset=8; uint8_t next=17;
 buffer.chunkCount=1; buffer.chunk[0].address=bytes; buffer.chunk[0].length=4;
 (void)ipv6FormatHopByHopOptHeader(&next,(NetBuffer *)&buffer,&offset);
}
void negativePayload(void) {
 uint8_t bytes[3]; NetBuffer1 buffer; size_t offset=8; uint8_t next=17;
 buffer.chunkCount=1; buffer.chunk[0].address=bytes; buffer.chunk[0].length=16;
 (void)ipv6FormatHopByHopOptHeader(&next,(NetBuffer *)&buffer,&offset);
}
void negativeSeparation(void) {
 uint8_t bytes[16]; NetBuffer1 buffer; size_t offset=8;
 buffer.chunkCount=1; buffer.chunk[0].address=bytes; buffer.chunk[0].length=16;
 (void)ipv6FormatFragmentHeader(0,0,(uint8_t *)&offset,(NetBuffer *)&buffer,&offset);
}
void negativeAtNonempty(void) {
 uint8_t bytes[16]; NetBuffer1 buffer;
 buffer.chunkCount=0; buffer.chunk[0].address=bytes; buffer.chunk[0].length=16;
 (void)netBufferAt((NetBuffer *)&buffer,0,0);
}
void laterChunkChallenge(void) {
 NetBuffer *buffer=malloc(sizeof(NetBuffer)+2*sizeof(ChunkDesc));
 if(buffer==NULL) return;
 uint8_t first[8],second[16]; uint8_t next=17; size_t offset=16;
 buffer->chunkCount=2; buffer->chunk[0].address=first; buffer->chunk[0].length=8;
 buffer->chunk[1].address=second; buffer->chunk[1].length=16;
 (void)ipv6FormatHopByHopOptHeader(&next,buffer,&offset);
 free(buffer);
}
