#include "core/net.h"
#include <stdlib.h>
#include <string.h>
void skipEmpty(void) {
 const NetBuffer1 buffer = {.chunkCount=0};
 error_t error=ipv6SkipExtensionHeaders((const NetBuffer *)&buffer,SIZE_MAX,NULL,NULL);
 /*@ assert early_error: error == ERROR_INVALID_HEADER; */
}
void optionsEmpty(void) {
 NetBuffer *buffer=malloc(sizeof(NetBuffer)+sizeof(ChunkDesc)); if(!buffer) return;
 uint8_t bytes[2]; buffer->chunkCount=1;buffer->chunk[0].address=bytes;buffer->chunk[0].length=2;
 error_t error=ipv6ParseOptions(NULL,buffer,SIZE_MAX,1,0,NULL);
 /*@ assert empty_success: error == NO_ERROR; */
 free(buffer);
}
void skipActive(void) {
 NetBuffer *buffer=malloc(sizeof(NetBuffer)+sizeof(ChunkDesc)); if(!buffer) return;
 uint8_t bytes[64]={0};bytes[6]=0;bytes[40]=44;bytes[48]=17;
 buffer->chunkCount=1;buffer->chunk[0].address=bytes;buffer->chunk[0].length=64;
 size_t offset;uint8_t next;
 error_t error=ipv6SkipExtensionHeaders(buffer,0,&next,&offset);
 /*@ assert success: error == NO_ERROR; */
 /*@ assert parsed: offset == 56 && next == 17; */
 free(buffer);
}
void optionsActive(void) {
 NetBuffer *buffer=malloc(sizeof(NetBuffer)+sizeof(ChunkDesc));if(!buffer) return;
 uint8_t bytes[64]={0};bytes[40]=0;bytes[41]=1;bytes[42]=1;bytes[44]=5;bytes[45]=2;
 buffer->chunkCount=1;buffer->chunk[0].address=bytes;buffer->chunk[0].length=64;
 NetRxAncillary ancillary;
 error_t error=ipv6ParseOptions(NULL,buffer,0,40,8,&ancillary);
 /*@ assert success: error == NO_ERROR; */
 /*@ assert alert: ancillary.routerAlert == TRUE; */
 free(buffer);
}
void helperAt(void) {
 uint8_t bytes[16];NetBuffer1 buffer;buffer.chunkCount=1;buffer.chunk[0].address=bytes;buffer.chunk[0].length=16;
 void *p=netBufferAt((NetBuffer *)&buffer,8,2);
 /*@ assert exact: p == bytes+8; */
}
void helperLength(void) {
 NetBuffer1 buffer;buffer.chunkCount=1;buffer.chunk[0].length=513;
 size_t n=netBufferGetLength((NetBuffer *)&buffer);
 /*@ assert exact: n == 513; */
}
void helperSwap(void) {(void)swapInt16(0x1234);}
/*@ ensures false_control: \false; */
void falseSkip(void) {skipEmpty();}
/*@ ensures false_control: \false; */
void falseOptions(void) {const NetBuffer1 b={.chunkCount=0};(void)ipv6ParseOptions(NULL,(const NetBuffer *)&b,SIZE_MAX,SIZE_MAX,SIZE_MAX,NULL);}
/*@ ensures false_control: \false; */
void falseAt(void) {const NetBuffer1 b={.chunkCount=0};(void)netBufferAt((const NetBuffer *)&b,SIZE_MAX,SIZE_MAX);}
/*@ ensures false_control: \false; */
void falseLength(void) {const NetBuffer1 b={.chunkCount=0};(void)netBufferGetLength((const NetBuffer *)&b);}
void negativeCountPointer(void) {(void)ipv6SkipExtensionHeaders(NULL,0,NULL,NULL);}
void negativeCountInit(void) {NetBuffer1 b;(void)ipv6ParseOptions(NULL,(NetBuffer *)&b,0,0,0,NULL);}
void negativeSingle(void) {NetBuffer1 b;b.chunkCount=2;(void)ipv6SkipExtensionHeaders((NetBuffer *)&b,0,NULL,NULL);}
void negativePayload(void) {NetBuffer1 b;uint8_t bytes[4]={0};b.chunkCount=1;b.chunk[0].address=bytes;b.chunk[0].length=64;uint8_t next;size_t off;(void)ipv6SkipExtensionHeaders((NetBuffer *)&b,0,&next,&off);}
void negativeInitialized(void) {NetBuffer1 b;uint8_t bytes[64];b.chunkCount=1;b.chunk[0].address=bytes;b.chunk[0].length=64;uint8_t next;size_t off;(void)ipv6SkipExtensionHeaders((NetBuffer *)&b,0,&next,&off);}
void negativeOutputs(void) {NetBuffer1 b;uint8_t bytes[64]={0};bytes[6]=17;b.chunkCount=1;b.chunk[0].address=bytes;b.chunk[0].length=64;(void)ipv6SkipExtensionHeaders((NetBuffer *)&b,0,NULL,NULL);}
void negativeOutputSeparation(void) {NetBuffer1 b;uint8_t bytes[64]={0};bytes[6]=17;b.chunkCount=1;b.chunk[0].address=bytes;b.chunk[0].length=64;size_t off;(void)ipv6SkipExtensionHeaders((NetBuffer *)&b,0,(uint8_t *)&off,&off);}
void negativeAction(void) {NetBuffer1 b;uint8_t bytes[64]={0};bytes[40]=128;b.chunkCount=1;b.chunk[0].address=bytes;b.chunk[0].length=64;(void)ipv6ParseOptions(NULL,(NetBuffer *)&b,0,40,2,NULL);}
void negativeAncillarySeparation(void) {NetBuffer1 b;uint8_t bytes[64]={0};bytes[40]=5;bytes[41]=2;b.chunkCount=1;b.chunk[0].address=bytes;b.chunk[0].length=64;(void)ipv6ParseOptions(NULL,(NetBuffer *)&b,0,40,4,(NetRxAncillary *)bytes);}
void negativeWrap(void) {NetBuffer1 b;uint8_t bytes[16];b.chunkCount=1;b.chunk[0].address=bytes;b.chunk[0].length=16;(void)netBufferAt((NetBuffer *)&b,1,SIZE_MAX);}
void laterChunkChallenge(void) {NetBuffer *b=malloc(sizeof(NetBuffer)+2*sizeof(ChunkDesc));if(!b)return;uint8_t bytes[64]={0};bytes[6]=17;b->chunkCount=2;b->chunk[0].address=bytes;b->chunk[0].length=40;b->chunk[1].address=bytes+40;b->chunk[1].length=24;uint8_t next;size_t off;(void)ipv6SkipExtensionHeaders(b,0,&next,&off);free(b);}
