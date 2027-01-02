/* Assumed contracts of the network-buffer services (core/net_mem.c, not in this batch). room = contiguous payload bytes. */
#include "core/net.h"
#include "core/net_mem.h"
/*@ ghost int nbRoom; ghost uint8_t *nbData; */
/*@ requires \valid(buffer); terminates \true; exits \false; allocates \nothing; assigns \nothing; */
void netBufferFree(NetBuffer *buffer);
/*@ requires \valid(buffer); terminates \true; exits \false; assigns \result, *buffer \from indirect:length, *buffer; */
error_t netBufferSetLength(NetBuffer *buffer, size_t length);
/*@ requires \valid(dest); requires length > 0 ==> \valid_read((uint8_t *)src+(0..length-1)) && \initialized((uint8_t *)src+(0..length-1));
    terminates \true; exits \false; assigns *dest \from *dest, indirect:length; assigns \result \from indirect:length, indirect:*dest; */
error_t netBufferAppend(NetBuffer *dest, const void *src, size_t length);
