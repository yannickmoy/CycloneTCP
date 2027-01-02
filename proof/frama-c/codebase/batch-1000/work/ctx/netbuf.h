/* Network buffers with exactly the requested size, placed so that one byte too many leaves the array. Stands for core/net_mem.c. */
#include <__fc_builtin.h>
#define NB_MAX 2048
static uint8_t nbMem[NB_MAX + 64]; static union { NetBuffer b; uint8_t raw[sizeof(NetBuffer) + 2 * sizeof(ChunkDesc)]; } nbObj; static size_t nbOff, nbLen;
static int nbFail; /* 1: allocations fail; the context runs each case separately */
static NetBuffer *nbNew(size_t length, size_t header, size_t *offset)
{
   if(nbFail) return NULL;
   Frama_C_make_unknown((char *) nbMem, sizeof(nbMem)); nbLen = length; nbOff = header; nbObj.b.chunkCount = 1; nbObj.b.maxChunkCount = 2; *offset = header; return &nbObj.b;
}
void *netBufferAt(const NetBuffer *buffer, size_t offset, size_t length)
{
   if(offset + length > nbOff + nbLen) return NULL;
   return nbMem + sizeof(nbMem) - (nbOff + nbLen) + offset;
}
size_t netBufferGetLength(const NetBuffer *buffer) { return nbOff + nbLen; }
error_t netBufferSetLength(NetBuffer *buffer, size_t length) { return Frama_C_interval(0, 1) ? NO_ERROR : ERROR_OUT_OF_MEMORY; }
void netBufferFree(NetBuffer *buffer) { }
/*@ requires length > 0 ==> \valid_read((uint8_t *)src+(0..length-1)) && \initialized((uint8_t *)src+(0..length-1)); terminates \true; exits \false; assigns \result \from length; */
error_t netBufferAppend(NetBuffer *dest, const void *src, size_t length);
