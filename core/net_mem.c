/**
 * @file net_mem.c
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

//Switch to the appropriate trace level
#define TRACE_LEVEL MEM_TRACE_LEVEL

//Dependencies
#include "core/net.h"
#include "core/net_mem.h"
#include "debug.h"

//Maximum number of chunks for dynamically allocated buffers
#if (IPV4_SUPPORT == ENABLED && IPV6_SUPPORT == ENABLED)
   #define MAX_CHUNK_COUNT (N(MAX(IPV4_MAX_FRAG_DATAGRAM_SIZE, IPV6_MAX_FRAG_DATAGRAM_SIZE)) + 3)
#elif (IPV4_SUPPORT == ENABLED)
   #define MAX_CHUNK_COUNT (N(IPV4_MAX_FRAG_DATAGRAM_SIZE) + 3)
#elif (IPV6_SUPPORT == ENABLED)
   #define MAX_CHUNK_COUNT (N(IPV6_MAX_FRAG_DATAGRAM_SIZE) + 3)
#endif

//Use fixed-size blocks allocation?
#if (NET_MEM_POOL_SUPPORT == ENABLED)

//Mutex preventing simultaneous access to the memory pool
static OsMutex memPoolMutex;
//Memory pool
static uint32_t memPool[NET_MEM_POOL_BUFFER_COUNT][NET_MEM_POOL_BUFFER_SIZE / 4];
//Allocation table
static bool_t memPoolAllocTable[NET_MEM_POOL_BUFFER_COUNT];
//Number of buffers currently allocated
uint_t memPoolCurrentUsage;
//Maximum number of buffers that have been allocated so far
uint_t memPoolMaxUsage;

#endif


/**
 * @brief Memory pool initialization
 * @return Error code
 **/

/*@
   requires NET_MEM_POOL_SUPPORT == DISABLED;
   assigns \nothing;
   ensures \result == NO_ERROR;
*/
error_t memPoolInit(void)
{
//Use fixed-size blocks allocation?
#if (NET_MEM_POOL_SUPPORT == ENABLED)
   //Create a mutex to prevent simultaneous access to the memory pool
   if(!osCreateMutex(&memPoolMutex))
   {
      //Failed to create mutex
      return ERROR_OUT_OF_RESOURCES;
   }

   //Clear allocation table
   osMemset(memPoolAllocTable, 0, sizeof(memPoolAllocTable));

   //Clear statistics
   memPoolCurrentUsage = 0;
   memPoolMaxUsage = 0;
#endif

   //Successful initialization
   return NO_ERROR;
}


/**
 * @brief Allocate a memory block
 * @param[in] size Bytes to allocate
 * @return Pointer to the allocated space or NULL if there is insufficient memory available
 **/

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
#if defined(_OS_PORT_NONE_H) && NET_MEM_POOL_SUPPORT == DISABLED && MEM_TRACE_LEVEL < TRACE_LEVEL_DEBUG
   assigns __fc_heap_status, __fc_errno, \result
      \from size, __fc_heap_status, __fc_errno;
#else
   // Pool/RTOS/tracing implementations have additional persistent effects.
#endif
*/
void *memPoolAlloc(size_t size)
{
#if (NET_MEM_POOL_SUPPORT == ENABLED)
   uint_t i;
#endif

   //Pointer to the allocated memory block
   void *p = NULL;

   //Debug message
   TRACE_DEBUG("Allocating %" PRIuSIZE " bytes...\r\n", size);

//Use fixed-size blocks allocation?
#if (NET_MEM_POOL_SUPPORT == ENABLED)
   //Acquire exclusive access to the memory pool
   osAcquireMutex(&memPoolMutex);

   //Enforce block size
   if(size <= NET_MEM_POOL_BUFFER_SIZE)
   {
      //Loop through allocation table
      for(i = 0; i < NET_MEM_POOL_BUFFER_COUNT; i++)
      {
         //Check whether the current block is free
         if(!memPoolAllocTable[i])
         {
            //Mark the current entry as used
            memPoolAllocTable[i] = TRUE;
            //Point to the corresponding memory block
            p = memPool[i];

            //Update statistics
            memPoolCurrentUsage++;
            //Maximum number of buffers that have been allocated so far
            memPoolMaxUsage = MAX(memPoolCurrentUsage, memPoolMaxUsage);

            //Exit immediately
            break;
         }
      }
   }

   //Release exclusive access to the memory pool
   osReleaseMutex(&memPoolMutex);
#else
   //Allocate a memory block
   p = osAllocMem(size);
#endif

   //Failed to allocate memory?
   if(!p)
   {
      //Debug message
      TRACE_WARNING("Memory allocation failed!\r\n");
   }

   //Return a pointer to the allocated memory block
   return p;
}


/**
 * @brief Release a memory block
 * @param[in] p Previously allocated memory block to be freed
 **/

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
void memPoolFree(void *p)
{
//Use fixed-size blocks allocation?
#if (NET_MEM_POOL_SUPPORT == ENABLED)
   uint_t i;

   //Acquire exclusive access to the memory pool
   osAcquireMutex(&memPoolMutex);

   //Loop through allocation table
   for(i = 0; i < NET_MEM_POOL_BUFFER_COUNT; i++)
   {
      if(memPool[i] == p)
      {
         //Mark the current block as free
         memPoolAllocTable[i] = FALSE;

         //Update statistics
         memPoolCurrentUsage--;

         //Exit immediately
         break;
      }
   }

   //Release exclusive access to the memory pool
   osReleaseMutex(&memPoolMutex);
#else
   //Release memory block
   osFreeMem(p);
#endif
}


/**
 * @brief Get memory pool usage
 * @param[out] currentUsage Number of buffers currently allocated
 * @param[out] maxUsage Maximum number of buffers that have been allocated so far
 * @param[out] size Total number of buffers in the memory pool
 **/

/*@
   requires NET_MEM_POOL_SUPPORT == DISABLED;
   requires currentUsage == \null || \valid(currentUsage);
   requires maxUsage == \null || \valid(maxUsage);
   requires size == \null || \valid(size);
   assigns *currentUsage, *maxUsage, *size;
*/
void memPoolGetStats(uint_t *currentUsage, uint_t *maxUsage, uint_t *size)
{
//Use fixed-size blocks allocation?
#if (NET_MEM_POOL_SUPPORT == ENABLED)
   //Number of buffers currently allocated
   if(currentUsage != NULL)
   {
      *currentUsage = memPoolCurrentUsage;
   }

   //Maximum number of buffers that have been allocated so far
   if(maxUsage != NULL)
   {
      *maxUsage = memPoolMaxUsage;
   }

   //Total number of buffers in the memory pool
   if(size != NULL)
   {
      *size = NET_MEM_POOL_BUFFER_COUNT;
   }
#else
   //Memory pool is not used...
   if(currentUsage != NULL)
   {
      *currentUsage = 0;
   }

   if(maxUsage != NULL)
   {
      *maxUsage = 0;
   }

   if(size != NULL)
   {
      *size = 0;
   }
#endif
}


/**
 * @brief Allocate a multi-part buffer
 * @param[in] length Desired length
 * @return Pointer to the allocated buffer or NULL if there is
 *   insufficient memory available
 **/

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
NetBuffer *netBufferAlloc(size_t length)
{
   error_t error;
   NetBuffer *buffer;

   //Allocate memory to hold the multi-part buffer
   buffer = memPoolAlloc(NET_MEM_POOL_BUFFER_SIZE);
   //Failed to allocate memory?
   if(buffer == NULL)
   {
      return NULL;
   }

   //The multi-part buffer consists of a single chunk
   buffer->chunkCount = 1;
   buffer->maxChunkCount = MAX_CHUNK_COUNT;
   buffer->chunk[0].address = (uint8_t *) buffer + CHUNKED_BUFFER_HEADER_SIZE;
   buffer->chunk[0].length = NET_MEM_POOL_BUFFER_SIZE - CHUNKED_BUFFER_HEADER_SIZE;
   buffer->chunk[0].size = 0;

   //Adjust the length of the buffer
   error = netBufferSetLength(buffer, length);
   //Any error to report?
   if(error)
   {
      //Clean up side effects
      netBufferFree(buffer);
      //Report an failure
      return NULL;
   }

   //Successful memory allocation
   return buffer;
}


/**
 * @brief Dispose a multi-part buffer
 * @param[in] buffer Pointer to the multi-part buffer to be released
 **/

/*@
#if defined(_OS_PORT_NONE_H) && NET_MEM_POOL_SUPPORT == DISABLED && MEM_TRACE_LEVEL < TRACE_LEVEL_DEBUG
   requires \valid(buffer);
   requires \initialized(&buffer->chunkCount) && \initialized(&buffer->maxChunkCount);
   requires buffer->chunkCount <= buffer->maxChunkCount;
   requires \valid(buffer->chunk + (0 .. buffer->maxChunkCount-1));
#endif
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
#if defined(_OS_PORT_NONE_H) && NET_MEM_POOL_SUPPORT == DISABLED && MEM_TRACE_LEVEL < TRACE_LEVEL_DEBUG
   assigns buffer->chunkCount, buffer->chunk[0 .. buffer->chunkCount-1],
      __fc_heap_status
      \from buffer->chunkCount, buffer->chunk[0 .. buffer->chunkCount-1],
      __fc_heap_status, indirect:buffer;
#else
   // Pool/RTOS/tracing implementations have additional persistent effects.
#endif
*/
void netBufferFree(NetBuffer *buffer)
{
   //Properly dispose data chunks
   netBufferSetLength(buffer, 0);
   //Release multi-part buffer
   memPoolFree(buffer);
}


/**
 * @brief Get the actual length of a multi-part buffer
 * @param[in] buffer Pointer to a multi-part buffer
 * @return Actual length in bytes
 **/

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
size_t netBufferGetLength(const NetBuffer *buffer)
{
   uint_t i;

   //Total length
   size_t length = 0;

   //Loop through data chunks
   /*@
      loop invariant bounds: 0 <= i <= buffer->chunkCount;
      loop invariant exact_sum: length == netBufferLengthSum(&buffer->chunk[0],i);
      loop invariant sum_bound: 0 <= length <= 65535 * (integer)i;
      loop invariant initialized: \initialized(&i) && \initialized(&length);
      loop assigns i, length;
      loop variant buffer->chunkCount - i;
   */
   for(i = 0; i < buffer->chunkCount; i++)
   {
      length += buffer->chunk[i].length;
   }

   //Return total length
   return length;
}


/**
 * @brief Adjust the length of a multi-part buffer
 * @param[in] buffer Pointer to the multi-part buffer whose length is to be changed
 * @param[in] length Desired length
 * @return Error code
 **/

/*@
#if defined(_OS_PORT_NONE_H) && NET_MEM_POOL_SUPPORT == DISABLED && MEM_TRACE_LEVEL < TRACE_LEVEL_DEBUG
   requires \valid(buffer);
   requires \initialized(&buffer->chunkCount) && \initialized(&buffer->maxChunkCount);
   requires buffer->chunkCount <= buffer->maxChunkCount;
   requires \valid(buffer->chunk + (0 .. buffer->maxChunkCount-1));
#endif
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
#if defined(_OS_PORT_NONE_H) && NET_MEM_POOL_SUPPORT == DISABLED && MEM_TRACE_LEVEL < TRACE_LEVEL_DEBUG
   assigns buffer->chunkCount,
      buffer->chunk[0 .. (length == 0 ? buffer->chunkCount : buffer->maxChunkCount)-1],
      __fc_heap_status, (&__fc_errno)[0 .. (length == 0 ? -1 : 0)], \result
      \from buffer->chunkCount, buffer->maxChunkCount,
      buffer->chunk[0 .. buffer->maxChunkCount-1], length,
      __fc_heap_status, __fc_errno, indirect:buffer;
#else
   // Pool/RTOS/tracing implementations have additional persistent effects.
#endif
*/
error_t netBufferSetLength(NetBuffer *buffer, size_t length)
{
   uint_t i;
   uint_t chunkCount;
   ChunkDesc *chunk;

   //Get the actual number of chunks
   chunkCount = buffer->chunkCount;

   //Loop through data chunks
   /*@
      loop invariant 0 <= i <= chunkCount;
#if defined(_OS_PORT_NONE_H) && NET_MEM_POOL_SUPPORT == DISABLED && MEM_TRACE_LEVEL < TRACE_LEVEL_DEBUG
      loop assigns i, length, chunk,
         buffer->chunk[0 .. chunkCount-1].length;
#endif
      loop variant chunkCount - i;
   */
   for(i = 0; i < chunkCount && length > 0; i++)
   {
      //Point to the chunk descriptor;
      chunk = &buffer->chunk[i];

      //Adjust the length of the current chunk when possible
      if(length <= chunk->length)
      {
         chunk->length = length;
      }
      else if(chunk->size > 0 && i == (chunkCount - 1))
      {
         chunk->length = MIN(length, chunk->size);
      }

      //Prepare to process next chunk
      length -= chunk->length;
   }

   //The size of the buffer should be decreased?
   if(!length)
   {
      //Adjust the number of chunks
      buffer->chunkCount = i;

      //Delete unnecessary data chunks
      /*@
         loop invariant 0 <= i <= chunkCount;
#if defined(_OS_PORT_NONE_H) && NET_MEM_POOL_SUPPORT == DISABLED && MEM_TRACE_LEVEL < TRACE_LEVEL_DEBUG
         loop assigns i, chunk, buffer->chunk[0 .. chunkCount-1],
            __fc_heap_status;
#endif
         loop variant chunkCount - i;
      */
      while(i < chunkCount)
      {
         //Point to the chunk descriptor;
         chunk = &buffer->chunk[i];

         //Release previously allocated memory
         if(chunk->size > 0)
         {
            memPoolFree(chunk->address);
         }

         //Mark the current chunk as free
         chunk->address = NULL;
         chunk->length = 0;
         chunk->size = 0;

         //Next chunk
         i++;
      }
   }
   //The size of the buffer should be increased?
   else
   {
      //Add as many chunks as necessary
      /*@
         loop invariant 0 <= i <= buffer->maxChunkCount;
#if defined(_OS_PORT_NONE_H) && NET_MEM_POOL_SUPPORT == DISABLED && MEM_TRACE_LEVEL < TRACE_LEVEL_DEBUG
         loop assigns i, length, chunk, buffer->chunkCount,
            buffer->chunk[0 .. \at(buffer->maxChunkCount, Pre)-1],
            __fc_heap_status, __fc_errno;
#endif
         loop variant buffer->maxChunkCount - i;
      */
      while(i < buffer->maxChunkCount && length > 0)
      {
         //Point to the chunk descriptor;
         chunk = &buffer->chunk[i];

         //Allocate memory to hold a new chunk
         chunk->address = memPoolAlloc(NET_MEM_POOL_BUFFER_SIZE);
         //Failed to allocate memory?
         if(!chunk->address)
         {
            return ERROR_OUT_OF_MEMORY;
         }

         //Allocated memory
         chunk->size = NET_MEM_POOL_BUFFER_SIZE;
         //Actual length of the data chunk
         chunk->length = MIN(length, NET_MEM_POOL_BUFFER_SIZE);

         //Prepare to process next chunk
         length -= chunk->length;
         buffer->chunkCount++;
         i++;
      }
   }

   //Return status code
   return (length > 0) ? ERROR_OUT_OF_RESOURCES : NO_ERROR;
}


/**
 * @brief Returns a pointer to a data segment
 * @param[in] buffer Pointer to a multi-part buffer
 * @param[in] offset Offset from the beginning of the buffer
 * @param[in] length Length of the data segment
 * @return Pointer the data segment
 **/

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
void *netBufferAt(const NetBuffer *buffer, size_t offset, size_t length)
{
   uint_t i;
   void *data;

   //Initialize pointer
   data = NULL;

   //Loop through data chunks
   /*@
      loop invariant 0 <= i <= buffer->chunkCount;
      loop invariant offset <= \at(offset,Pre);
      loop invariant data == \null;
      loop assigns i, offset, data;
      loop variant buffer->chunkCount-i;
   */
   for(i = 0; i < buffer->chunkCount; i++)
   {
      //Does the data segment reside in the current chunk?
      if(offset < buffer->chunk[i].length)
      {
         //Check whether the whole data segment fits the current chunk
         if((offset + length) <= buffer->chunk[i].length)
         {
            data = (uint8_t *) buffer->chunk[i].address + offset;
            /*@ assert returned_chunk_range:
               netBufferContainsRange(&buffer->chunk[0], buffer->chunkCount, data, length);
            */
         }

         //Exit immediately
         break;
      }

      //Jump to the next chunk
      offset -= buffer->chunk[i].length;
   }

   //Return a pointer to the data segment
   return data;
}


/**
 * @brief Concatenate two multi-part buffers
 * @param[out] dest Pointer to the destination buffer
 * @param[in] src Pointer to the source buffer
 * @param[in] srcOffset Read offset
 * @param[in] length Number of bytes to read from the source buffer
 * @return Error code
 **/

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
   const NetBuffer *src, size_t srcOffset, size_t length)
{
   uint_t i;
   uint_t j;

   //Skip the beginning of the source data
   /*@
      loop invariant 0 <= j <= src->chunkCount;
      loop invariant srcOffset <= \at(srcOffset,Pre);
      loop assigns j, srcOffset;
      loop variant src->chunkCount-j;
   */
   for(j = 0; j < src->chunkCount; j++)
   {
      //The data at the specified offset resides in the current chunk?
      if(srcOffset < src->chunk[j].length)
      {
         break;
      }

      //Jump to the next chunk
      srcOffset -= src->chunk[j].length;
   }

   //Invalid offset?
   if(j >= src->chunkCount)
   {
      return ERROR_INVALID_PARAMETER;
   }

   /*@ assert offset_in_chunk: srcOffset < src->chunk[j].length; */

   //Position to the end of the destination data
   i = dest->chunkCount;

   //Copy data blocks
   /*@
      loop invariant \at(dest->chunkCount,Pre) <= i <= dest->maxChunkCount;
      loop invariant dest->chunkCount == i;
      loop invariant \initialized(&dest->chunkCount) &&
         \initialized(&dest->maxChunkCount) && \initialized(&src->chunkCount);
      loop invariant dest->maxChunkCount == \at(dest->maxChunkCount,Pre);
      loop invariant 0 <= j <= src->chunkCount;
      loop invariant src == dest ==> j < i;
      loop invariant src != dest ==> src->chunkCount == \at(src->chunkCount,Pre);
      loop invariant srcOffset <= \at(srcOffset,Pre);
      loop invariant length <= \at(length,Pre);
      loop invariant j < src->chunkCount ==> srcOffset <= src->chunk[j].length;
      loop invariant \valid_read(src->chunk + (0 .. src->chunkCount-1));
      loop invariant netBufferChunksReadable(&src->chunk[0],src->chunkCount);
      loop invariant \forall integer k; 0 <= k < src->chunkCount ==>
         (src->chunk[k].address == \null ||
         \object_pointer((uint8_t *)src->chunk[k].address));
      loop invariant \forall integer k; 0 <= k < src->chunkCount ==>
         \initialized(&src->chunk[k].address) &&
         \initialized(&src->chunk[k].length);
      loop invariant \forall integer k;
         \at(dest->chunkCount,Pre) <= k < i ==>
         \initialized(&dest->chunk[k].address) &&
         \initialized(&dest->chunk[k].length) &&
         \initialized(&dest->chunk[k].size) && dest->chunk[k].size == 0;
      loop assigns i, j, srcOffset, length, dest->chunkCount,
         dest->chunk[\at(dest->chunkCount,Pre) .. \at(dest->maxChunkCount,Pre)-1];
      loop variant dest->maxChunkCount-i;
   */
   while(length > 0 && i < dest->maxChunkCount && j < src->chunkCount)
   {
      /*@ assert descriptors_separated:
         \separated(dest->chunk+i,src->chunk+j);
      */
      /*@ assert all_source_descriptors_separated:
         \forall integer k; 0 <= k < src->chunkCount ==>
            \separated(dest->chunk+i,src->chunk+k);
      */
      /*@ assert headers_separated:
         \separated(dest,dest->chunk+i) &&
         \separated(src,dest->chunk+i);
      */
      /*@ assert source_pointer:
         (src->chunk[j].address == \null ||
         \object_pointer((uint8_t *)src->chunk[j].address));
      */
      //Copy current block
      dest->chunk[i].address = (uint8_t *) src->chunk[j].address + srcOffset;
      /*@ assert source_length_unchanged:
         src->chunk[j].length == \at(src->chunk[j].length,LoopCurrent);
      */
      dest->chunk[i].length = src->chunk[j].length - srcOffset;
      dest->chunk[i].size = 0;

      /*@ assert full_copied_length:
         dest->chunk[i].length == \at(src->chunk[j].length,LoopCurrent)-srcOffset;
      */
      /*@ assert headers_before_limit:
         dest->chunkCount == i &&
         dest->maxChunkCount == \at(dest->maxChunkCount,Pre) &&
         src->chunkCount == \at(src->chunkCount,LoopCurrent);
      */
      /*@ assert headers_initialized_before_limit:
         \initialized(&dest->chunkCount) &&
         \initialized(&dest->maxChunkCount) && \initialized(&src->chunkCount);
      */
      //Limit the number of bytes to copy
      if(length < dest->chunk[i].length)
      {
         dest->chunk[i].length = length;
      }

      /*@ assert source_descriptors_unchanged:
         \forall integer k; 0 <= k < \at(src->chunkCount,LoopCurrent) ==>
            src->chunk[k].address == \at(src->chunk[k].address,LoopCurrent) &&
            src->chunk[k].length == \at(src->chunk[k].length,LoopCurrent);
      */
      /*@ assert source_descriptors_initialized:
         \forall integer k; 0 <= k < \at(src->chunkCount,LoopCurrent) ==>
            \initialized(&src->chunk[k].address) &&
            \initialized(&src->chunk[k].length);
      */
      /*@ assert new_descriptor:
         \initialized(&dest->chunk[i].address) &&
         \initialized(&dest->chunk[i].length) &&
         \initialized(&dest->chunk[i].size) && dest->chunk[i].size == 0 &&
         (dest->chunk[i].address == \null || \object_pointer((uint8_t *)dest->chunk[i].address)) &&
         \valid_read((uint8_t *)dest->chunk[i].address + (0 .. dest->chunk[i].length-1));
      */
      /*@ assert headers_unchanged:
         dest->chunkCount == i &&
         dest->maxChunkCount == \at(dest->maxChunkCount,Pre) &&
         src->chunkCount == \at(src->chunkCount,LoopCurrent);
      */
      /*@ assert copied_length:
         dest->chunk[i].length <= length &&
         dest->chunk[i].length <= \at(src->chunk[j].length,LoopCurrent)-srcOffset;
      */
      //Decrement the number of remaining bytes
      length -= dest->chunk[i].length;
      //Increment the number of chunks
      dest->chunkCount++;

      //Adjust variables
      srcOffset = 0;
      i++;
      j++;
   }

   //Return status code
   return (length > 0) ? ERROR_FAILURE : NO_ERROR;
}


/**
 * @brief Copy data between multi-part buffers
 * @param[out] dest Pointer to the destination buffer
 * @param[in] destOffset Write offset
 * @param[in] src Pointer to the source buffer
 * @param[in] srcOffset Read offset
 * @param[in] length Number of bytes to be copied
 * @return Error code
 **/

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \false;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t netBufferCopy(NetBuffer *dest, size_t destOffset,
   const NetBuffer *src, size_t srcOffset, size_t length)
{
   uint_t i;
   uint_t j;
   uint_t n;
   uint8_t *p;
   uint8_t *q;

   //Skip the beginning of the source data
   for(i = 0; i < dest->chunkCount; i++)
   {
      //The data at the specified offset resides in the current chunk?
      if(destOffset < dest->chunk[i].length)
      {
         break;
      }

      //Jump to the next chunk
      destOffset -= dest->chunk[i].length;
   }

   //Invalid offset?
   if(i >= dest->chunkCount)
   {
      return ERROR_INVALID_PARAMETER;
   }

   //Skip the beginning of the source data
   for(j = 0; j < src->chunkCount; j++)
   {
      //The data at the specified offset resides in the current chunk?
      if(srcOffset < src->chunk[j].length)
      {
         break;
      }

      //Jump to the next chunk
      srcOffset -= src->chunk[j].length;
   }

   //Invalid offset?
   if(j >= src->chunkCount)
   {
      return ERROR_INVALID_PARAMETER;
   }

   while(length > 0 && i < dest->chunkCount && j < src->chunkCount)
   {
      //Point to the first data byte
      p = (uint8_t *) dest->chunk[i].address + destOffset;
      q = (uint8_t *) src->chunk[j].address + srcOffset;

      //Compute the number of bytes to copy
      n = MIN(length, dest->chunk[i].length - destOffset);
      n = MIN(n, src->chunk[j].length - srcOffset);

      //Copy data
      osMemcpy(p, q, n);

      destOffset += n;
      srcOffset += n;
      length -= n;

      if(destOffset >= dest->chunk[i].length)
      {
         destOffset = 0;
         i++;
      }

      if(srcOffset >= src->chunk[j].length)
      {
         srcOffset = 0;
         j++;
      }
   }

   //Return status code
   return (length > 0) ? ERROR_FAILURE : NO_ERROR;
}


/**
 * @brief Append data a multi-part buffer
 * @param[out] dest Pointer to a multi-part buffer
 * @param[in] src User buffer containing the data to be appended
 * @param[in] length Number of bytes in the user buffer
 * @return Error code
 **/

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
error_t netBufferAppend(NetBuffer *dest, const void *src, size_t length)
{
   uint_t i;

   //Make sure there is enough space to add an extra chunk
   if(dest->chunkCount >= dest->maxChunkCount)
   {
      return ERROR_FAILURE;
   }

   //Position to the end of the buffer
   i = dest->chunkCount;

   //Insert a new chunk at the end of the list
   dest->chunk[i].address = (void *) src;
   dest->chunk[i].length = length;
   dest->chunk[i].size = 0;

   //Increment the number of chunks
   dest->chunkCount++;

   //Successful processing
   return NO_ERROR;
}


/**
 * @brief Write data to a multi-part buffer
 * @param[out] dest Pointer to a multi-part buffer
 * @param[in] destOffset Offset from the beginning of the multi-part buffer
 * @param[in] src User buffer containing the data to be written
 * @param[in] length Number of bytes to copy
 * @return Actual number of bytes copied
 **/

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \false;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
size_t netBufferWrite(NetBuffer *dest,
   size_t destOffset, const void *src, size_t length)
{
   uint_t i;
   uint_t n;
   size_t totalLength;
   uint8_t *p;

   //Total number of bytes written
   totalLength = 0;

   //Loop through data chunks
   for(i = 0; i < dest->chunkCount && totalLength < length; i++)
   {
      //Is there any data to copy in the current chunk?
      if(destOffset < dest->chunk[i].length)
      {
         //Point to the first byte to be written
         p = (uint8_t *) dest->chunk[i].address + destOffset;
         //Compute the number of bytes to copy at a time
         n = MIN(length - totalLength, dest->chunk[i].length - destOffset);

         //Copy data
         osMemcpy(p, src, n);

         //Advance read pointer
         src = (uint8_t *) src + n;
         //Total number of bytes written
         totalLength += n;
         //Process the next block from the start
         destOffset = 0;
      }
      else
      {
         //Skip the current chunk
         destOffset -= dest->chunk[i].length;
      }
   }

   //Return the actual number of bytes written
   return totalLength;
}


/**
 * @brief Read data from a multi-part buffer
 * @param[out] dest Pointer to the buffer where to return the data
 * @param[in] src Pointer to a multi-part buffer
 * @param[in] srcOffset Offset from the beginning of the multi-part buffer
 * @param[in] length Number of bytes to copy
 * @return Actual number of bytes copied
 **/

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \false;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
size_t netBufferRead(void *dest, const NetBuffer *src,
   size_t srcOffset, size_t length)
{
   uint_t i;
   uint_t n;
   size_t totalLength;
   uint8_t *p;

   //Total number of bytes copied
   totalLength = 0;

   //Loop through data chunks
   for(i = 0; i < src->chunkCount && totalLength < length; i++)
   {
      //Is there any data to copy from the current chunk?
      if(srcOffset < src->chunk[i].length)
      {
         //Point to the first byte to be read
         p = (uint8_t *) src->chunk[i].address + srcOffset;
         //Compute the number of bytes to copy at a time
         n = MIN(length - totalLength, src->chunk[i].length - srcOffset);

         //Copy data
         osMemcpy(dest, p, n);

         //Advance write pointer
         dest = (uint8_t *) dest + n;
         //Total number of bytes copied
         totalLength += n;
         //Process the next block from the start
         srcOffset = 0;
      }
      else
      {
         //Skip the current chunk
         srcOffset -= src->chunk[i].length;
      }
   }

   //Return the actual number of bytes copied
   return totalLength;
}
