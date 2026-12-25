/**
 * @file arp_cache.c
 * @brief ARP cache management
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
 * @section Description
 *
 * Address Resolution Protocol is used to determine the hardware address of
 * a specific host when only its IPv4 address is known. Refer to RFC 826
 *
 * @author Oryx Embedded SARL (www.oryx-embedded.com)
 * @version 2.6.8
 **/

//Switch to the appropriate trace level
#define TRACE_LEVEL ARP_TRACE_LEVEL

//Dependencies
#include "core/net.h"
#include "ipv4/arp_cache.h"
#include "ipv4/ipv4_misc.h"
#include "debug.h"

//Check TCP/IP stack configuration
#if (IPV4_SUPPORT == ENABLED && ETH_SUPPORT == ENABLED)


/**
 * @brief Update ARP cache entry state
 * @param[in] entry Pointer to a ARP cache entry
 * @param[in] newState New state to switch to
 **/

#if defined(_OS_PORT_NONE_H) && !defined(ARP_CHANGE_STATE_HOOK)
/*@
   requires \valid(entry);
   requires \separated(entry, &systemTicks);
#if !defined(__linux__) && !defined(__FreeBSD__) && !defined(_WIN32)
   // The bare-metal no-RTOS clock reads systemTicks.
   assigns entry->timestamp \from systemTicks, indirect:entry;
#else
   // Host clock backends have external dependencies not modeled here.
   assigns entry->timestamp;
#endif
   assigns entry->state \from newState, indirect:entry;
*/
#endif
void arpChangeState(ArpCacheEntry *entry, ArpState newState)
{
#if defined(ARP_CHANGE_STATE_HOOK)
   ARP_CHANGE_STATE_HOOK(entry, newState);
#endif

   //Save current time
   entry->timestamp = osGetSystemTime();
   //Switch to the new state
   entry->state = newState;
}


/**
 * @brief Create a new entry in the ARP cache
 * @param[in] interface Underlying network interface
 * @return Pointer to the newly created entry
 **/

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
ArpCacheEntry *arpCreateEntry(NetInterface *interface)
{
   uint_t i;
   systime_t time;
   ArpCacheEntry *entry;
   ArpCacheEntry *oldestEntry;

   //Get current time
   time = osGetSystemTime();

   //Keep track of the oldest entry
   oldestEntry = NULL;

   //Loop through ARP cache entries
   for(i = 0; i < ARP_CACHE_SIZE; i++)
   {
      //Point to the current entry
      entry = &interface->arpCache[i];

      //Check the state of the ARP entry
      if(entry->state == ARP_STATE_NONE)
      {
         //Initialize ARP entry
         osMemset(entry, 0, sizeof(ArpCacheEntry));

         //Return a pointer to the ARP entry
         return entry;
      }
      else if(entry->state == ARP_STATE_PERMANENT)
      {
         //Static ARP entries are never updated
      }
      else
      {
         //Keep track of the oldest entry in the table
         if(oldestEntry == NULL)
         {
            oldestEntry = entry;
         }
         else if(entry->state == ARP_STATE_STALE &&
            oldestEntry->state != ARP_STATE_STALE)
         {
            oldestEntry = entry;
         }
         else if(entry->state != ARP_STATE_STALE &&
            oldestEntry->state == ARP_STATE_STALE)
         {
         }
         else if((time - entry->timestamp) > (time - oldestEntry->timestamp))
         {
            oldestEntry = entry;
         }
         else
         {
         }
      }
   }

   //Any entry available in the ARP cache?
   if(oldestEntry != NULL)
   {
      //Drop any pending packets
      arpFlushQueuedPackets(interface, oldestEntry);
      //The oldest entry is removed whenever the table runs out of space
      arpChangeState(oldestEntry, ARP_STATE_NONE);
      //Initialize ARP entry
      osMemset(oldestEntry, 0, sizeof(ArpCacheEntry));
   }

   //Return a pointer to the ARP entry
   return oldestEntry;
}


/**
 * @brief Search the ARP cache for a given IPv4 address
 * @param[in] interface Underlying network interface
 * @param[in] ipAddr IPv4 address
 * @return A pointer to the matching ARP entry is returned. NULL is returned
 *   if the specified IPv4 address could not be found in ARP cache
 **/

/*@
   requires \valid_read(interface);
   requires \forall integer k; 0 <= k < ARP_CACHE_SIZE && (\forall integer j; 0 <= j < k ==> interface->arpCache[j].state == ARP_STATE_NONE || interface->arpCache[j].ipAddr != ipAddr) ==> \initialized(&interface->arpCache[k].state);
   requires \forall integer k; 0 <= k < ARP_CACHE_SIZE && (\forall integer j; 0 <= j < k ==> interface->arpCache[j].state == ARP_STATE_NONE || interface->arpCache[j].ipAddr != ipAddr) && interface->arpCache[k].state != ARP_STATE_NONE ==> \initialized(&interface->arpCache[k].ipAddr);
   terminates \true;
   exits \false;
   assigns \result \from interface,indirect:interface,indirect:ipAddr,
      indirect:interface->arpCache[0 .. ARP_CACHE_SIZE-1].state,
      indirect:interface->arpCache[0 .. ARP_CACHE_SIZE-1].ipAddr;
   ensures (\result == \null) <==> (\forall integer k; 0 <= k < ARP_CACHE_SIZE ==> interface->arpCache[k].state == ARP_STATE_NONE || interface->arpCache[k].ipAddr != ipAddr);
   ensures \result == \null || (\exists integer k; 0 <= k < ARP_CACHE_SIZE && \result == &interface->arpCache[k] && interface->arpCache[k].state != ARP_STATE_NONE && interface->arpCache[k].ipAddr == ipAddr && (\forall integer j; 0 <= j < k ==> interface->arpCache[j].state == ARP_STATE_NONE || interface->arpCache[j].ipAddr != ipAddr));
*/
ArpCacheEntry *arpFindEntry(NetInterface *interface, Ipv4Addr ipAddr)
{
   uint_t i;
   ArpCacheEntry *entry;

   //Loop through ARP cache entries
   /*@
      loop invariant bounds: 0 <= i <= ARP_CACHE_SIZE;
      loop invariant prefix: \forall integer k; 0 <= k < i ==> interface->arpCache[k].state == ARP_STATE_NONE || interface->arpCache[k].ipAddr != ipAddr;
      loop assigns i,entry;
      loop variant ARP_CACHE_SIZE-i;
   */
   for(i = 0; i < ARP_CACHE_SIZE; i++)
   {
      //Point to the current entry
      entry = &interface->arpCache[i];

      //Check whether the entry is currently in use
      if(entry->state != ARP_STATE_NONE)
      {
         //Current entry matches the specified address?
         if(entry->ipAddr == ipAddr)
         {
            return entry;
         }
      }
   }

   //No matching entry in ARP cache
   return NULL;
}


/**
 * @brief Flush ARP cache
 * @param[in] interface Underlying network interface
 **/

/*@
   requires \valid(interface);
   requires \forall integer k; 0 <= k < ARP_CACHE_SIZE ==> \initialized(&interface->arpCache[k].state);
   requires \separated(interface, &systemTicks);
   terminates \true;
#if defined(_OS_PORT_NONE_H) && NET_MEM_POOL_SUPPORT == DISABLED && !defined(ARP_CHANGE_STATE_HOOK) && !defined(__linux__) && !defined(__FreeBSD__) && !defined(_WIN32)
   // Direct comprehensions avoid WP concretizing a set-valued logic function.
   // Includes packet descriptor writes and free()'s allocator-model bookkeeping.
   assigns interface->arpCache[0 .. ARP_CACHE_SIZE-1].state,
      interface->arpCache[0 .. ARP_CACHE_SIZE-1].timestamp,
      interface->arpCache[0 .. ARP_CACHE_SIZE-1].queueSize,
      { interface->arpCache[a].queue[b].buffer->chunkCount | integer a, b;
         0 <= a < ARP_CACHE_SIZE &&
         interface->arpCache[a].state == ARP_STATE_INCOMPLETE &&
         0 <= b < interface->arpCache[a].queueSize },
      { interface->arpCache[a].queue[b].buffer->chunk[c] | integer a, b, c;
         0 <= a < ARP_CACHE_SIZE &&
         interface->arpCache[a].state == ARP_STATE_INCOMPLETE &&
         0 <= b < interface->arpCache[a].queueSize &&
         0 <= c < interface->arpCache[a].queue[b].buffer->chunkCount }, __fc_heap_status
      \from interface->arpCache[0 .. ARP_CACHE_SIZE-1],
      { interface->arpCache[a].queue[b].buffer->chunkCount | integer a, b;
         0 <= a < ARP_CACHE_SIZE &&
         interface->arpCache[a].state == ARP_STATE_INCOMPLETE &&
         0 <= b < interface->arpCache[a].queueSize },
      { interface->arpCache[a].queue[b].buffer->chunk[c] | integer a, b, c;
         0 <= a < ARP_CACHE_SIZE &&
         interface->arpCache[a].state == ARP_STATE_INCOMPLETE &&
         0 <= b < interface->arpCache[a].queueSize &&
         0 <= c < interface->arpCache[a].queue[b].buffer->chunkCount },
      systemTicks, __fc_heap_status, indirect:interface;
#endif
*/
void arpFlushCache(NetInterface *interface)
{
   uint_t i;
   ArpCacheEntry *entry;

   //Loop through ARP cache entries
   /*@
      loop invariant 0 <= i <= ARP_CACHE_SIZE;
#if defined(_OS_PORT_NONE_H) && NET_MEM_POOL_SUPPORT == DISABLED && !defined(ARP_CHANGE_STATE_HOOK) && !defined(__linux__) && !defined(__FreeBSD__) && !defined(_WIN32)
      loop assigns i, entry,
         interface->arpCache[0 .. ARP_CACHE_SIZE-1].state,
         interface->arpCache[0 .. ARP_CACHE_SIZE-1].timestamp,
         interface->arpCache[0 .. ARP_CACHE_SIZE-1].queueSize,
         { \at(interface->arpCache[a].queue[b].buffer, Pre)->chunkCount | integer a, b;
            0 <= a < ARP_CACHE_SIZE &&
            \at(interface->arpCache[a].state, Pre) == ARP_STATE_INCOMPLETE &&
            0 <= b < \at(interface->arpCache[a].queueSize, Pre) },
         { *\at(&interface->arpCache[a].queue[b].buffer->chunk[c], Pre) | integer a, b, c;
            0 <= a < ARP_CACHE_SIZE &&
            \at(interface->arpCache[a].state, Pre) == ARP_STATE_INCOMPLETE &&
            0 <= b < \at(interface->arpCache[a].queueSize, Pre) &&
            0 <= c < \at(interface->arpCache[a].queue[b].buffer->chunkCount, Pre) },
         __fc_heap_status;
#endif
      loop variant ARP_CACHE_SIZE - i;
   */
   for(i = 0; i < ARP_CACHE_SIZE; i++)
   {
      //Point to the current entry
      entry = &interface->arpCache[i];

      //Check the state of the ARP entry
      if(entry->state == ARP_STATE_PERMANENT)
      {
         //Static ARP entries are never updated
      }
      else
      {
         //Drop packets that are waiting for address resolution
         arpFlushQueuedPackets(interface, entry);

         //Delete ARP entry
         arpChangeState(entry, ARP_STATE_NONE);
      }
   }
}


/**
 * @brief Send packets that are waiting for address resolution
 * @param[in] interface Underlying network interface
 * @param[in] entry Pointer to a ARP cache entry
 **/

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void arpSendQueuedPackets(NetInterface *interface, ArpCacheEntry *entry)
{
   uint_t i;
   size_t length;
   ArpQueueItem *item;

   //Check the state of the ARP entry
   if(entry->state == ARP_STATE_INCOMPLETE)
   {
      //Loop through the queued packets
      for(i = 0; i < entry->queueSize; i++)
      {
         //Point to the current queue item
         item = &entry->queue[i];

         //Retrieve the length of the IPv4 packet
         length = netBufferGetLength(item->buffer) - item->offset;
         //Update IP statistics
         ipv4UpdateOutStats(interface, entry->ipAddr, length);

         //Send the IPv4 packet
         ethSendFrame(interface, &entry->macAddr, ETH_TYPE_IPV4, item->buffer,
            item->offset, &item->ancillary);

         //Release memory buffer
         netBufferFree(item->buffer);
      }
   }

   //The queue is now empty
   entry->queueSize = 0;
}


/**
 * @brief Flush packet queue
 * @param[in] interface Underlying network interface
 * @param[in] entry Pointer to a ARP cache entry
 **/

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
#if defined(_OS_PORT_NONE_H) && NET_MEM_POOL_SUPPORT == DISABLED && !defined(ARP_CHANGE_STATE_HOOK) && !defined(__linux__) && !defined(__FreeBSD__) && !defined(_WIN32)
   assigns entry->queueSize, { entry->queue[b].buffer->chunkCount | integer b;
         entry->state == ARP_STATE_INCOMPLETE &&
         0 <= b < entry->queueSize },
      { entry->queue[b].buffer->chunk[c] | integer b, c;
         entry->state == ARP_STATE_INCOMPLETE &&
         0 <= b < entry->queueSize &&
         0 <= c < entry->queue[b].buffer->chunkCount }, __fc_heap_status
      \from *entry, { entry->queue[b].buffer->chunkCount | integer b;
         entry->state == ARP_STATE_INCOMPLETE &&
         0 <= b < entry->queueSize },
      { entry->queue[b].buffer->chunk[c] | integer b, c;
         entry->state == ARP_STATE_INCOMPLETE &&
         0 <= b < entry->queueSize &&
         0 <= c < entry->queue[b].buffer->chunkCount }, __fc_heap_status, indirect:entry;
#else
   // Other allocator/hook implementations need their own effects contract.
#endif
*/
void arpFlushQueuedPackets(NetInterface *interface, ArpCacheEntry *entry)
{
   uint_t i;

   //Check the state of the ARP entry
   if(entry->state == ARP_STATE_INCOMPLETE)
   {
      //Drop packets that are waiting for address resolution
      /*@
         loop invariant 0 <= i <= entry->queueSize;
#if defined(_OS_PORT_NONE_H) && NET_MEM_POOL_SUPPORT == DISABLED && !defined(ARP_CHANGE_STATE_HOOK) && !defined(__linux__) && !defined(__FreeBSD__) && !defined(_WIN32)
         loop assigns i, { \at(entry->queue[b].buffer, Pre)->chunkCount | integer b;
            \at(entry->state, Pre) == ARP_STATE_INCOMPLETE &&
            0 <= b < \at(entry->queueSize, Pre) },
            { *\at(&entry->queue[b].buffer->chunk[c], Pre) | integer b, c;
            \at(entry->state, Pre) == ARP_STATE_INCOMPLETE &&
            0 <= b < \at(entry->queueSize, Pre) &&
            0 <= c < \at(entry->queue[b].buffer->chunkCount, Pre) }, __fc_heap_status;
#endif
         loop variant entry->queueSize - i;
      */
      for(i = 0; i < entry->queueSize; i++)
      {
         //Release memory buffer
         netBufferFree(entry->queue[i].buffer);
      }
   }

   //The queue is now empty
   entry->queueSize = 0;
}

#endif
