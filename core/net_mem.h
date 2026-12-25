/**
 * @file net_mem.h
 * @brief Memory management
 *
 * @section License
 *
 * SPDX-License-Identifier: GPL-2.0-or-later
 *
 * Copyright (C) 2010-2026 Oryx Embedded SARL. All rights reserved.
 *
 * This file is part of CycloneTCP Open.
 *
 * This program is free software; you can redistribute it and/or
 * modify it under the terms of the GNU General Public License
 * as published by the Free Software Foundation; either version 2
 * of the License, or (at your option) any later version.
 *
 * This program is distributed in the hope that it will be useful,
 * but WITHOUT ANY WARRANTY; without even the implied warranty of
 * MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
 * GNU General Public License for more details.
 *
 * You should have received a copy of the GNU General Public License
 * along with this program; if not, write to the Free Software Foundation,
 * Inc., 51 Franklin Street, Fifth Floor, Boston, MA  02110-1301, USA.
 *
 * @author Oryx Embedded SARL (www.oryx-embedded.com)
 * @version 2.6.8
 **/

#ifndef _NET_MEM_H
#define _NET_MEM_H

//Dependencies
#include "net_config.h"
#include "os_port.h"
#include "error.h"

//Use fixed-size blocks allocation?
#ifndef NET_MEM_POOL_SUPPORT
   #define NET_MEM_POOL_SUPPORT DISABLED
#elif (NET_MEM_POOL_SUPPORT != ENABLED && NET_MEM_POOL_SUPPORT != DISABLED)
   #error NET_MEM_POOL_SUPPORT parameter is not valid
#endif

//Number of buffers available
#ifndef NET_MEM_POOL_BUFFER_COUNT
   #define NET_MEM_POOL_BUFFER_COUNT 32
#elif (NET_MEM_POOL_BUFFER_COUNT < 1)
   #error NET_MEM_POOL_BUFFER_COUNT parameter is not valid
#endif

//Size of the buffers
#ifndef NET_MEM_POOL_BUFFER_SIZE
   #define NET_MEM_POOL_BUFFER_SIZE 1536
#elif (NET_MEM_POOL_BUFFER_SIZE < 128 || (NET_MEM_POOL_BUFFER_SIZE % 8) != 0)
   #error NET_MEM_POOL_BUFFER_SIZE parameter is not valid
#endif

//Size of the header part of the buffer
#define CHUNKED_BUFFER_HEADER_SIZE (sizeof(NetBuffer) + MAX_CHUNK_COUNT * sizeof(ChunkDesc))

//Helper macro for defining a buffer
#define N(size) (((size) + NET_MEM_POOL_BUFFER_SIZE - 1) / NET_MEM_POOL_BUFFER_SIZE)

//C++ guard
#ifdef __cplusplus
extern "C" {
#endif


/**
 * @brief Structure describing a chunk of data
 **/

typedef struct
{
   void *address;
   uint16_t length;
   uint16_t size;
} ChunkDesc;


/*@
   //Descriptor metadata and payload properties are separate: a buffer may
   //describe read-only storage or storage whose contents are not initialized.
   //Keep validity and initialization in separate predicates so WP can use
   //the validity fact in obligations that do not track initialization.
   logic integer netBufferLengthSum{L}(ChunkDesc *chunks, integer count) =
      count <= 0 ? 0 : netBufferLengthSum(chunks,count-1) + chunks[count-1].length;

   predicate netBufferChunkMetadataReadable{L}(ChunkDesc *chunks, integer count) =
      0 <= count && \valid_read(chunks + (0 .. count-1));

   predicate netBufferChunkMetadataInitialized{L}(ChunkDesc *chunks, integer count) =
      //Allocators initialize the fields, not structure padding. No consumer
      //of this metadata predicate reads a descriptor's padding bytes.
      \forall integer k; 0 <= k < count ==>
         \initialized(&chunks[k].address) &&
         \initialized(&chunks[k].length) && \initialized(&chunks[k].size);

   predicate netBufferChunksReadable{L}(ChunkDesc *chunks, integer count) =
      \forall integer k; 0 <= k < count ==>
         \valid_read((uint8_t *)chunks[k].address + (0 .. chunks[k].length-1));

   predicate netBufferChunksWritable{L}(ChunkDesc *chunks, integer count) =
      \forall integer k; 0 <= k < count ==>
         \valid((uint8_t *)chunks[k].address + (0 .. chunks[k].length-1));

   predicate netBufferChunksInitialized{L}(ChunkDesc *chunks, integer count) =
      \forall integer k; 0 <= k < count ==>
         \initialized((uint8_t *)chunks[k].address + (0 .. chunks[k].length-1));

   //A ranged consumer reads only the intersection of its request and a chunk.
   //Reserved transmit headers and bytes after the slice may be unwritten.
   //This nonrecursive definition is also directly evaluable by Eva.
   predicate netBufferChunkRangeInitialized{L}(ChunkDesc *chunk,
      integer offset, integer length) =
      length <= 0 || offset >= chunk->length ||
      \initialized((uint8_t *)chunk->address +
         (offset .. (offset + length < chunk->length ?
            offset + length : chunk->length) - 1));

   //An explicit two-chunk case permits Eva to evaluate concatenated packets.
   //The exact two-descriptor expansion lets Eva check header/payload buffers.
   predicate netBufferTwoChunkRangeInitialized{L}(ChunkDesc *chunks,
      integer offset, integer length) =
      length <= 0 ||
      (offset >= chunks[0].length ?
         netBufferChunkRangeInitialized(chunks+1, offset-chunks[0].length, length) :
         (netBufferChunkRangeInitialized(chunks, offset, length) &&
          netBufferChunkRangeInitialized(chunks+1, 0,
             length-(chunks[0].length-offset))));

   //Count decreases at each recursive step. A request past the descriptors
   //needs no extra storage: the checksum loop stops at chunkCount.
   predicate netBufferRangeInitializedTail{L}(ChunkDesc *chunks, integer count,
      integer offset, integer length) =
      count <= 0 || length <= 0 ||
      (count == 1 ? netBufferChunkRangeInitialized(chunks, offset, length) :
       (offset >= chunks[0].length ?
          netBufferRangeInitializedTail(chunks + 1, count - 1,
             offset - chunks[0].length, length) :
          (netBufferChunkRangeInitialized(chunks, offset, length) &&
           netBufferRangeInitializedTail(chunks + 1, count - 1, 0,
              length - (chunks[0].length - offset)))));

   predicate netBufferContainsRange{L}(ChunkDesc *chunks, integer count,
      void *pointer, integer length) =
      \exists integer k, j; 0 <= k < count && 0 <= j &&
         j + length <= chunks[k].length &&
         (uint8_t *)pointer == (uint8_t *)chunks[k].address + j;
*/


/**
 * @brief Structure describing a buffer that spans multiple chunks
 **/

typedef struct
{
   uint_t chunkCount;
   uint_t maxChunkCount;
   ChunkDesc chunk[];
} NetBuffer;


typedef struct
{
   uint_t chunkCount;
   uint_t maxChunkCount;
   ChunkDesc chunk[1];
} NetBuffer1;


//Memory management functions
error_t memPoolInit(void);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void *memPoolAlloc(size_t size);
/*@
#if defined(_OS_PORT_NONE_H) && NET_MEM_POOL_SUPPORT == DISABLED
   //The included no-RTOS osFreeMem implementation delegates to libc free.
   requires p == \null || \freeable(p);
   terminates \true;
   exits \false;
   assigns __fc_heap_status \from __fc_heap_status, indirect:p;
#else
   terminates \false;
   exits \true;
   //Pool and RTOS effects remain to be reviewed in their configurations.
#endif
*/
void memPoolFree(void *p);
void memPoolGetStats(uint_t *currentUsage, uint_t *maxUsage, uint_t *size);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
NetBuffer *netBufferAlloc(size_t length);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void netBufferFree(NetBuffer *buffer);

/*@
   requires \valid_read(&buffer->chunkCount);
   requires \initialized(&buffer->chunkCount);
   requires \valid_read(buffer->chunk + (0 .. buffer->chunkCount-1));
   requires \forall integer k; 0 <= k < buffer->chunkCount ==> \initialized(&buffer->chunk[k].length);
   terminates \true;
   exits \false;
   assigns \result \from buffer->chunkCount,buffer->chunk[0 .. buffer->chunkCount-1].length,
      indirect:buffer,indirect:buffer->chunkCount;
   ensures \result == netBufferLengthSum(&buffer->chunk[0],buffer->chunkCount);
   ensures 0 <= \result <= 65535 * (integer)buffer->chunkCount;
*/
size_t netBufferGetLength(const NetBuffer *buffer);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t netBufferSetLength(NetBuffer *buffer, size_t length);

/*@
   requires \valid_read(&buffer->chunkCount);
   requires \initialized(&buffer->chunkCount);
   requires netBufferChunkMetadataReadable(&buffer->chunk[0], buffer->chunkCount);
   requires netBufferChunkMetadataInitialized(&buffer->chunk[0], buffer->chunkCount);
   requires offset <= SIZE_MAX-length;
   requires netBufferChunksReadable(&buffer->chunk[0], buffer->chunkCount);
   terminates \true;
   exits \false;
   assigns \result \from buffer->chunkCount,
      buffer->chunk[0 .. buffer->chunkCount - 1].length,
      buffer->chunk[0 .. buffer->chunkCount - 1].address,
      offset, length, indirect:buffer;
   ensures \result != \null ==> \valid_read((uint8_t *)\result + (0 .. length-1));
   ensures netBufferChunksWritable(&buffer->chunk[0], buffer->chunkCount) ==>
    (\result == \null || \valid((uint8_t *)\result + (0 .. length-1)));
   ensures netBufferChunksInitialized(&buffer->chunk[0], buffer->chunkCount) ==>
    (\result == \null || \initialized((uint8_t *)\result + (0 .. length-1)));
   ensures \result == \null ||
      netBufferContainsRange(&buffer->chunk[0], buffer->chunkCount, \result, length);
   ensures empty: buffer->chunkCount==0 ==> \result==\null;
   ensures first_chunk: buffer->chunkCount>0 && \old(offset)<buffer->chunk[0].length ==>
      (uint8_t *)\result==(\old(offset)+length<=buffer->chunk[0].length ? (uint8_t *)buffer->chunk[0].address+\old(offset) : (uint8_t *)\null);
*/
void *netBufferAt(const NetBuffer *buffer, size_t offset, size_t length);

/*@
   requires \valid(dest);
   requires \valid_read(src);
   requires \initialized(&dest->chunkCount) &&
      \initialized(&dest->maxChunkCount) && \initialized(&src->chunkCount);
   requires dest->chunkCount <= dest->maxChunkCount;
   requires \valid(dest->chunk + (0 .. dest->maxChunkCount-1));
   requires \valid_read(src->chunk + (0 .. src->chunkCount-1));
   requires \forall integer k; 0 <= k < src->chunkCount ==>
      \initialized(&src->chunk[k].address) &&
      \initialized(&src->chunk[k].length);
   //Only descriptor fields are read; payload bytes may be unwritten.
   requires netBufferChunksReadable(&src->chunk[0],src->chunkCount);
   //Empty chunks may carry null or a live object/one-past pointer.
   requires \forall integer k; 0 <= k < src->chunkCount ==>
      (src->chunk[k].address == \null ||
         \object_pointer((uint8_t *)src->chunk[k].address));
   requires src == dest ||
      \separated(dest, dest->chunk + (0 .. dest->maxChunkCount-1),
         src, src->chunk + (0 .. src->chunkCount-1));
   terminates \true;
   exits \false;
   assigns dest->chunkCount,
      dest->chunk[dest->chunkCount .. dest->maxChunkCount-1];
   ensures \old(dest->chunkCount) <= dest->chunkCount <=
      \old(dest->maxChunkCount);
   ensures dest->maxChunkCount == \old(dest->maxChunkCount);
   ensures \result == NO_ERROR || \result == ERROR_FAILURE ||
      \result == ERROR_INVALID_PARAMETER;
   ensures \result == ERROR_INVALID_PARAMETER ==>
      dest->chunkCount == \old(dest->chunkCount);
   ensures \forall integer k;
      \old(dest->chunkCount) <= k < dest->chunkCount ==>
      \initialized(&dest->chunk[k].address) &&
      \initialized(&dest->chunk[k].length) &&
      \initialized(&dest->chunk[k].size) && dest->chunk[k].size == 0;
*/
error_t netBufferConcat(NetBuffer *dest,
   const NetBuffer *src, size_t srcOffset, size_t length);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \false;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t netBufferCopy(NetBuffer *dest, size_t destOffset,
   const NetBuffer *src, size_t srcOffset, size_t length);

/*@
   requires \valid_read(&dest->chunkCount);
   requires \valid_read(&dest->maxChunkCount);
   requires \initialized(&dest->chunkCount);
   requires \initialized(&dest->maxChunkCount);
   requires dest->chunkCount < dest->maxChunkCount ==> \valid(&dest->chunkCount);
   requires dest->chunkCount < dest->maxChunkCount ==> \valid(&dest->chunk[dest->chunkCount].address) && \valid(&dest->chunk[dest->chunkCount].length) && \valid(&dest->chunk[dest->chunkCount].size);
   terminates \true;
   exits \false;
   behavior full:
      assumes dest->chunkCount >= dest->maxChunkCount;
      assigns \result \from indirect:dest,indirect:dest->chunkCount,indirect:dest->maxChunkCount;
      ensures \result == ERROR_FAILURE;
   behavior append:
      assumes dest->chunkCount < dest->maxChunkCount;
      assigns dest->chunk[dest->chunkCount].address \from src,indirect:dest,indirect:dest->chunkCount,indirect:dest->maxChunkCount;
      assigns dest->chunk[dest->chunkCount].length \from length,indirect:dest,indirect:dest->chunkCount,indirect:dest->maxChunkCount;
      assigns dest->chunk[dest->chunkCount].size \from indirect:dest,indirect:dest->chunkCount,indirect:dest->maxChunkCount;
      assigns dest->chunkCount \from dest->chunkCount,indirect:dest,indirect:dest->chunkCount,indirect:dest->maxChunkCount;
      assigns \result \from indirect:dest,indirect:dest->chunkCount,indirect:dest->maxChunkCount;
      ensures \result == NO_ERROR;
      ensures dest->chunkCount == \old(dest->chunkCount) + 1;
      ensures dest->chunk[\old(dest->chunkCount)].address == src;
      ensures dest->chunk[\old(dest->chunkCount)].length == (uint16_t)length;
      ensures dest->chunk[\old(dest->chunkCount)].size == 0;
      ensures \initialized(&dest->chunk[\old(dest->chunkCount)].address);
      ensures \initialized(&dest->chunk[\old(dest->chunkCount)].length);
      ensures \initialized(&dest->chunk[\old(dest->chunkCount)].size);
   complete behaviors;
   disjoint behaviors;
*/
error_t netBufferAppend(NetBuffer *dest, const void *src, size_t length);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \false;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
size_t netBufferWrite(NetBuffer *dest,
   size_t destOffset, const void *src, size_t length);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \false;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
size_t netBufferRead(void *dest, const NetBuffer *src,
   size_t srcOffset, size_t length);

//C++ guard
#ifdef __cplusplus
}
#endif

#endif
