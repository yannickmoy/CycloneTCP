/**
 * @file ip.c
 * @brief IPv4 and IPv6 common routines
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
#define TRACE_LEVEL IP_TRACE_LEVEL

//Dependencies
#include "core/net.h"
#include "core/ethernet.h"
#include "core/ip.h"
#include "ipv4/ipv4.h"
#include "ipv4/ipv4_multicast.h"
#include "ipv4/ipv4_misc.h"
#include "ipv6/ipv6.h"
#include "ipv6/ipv6_multicast.h"
#include "ipv6/ipv6_misc.h"
#include "debug.h"

//IPsec supported?
#if (IPV4_IPSEC_SUPPORT == ENABLED)
   #include "ipsec/ipsec.h"
   #include "ah/ah.h"
#endif

//Special IP addresses
const IpAddr IP_ADDR_ANY = {0};
const IpAddr IP_ADDR_UNSPECIFIED = {0};


/**
 * @brief Send an IP datagram
 * @param[in] interface Underlying network interface
 * @param[in] pseudoHeader IP pseudo header
 * @param[in] buffer Multi-part buffer containing the payload
 * @param[in] offset Offset to the first payload byte
 * @param[in] ancillary Additional options passed to the stack along with
 *   the packet
 * @return Error code
 **/

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t ipSendDatagram(NetInterface *interface,
   const IpPseudoHeader *pseudoHeader, NetBuffer *buffer, size_t offset,
   NetTxAncillary *ancillary)
{
   error_t error;

#if (IPV4_SUPPORT == ENABLED)
   //Destination address is an IPv4 address?
   if(pseudoHeader->length == sizeof(Ipv4PseudoHeader))
   {
      //Form an IPv4 packet and send it
      error = ipv4SendDatagram(interface, &pseudoHeader->ipv4Data, buffer,
         offset, ancillary);
   }
   else
#endif
#if (IPV6_SUPPORT == ENABLED)
   //Destination address is an IPv6 address?
   if(pseudoHeader->length == sizeof(Ipv6PseudoHeader))
   {
      //Form an IPv6 packet and send it
      error = ipv6SendDatagram(interface, &pseudoHeader->ipv6Data, buffer,
         offset, ancillary);
   }
   else
#endif
   //Destination address is invalid
   {
      //Report an error
      error = ERROR_INVALID_ADDRESS;
   }

   //Return status code
   return error;
}


/**
 * @brief IP source address selection
 *
 * This function selects the source address and the relevant network interface
 * to be used in order to join the specified destination address
 *
 * @param[in] context Pointer to the TCP/IP stack context
 * @param[in,out] interface A pointer to a valid network interface may be
 *   provided as a hint. The function returns a pointer identifying the
 *   interface to be used
 * @param[in] destAddr Destination IP address
 * @param[out] srcAddr Local IP address to be used
 * @return Error code
 **/

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t ipSelectSourceAddr(NetContext *context, NetInterface **interface,
   const IpAddr *destAddr, IpAddr *srcAddr)
{
   error_t error;

#if (IPV4_SUPPORT == ENABLED)
   //The destination address is an IPv4 address?
   if(destAddr->length == sizeof(Ipv4Addr))
   {
      //An IPv4 address is expected
      srcAddr->length = sizeof(Ipv4Addr);

      //Get the most appropriate source address to use
      error = ipv4SelectSourceAddr(context, interface, destAddr->ipv4Addr,
         &srcAddr->ipv4Addr);
   }
   else
#endif
#if (IPV6_SUPPORT == ENABLED)
   //The destination address is an IPv6 address?
   if(destAddr->length == sizeof(Ipv6Addr))
   {
      //An IPv6 address is expected
      srcAddr->length = sizeof(Ipv6Addr);

      //Get the most appropriate source address to use
      error = ipv6SelectSourceAddr(context, interface, &destAddr->ipv6Addr,
         &srcAddr->ipv6Addr);
   }
   else
#endif
   //The destination address is not valid?
   {
      //Report an error
      error = ERROR_INVALID_ADDRESS;
   }

   //Return status code
   return error;
}


/**
 * @brief Compare an IP address against the unspecified address
 * @param[in] ipAddr IP address
 * @return TRUE if the IP address is unspecified, else FALSE
 **/

/*@
   requires \valid_read(ipAddr);
   requires \initialized(&ipAddr->length);
#if (IPV4_SUPPORT == ENABLED)
   requires ipAddr->length == sizeof(Ipv4Addr) ==> \initialized(&ipAddr->ipv4Addr);
#endif
#if (IPV6_SUPPORT == ENABLED)
   requires ipAddr->length == sizeof(Ipv6Addr) ==>
      \initialized(ipAddr->ipv6Addr.b + (0 .. 15));
   requires \initialized((const char *)&IPV6_UNSPECIFIED_ADDR + (0 .. 15));
#endif
   terminates \true;
   exits \false;
   assigns \nothing;
*/
bool_t ipIsUnspecifiedAddr(const IpAddr *ipAddr)
{
   bool_t result;

#if (IPV4_SUPPORT == ENABLED)
   //IPv4 address?
   if(ipAddr->length == sizeof(Ipv4Addr))
   {
      //Compare IPv4 address
      if(ipAddr->ipv4Addr == IPV4_UNSPECIFIED_ADDR)
      {
         result = TRUE;
      }
      else
      {
         result = FALSE;
      }
   }
   else
#endif
#if (IPV6_SUPPORT == ENABLED)
   //IPv6 address?
   if(ipAddr->length == sizeof(Ipv6Addr))
   {
      //Compare IPv6 address
      //@ assert \initialized((const char *)&IPV6_UNSPECIFIED_ADDR + (0 .. 15));
      result = ipv6CompAddr(&ipAddr->ipv6Addr, &IPV6_UNSPECIFIED_ADDR);
   }
   else
#endif
   //Invalid IP address?
   {
      result = TRUE;
   }

   //Return TRUE if the IP address is unspecified, else FALSE
   return result;
}


/**
 * @brief Determine whether an IP address is a link-local address
 * @param[in] ipAddr IP address
 * @return TRUE if the IP address is a link-local address, else FALSE
 **/

/*@
   requires \valid_read(ipAddr);
   requires \initialized(&ipAddr->length);
   requires ipAddr->length == sizeof(Ipv4Addr) ==> \initialized(&ipAddr->ipv4Addr);
   requires ipAddr->length == sizeof(Ipv6Addr) ==> \initialized(ipAddr->ipv6Addr.b + (0 .. 15));
   assigns \nothing;
*/
bool_t ipIsLinkLocalAddr(const IpAddr *ipAddr)
{
   bool_t result;

#if (IPV4_SUPPORT == ENABLED)
   //IPv4 address?
   if(ipAddr->length == sizeof(Ipv4Addr))
   {
      //Check whether the IPv4 address is a link-local address
      result = ipv4IsLinkLocalAddr(ipAddr->ipv4Addr);
   }
   else
#endif
#if (IPV6_SUPPORT == ENABLED)
   //IPv6 address?
   if(ipAddr->length == sizeof(Ipv6Addr))
   {
      //Check whether the IPv6 address is a link-local address
      result = ipv6IsLinkLocalUnicastAddr(&ipAddr->ipv6Addr);
   }
   else
#endif
   //Invalid IP address?
   {
      result = FALSE;
   }

   //Return TRUE if the IP address is a link-local address, else FALSE
   return result;
}


/**
 * @brief Determine whether an IP address is a multicast address
 * @param[in] ipAddr IP address
 * @return TRUE if the IP address is a multicast address, else FALSE
 **/

/*@
   requires \valid_read(ipAddr);
   requires \initialized(&ipAddr->length);
   requires ipAddr->length == sizeof(Ipv4Addr) ==> \initialized(&ipAddr->ipv4Addr);
   requires ipAddr->length == sizeof(Ipv6Addr) ==> \initialized(ipAddr->ipv6Addr.b + (0 .. 15));
   assigns \nothing;
*/
bool_t ipIsMulticastAddr(const IpAddr *ipAddr)
{
   bool_t result;

#if (IPV4_SUPPORT == ENABLED)
   //IPv4 address?
   if(ipAddr->length == sizeof(Ipv4Addr))
   {
      //Check whether the IPv4 address is a multicast address
      result = ipv4IsMulticastAddr(ipAddr->ipv4Addr);
   }
   else
#endif
#if (IPV6_SUPPORT == ENABLED)
   //IPv6 address?
   if(ipAddr->length == sizeof(Ipv6Addr))
   {
      //Check whether the IPv6 address is a multicast address
      result = ipv6IsMulticastAddr(&ipAddr->ipv6Addr);
   }
   else
#endif
   //Invalid IP address?
   {
      result = FALSE;
   }

   //Return TRUE if the IP address is a multicast address, else FALSE
   return result;
}


/**
 * @brief Determine whether an IP address is a broadcast address
 * @param[in] ipAddr IP address
 * @return TRUE if the IP address is a broadcast address, else FALSE
 **/

/*@
   requires \valid_read(ipAddr);
   requires \initialized(&ipAddr->length);
#if (IPV4_SUPPORT == ENABLED)
   requires ipAddr->length == sizeof(Ipv4Addr) ==> \initialized(&ipAddr->ipv4Addr);
#endif
   terminates \true;
   exits \false;
   assigns \nothing;
*/
bool_t ipIsBroadcastAddr(const IpAddr *ipAddr)
{
   bool_t result;

#if (IPV4_SUPPORT == ENABLED)
   //Broadcast address?
   if(ipAddr->length == sizeof(Ipv4Addr) &&
      ipAddr->ipv4Addr == IPV4_BROADCAST_ADDR)
   {
      result = TRUE;
   }
   else
#endif
   {
      result = FALSE;
   }

   //Return TRUE if the IP address is a broadcast address, else FALSE
   return result;
}


/**
 * @brief Compare IP addresses
 * @param[in] ipAddr1 First IP address
 * @param[in] ipAddr2 Second IP address
 * @return Comparison result
 **/

/*@
   requires \valid_read(ipAddr1) && \valid_read(ipAddr2);
   requires \initialized(&ipAddr1->length) && \initialized(&ipAddr2->length);
#if (IPV4_SUPPORT == ENABLED)
   requires ipAddr1->length == sizeof(Ipv4Addr) && ipAddr2->length == sizeof(Ipv4Addr) ==>
      \initialized(&ipAddr1->ipv4Addr) && \initialized(&ipAddr2->ipv4Addr);
#endif
#if (IPV6_SUPPORT == ENABLED)
   requires ipAddr1->length == sizeof(Ipv6Addr) && ipAddr2->length == sizeof(Ipv6Addr) ==>
      \initialized(ipAddr1->ipv6Addr.b + (0 .. 15)) &&
      \initialized(ipAddr2->ipv6Addr.b + (0 .. 15));
#endif
   terminates \true;
   exits \false;
   assigns \nothing;
*/
bool_t ipCompAddr(const IpAddr *ipAddr1, const IpAddr *ipAddr2)
{
   bool_t result;

#if (IPV4_SUPPORT == ENABLED)
   //IPv4 addresses?
   if(ipAddr1->length == sizeof(Ipv4Addr) && ipAddr2->length == sizeof(Ipv4Addr))
   {
      //Compare IPv4 addresses
      if(ipAddr1->ipv4Addr == ipAddr2->ipv4Addr)
      {
         result = TRUE;
      }
      else
      {
         result = FALSE;
      }
   }
   else
#endif
#if (IPV6_SUPPORT == ENABLED)
   //IPv6 addresses?
   if(ipAddr1->length == sizeof(Ipv6Addr) && ipAddr2->length == sizeof(Ipv6Addr))
   {
      //Compare IPv6 addresses
      result = ipv6CompAddr(&ipAddr1->ipv6Addr, &ipAddr2->ipv6Addr);
   }
   else
#endif
   //Unspecified IP addresses?
   if(ipAddr1->length == 0 && ipAddr2->length == 0)
   {
      result = TRUE;
   }
   //Inconsistent IP addresses?
   else
   {
      result = FALSE;
   }

   //Return TRUE if the IP addresses match, else FALSE
   return result;
}


/**
 * @brief Compare IP address prefixes
 * @param[in] ipAddr1 First IP address
 * @param[in] ipAddr2 Second IP address
 * @param[in] length Prefix length
 * @return TRUE if the prefixes match each other, else FALSE
 **/

/*@
   requires \valid_read(ipAddr1) && \valid_read(ipAddr2);
   requires \initialized(&ipAddr1->length) && \initialized(&ipAddr2->length);
#if (IPV4_SUPPORT == ENABLED)
   requires ipAddr1->length == sizeof(Ipv4Addr) && ipAddr2->length == sizeof(Ipv4Addr) ==>
      \initialized(&ipAddr1->ipv4Addr) && \initialized(&ipAddr2->ipv4Addr);
#endif
#if (IPV6_SUPPORT == ENABLED)
   requires ipAddr1->length == sizeof(Ipv6Addr) && ipAddr2->length == sizeof(Ipv6Addr) && 0 < length <= 128 ==>
      \initialized(ipAddr1->ipv6Addr.b + (0 .. (length+7)/8-1)) &&
      \initialized(ipAddr2->ipv6Addr.b + (0 .. (length+7)/8-1));
#endif
   terminates \true;
   exits \false;
   ensures \result == FALSE || \result == TRUE;
#if (IPV4_SUPPORT == ENABLED)
   behavior ipv4:
      assumes ipAddr1->length == sizeof(Ipv4Addr) && ipAddr2->length == sizeof(Ipv4Addr);
      assigns \result \from ipAddr1->ipv4Addr,ipAddr2->ipv4Addr,length,indirect:length,
         indirect:ipAddr1,indirect:ipAddr2,indirect:ipAddr1->length,indirect:ipAddr2->length;
      ensures length == 0 ==> \result == TRUE;
      ensures length > 32 ==> \result == FALSE;
#endif
#if (IPV6_SUPPORT == ENABLED)
   behavior ipv6:
      assumes ipAddr1->length == sizeof(Ipv6Addr) && ipAddr2->length == sizeof(Ipv6Addr);
      assigns \result \from indirect:ipAddr1->ipv6Addr.b[0 .. (0 < length <= 128 ? (length+7)/8 : 0)-1],
         indirect:ipAddr2->ipv6Addr.b[0 .. (0 < length <= 128 ? (length+7)/8 : 0)-1],indirect:length,
         indirect:ipAddr1,indirect:ipAddr2,indirect:ipAddr1->length,indirect:ipAddr2->length;
      ensures length == 0 ==> \result == TRUE;
      ensures length > 128 ==> \result == FALSE;
#endif
   behavior other:
#if (IPV4_SUPPORT == ENABLED)
      assumes ipAddr1->length != sizeof(Ipv4Addr) || ipAddr2->length != sizeof(Ipv4Addr);
#endif
#if (IPV6_SUPPORT == ENABLED)
      assumes ipAddr1->length != sizeof(Ipv6Addr) || ipAddr2->length != sizeof(Ipv6Addr);
#endif
      assigns \result \from indirect:ipAddr1,indirect:ipAddr2,indirect:ipAddr1->length,indirect:ipAddr2->length;
      ensures \result == FALSE;
   complete behaviors;
   disjoint behaviors;
*/
bool_t ipCompPrefix(const IpAddr *ipAddr1, const IpAddr *ipAddr2,
   size_t length)
{
   bool_t result;

#if (IPV4_SUPPORT == ENABLED)
   //IPv4 addresses?
   if(ipAddr1->length == sizeof(Ipv4Addr) && ipAddr2->length == sizeof(Ipv4Addr))
   {
      //Compare IPv4 address prefixes
      result = ipv4CompPrefix(ipAddr1->ipv4Addr, ipAddr2->ipv4Addr, length);
   }
   else
#endif
#if (IPV6_SUPPORT == ENABLED)
   //IPv6 addresses?
   if(ipAddr1->length == sizeof(Ipv6Addr) && ipAddr2->length == sizeof(Ipv6Addr))
   {
      //Compare IPv6 address prefixes
      result = ipv6CompPrefix(&ipAddr1->ipv6Addr, &ipAddr2->ipv6Addr, length);
   }
   else
#endif
   //Inconsistent IP addresses?
   {
      result = FALSE;
   }

   //Return TRUE if the prefixes match each other, else FALSE
   return result;
}


/**
 * @brief Update IP multicast filter table
 * @param[in] context Pointer to the TCP/IP stack context
 * @param[in] interface Underlying network interface
 * @param[in] groupAddr IP multicast address
 **/

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void ipUpdateMulticastFilter(NetContext *context, NetInterface *interface,
   const IpAddr *groupAddr)
{
   uint_t i;

   //Loop through network interfaces
   for(i = 0; i < context->numInterfaces; i++)
   {
      //Matching interface?
      if(interface == NULL || interface == &context->interfaces[i])
      {
#if (IPV4_SUPPORT == ENABLED)
         //IPv4 group address?
         if(groupAddr == NULL)
         {
            //Update IPv4 multicast filter table
            ipv4UpdateMulticastFilter(&context->interfaces[i],
               IPV4_UNSPECIFIED_ADDR);
         }
         else if(groupAddr->length == sizeof(Ipv4Addr))
         {
            //Update IPv4 multicast filter table (for the specified group only)
            ipv4UpdateMulticastFilter(&context->interfaces[i],
               groupAddr->ipv4Addr);
         }
         else
         {
            //Just for sanity
         }
#endif
#if (IPV6_SUPPORT == ENABLED)
         //IPv6 group address?
         if(groupAddr == NULL)
         {
            //Update IPv6 multicast filter table
            ipv6UpdateMulticastFilter(&context->interfaces[i],
               &IPV6_UNSPECIFIED_ADDR);
         }
         else if(groupAddr->length == sizeof(Ipv6Addr))
         {
            //Update IPv6 multicast filter table (for the specified group only)
            ipv6UpdateMulticastFilter(&context->interfaces[i],
               &groupAddr->ipv6Addr);
         }
         else
         {
            //Just for sanity
         }
#endif
      }
   }
}


/**
 * @brief IP checksum calculation
 * @param[in] data Pointer to the data over which to calculate the IP checksum
 * @param[in] length Number of bytes to process
 * @return Checksum value
 **/

/*@
   requires length <= PTRDIFF_MAX;
   requires \valid_read((const uint8_t *)data + (0 .. length-1));
   requires \initialized((const uint8_t *)data + (0 .. length-1));
   terminates \true;
   exits \false;
   assigns \nothing;
*/
uint16_t ipCalcChecksum(const void *data, size_t length)
{
   uint32_t temp;
   uint32_t checksum;
   const uint8_t *p;

   //Checksum preset value
   checksum = 0x0000;

   //Point to the data over which to calculate the IP checksum
   p = (const uint8_t *) data;

   //Pointer not aligned on a 16-bit boundary?
   if(((uintptr_t) p & 1) != 0)
   {
      if(length >= 1)
      {
#ifdef _CPU_BIG_ENDIAN
         //Update checksum value
         checksum += (uint32_t) *p;
#else
         //Update checksum value
         checksum += (uint32_t) *p << 8;
#endif
         //Restore the alignment on 16-bit boundaries
         p++;
         //Number of bytes left to process
         length--;
      }
   }

   /*@ assert leading_remaining: length <= \at(length,Pre); */
   /*@ assert leading_position:
      p == (const uint8_t *)data + (\at(length,Pre)-length);
   */
   //Pointer not aligned on a 32-bit boundary?
   if(((uintptr_t) p & 2) != 0)
   {
      if(length >= 2)
      {
         /*@ assert leading_byte_0: \initialized(p); */
         /*@ assert leading_byte_1: \initialized(p+1); */
         /*@ ghost
#if defined(FRAMAC_BYTE_WORD_PROOFS)
         proofByteWord16(p);
#endif
      */
         //Update checksum value
         checksum += (uint32_t) *((uint16_t *) p);

         //Restore the alignment on 32-bit boundaries
         p += 2;
         //Number of bytes left to process
         length -= 2;
      }
   }

   //Process the data 4 bytes at a time
   /*@
      loop invariant length <= \at(length,Pre);
      loop invariant p == (const uint8_t *)data + (\at(length,Pre)-length);
      loop invariant \valid_read(p + (0 .. length-1));
      loop invariant \initialized(p + (0 .. length-1));
      loop assigns length, p, checksum, temp;
      loop variant length;
   */
   while(length >= 4)
   {
      /*@ assert word_byte_0: \initialized(p); */
      /*@ assert word_byte_1: \initialized(p+1); */
      /*@ assert word_byte_2: \initialized(p+2); */
      /*@ assert word_byte_3: \initialized(p+3); */
      /*@ ghost
#if defined(FRAMAC_BYTE_WORD_PROOFS)
         proofByteWord32(p);
#endif
      */
      //Update checksum value
      temp = checksum + *((uint32_t *) p);

      //Add carry bit, if any
      if(temp < checksum)
      {
         checksum = temp + 1;
      }
      else
      {
         checksum = temp;
      }

      //Point to the next 32-bit word
      p += 4;
      //Number of bytes left to process
      length -= 4;
   }

   //Fold 32-bit sum to 16 bits
   checksum = (checksum & 0xFFFF) + (checksum >> 16);

   //Add left-over 16-bit word, if any
   if(length >= 2)
   {
      /*@ assert trailing_byte_0: \initialized(p); */
      /*@ assert trailing_byte_1: \initialized(p+1); */
      /*@ ghost
#if defined(FRAMAC_BYTE_WORD_PROOFS)
         proofByteWord16(p);
#endif
      */
      //Update checksum value
      checksum += (uint32_t) *((uint16_t *) p);

      //Point to the next byte
      p += 2;
      //Number of bytes left to process
      length -= 2;
   }

   //Add left-over byte, if any
   if(length >= 1)
   {
#ifdef _CPU_BIG_ENDIAN
      //Update checksum value
      checksum += (uint32_t) *p << 8;
#else
      //Update checksum value
      checksum += (uint32_t) *p;
#endif
   }

   //Fold 32-bit sum to 16 bits (first pass)
   checksum = (checksum & 0xFFFF) + (checksum >> 16);
   //Fold 32-bit sum to 16 bits (second pass)
   checksum = (checksum & 0xFFFF) + (checksum >> 16);

   //Restore checksum endianness
   if(((uintptr_t) data & 1) != 0)
   {
      //Swap checksum value
      checksum = ((checksum >> 8) | (checksum << 8)) & 0xFFFF;
   }

   //Return 1's complement value
   return checksum ^ 0xFFFF;
}


/**
 * @brief Calculate IP checksum over a multi-part buffer
 * @param[in] buffer Pointer to the multi-part buffer
 * @param[in] offset Offset from the beginning of the buffer
 * @param[in] length Number of bytes to process
 * @return Checksum value
 **/

/*@
   requires \valid_read(buffer);
   requires \initialized(&buffer->chunkCount);
   requires netBufferChunkMetadataReadable(&buffer->chunk[0], buffer->chunkCount);
   requires netBufferChunkMetadataInitialized(&buffer->chunk[0], buffer->chunkCount);
   requires netBufferChunksReadable(&buffer->chunk[0], buffer->chunkCount);
   //Use the requested slice while the uint_t position cannot wrap. Preserve
   //the former whole-buffer requirement for larger size_t requests.
   requires length <= UINT_MAX ?
      (buffer->chunkCount == 1 ?
         netBufferChunkRangeInitialized(&buffer->chunk[0], offset, length) :
         (buffer->chunkCount == 2 ?
            netBufferTwoChunkRangeInitialized(&buffer->chunk[0], offset, length) :
            netBufferRangeInitializedTail(&buffer->chunk[0], buffer->chunkCount, offset, length))) :
      netBufferChunksInitialized(&buffer->chunk[0], buffer->chunkCount);
   terminates \true;
   exits \false;
   assigns \nothing;
*/
uint16_t ipCalcChecksumEx(const NetBuffer *buffer, size_t offset, size_t length)
{
   uint_t i;
   uint_t n;
   uint_t pos;
   uint8_t *data;
   uint32_t checksum;

   //Checksum preset value
   checksum = 0x0000;

   //Current position in the multi-part buffer
   pos = 0;

   //Loop through data chunks
   /*@ loop invariant 0 <= i <= buffer->chunkCount;
       loop invariant 0 <= pos <= length;
       loop invariant length <= UINT_MAX && i < buffer->chunkCount && pos < length ==>
          netBufferRangeInitializedTail(&buffer->chunk[i],
          buffer->chunkCount-i, offset, length-pos);
       loop invariant \initialized(&checksum) && \initialized(&pos) && \initialized(&offset);
       loop assigns i, n, pos, data, checksum, offset;
       loop variant buffer->chunkCount - i;
   */
   for(i = 0; i < buffer->chunkCount && pos < length; i++)
   {
      /*@ assert current_slice_initialized:
         length <= UINT_MAX ==> netBufferChunkRangeInitialized(
            &buffer->chunk[i], offset, length-pos);
      */
      //Is there any data to process in the current chunk?
      if(offset < buffer->chunk[i].length)
      {
         //Point to the first data byte
         data = (uint8_t *) buffer->chunk[i].address + offset;

         //Number of bytes available in the current chunk
         n = buffer->chunk[i].length - offset;
         //Limit the number of byte to process
         n = MIN(n, length - pos);
         /*@ assert part_length:
            n == length-pos || n == buffer->chunk[i].length-offset;
         */
         /*@ assert part_readable: \valid_read(data + (0 .. n-1)); */
         /*@ assert part_initialized: \initialized(data + (0 .. n-1)); */
         /*@ assert remaining_initialized:
            length <= UINT_MAX && i+1 < buffer->chunkCount && n < length-pos ==>
               netBufferRangeInitializedTail(&buffer->chunk[i+1],
               buffer->chunkCount-i-1, 0, length-pos-n);
         */

         //Take care of alignment issues
         if((pos & 1) != 0)
         {
            //Swap checksum value
            checksum = ((checksum >> 8) | (checksum << 8)) & 0xFFFF;
         }

         //Process data chunk
         checksum += ipCalcChecksum(data, n) ^ 0xFFFF;
         //Fold 32-bit sum to 16 bits
         checksum = (checksum & 0xFFFF) + (checksum >> 16);

         //Restore checksum endianness
         if((pos & 1) != 0)
         {
            //Swap checksum value
            checksum = ((checksum >> 8) | (checksum << 8)) & 0xFFFF;
         }

         //Advance current position
         pos += n;
         //Process the next block from the start
         offset = 0;
      }
      else
      {
         //Skip the current chunk
         offset -= buffer->chunk[i].length;
         /*@ assert skipped_initialized:
            length <= UINT_MAX && i+1 < buffer->chunkCount ==>
               netBufferRangeInitializedTail(&buffer->chunk[i+1],
               buffer->chunkCount-i-1, offset, length-pos);
         */
      }
   }

   //Return 1's complement value
   return checksum ^ 0xFFFF;
}


/**
 * @brief Calculate IP upper-layer checksum
 * @param[in] pseudoHeader Pointer to the pseudo header
 * @param[in] pseudoHeaderLen Pseudo header length
 * @param[in] data Pointer to the upper-layer data
 * @param[in] dataLen Upper-layer data length
 * @return Checksum value
 **/

/*@
   requires pseudoHeaderLen <= PTRDIFF_MAX && dataLen <= PTRDIFF_MAX;
   requires \valid_read((const uint8_t *)pseudoHeader + (0 .. pseudoHeaderLen-1));
   requires \initialized((const uint8_t *)pseudoHeader + (0 .. pseudoHeaderLen-1));
   requires \valid_read((const uint8_t *)data + (0 .. dataLen-1));
   requires \initialized((const uint8_t *)data + (0 .. dataLen-1));
   terminates \true;
   exits \false;
   assigns \nothing;
*/
uint16_t ipCalcUpperLayerChecksum(const void *pseudoHeader,
   size_t pseudoHeaderLen, const void *data, size_t dataLen)
{
   uint32_t checksum;

   //Process pseudo header
   checksum = ipCalcChecksum(pseudoHeader, pseudoHeaderLen) ^ 0xFFFF;
   //Process upper-layer data
   checksum += ipCalcChecksum(data, dataLen) ^ 0xFFFF;
   //Fold 32-bit sum to 16 bits
   checksum = (checksum & 0xFFFF) + (checksum >> 16);

   //Return 1's complement value
   return checksum ^ 0xFFFF;
}


/**
 * @brief Calculate IP upper-layer checksum over a multi-part buffer
 * @param[in] pseudoHeader Pointer to the pseudo header
 * @param[in] pseudoHeaderLen Pseudo header length
 * @param[in] buffer Multi-part buffer containing the upper-layer data
 * @param[in] offset Offset from the first data byte to process
 * @param[in] length Number of data bytes to process
 * @return Checksum value
 **/

/*@
   requires pseudoHeaderLen <= PTRDIFF_MAX;
   requires \valid_read((const uint8_t *)pseudoHeader + (0 .. pseudoHeaderLen-1));
   requires \initialized((const uint8_t *)pseudoHeader + (0 .. pseudoHeaderLen-1));
   requires \valid_read(buffer);
   requires \initialized(&buffer->chunkCount);
   requires netBufferChunkMetadataReadable(&buffer->chunk[0], buffer->chunkCount);
   requires netBufferChunkMetadataInitialized(&buffer->chunk[0], buffer->chunkCount);
   requires netBufferChunksReadable(&buffer->chunk[0], buffer->chunkCount);
   //Use the requested slice while the uint_t position cannot wrap. Preserve
   //the former whole-buffer requirement for larger size_t requests.
   requires length <= UINT_MAX ?
      (buffer->chunkCount == 1 ?
         netBufferChunkRangeInitialized(&buffer->chunk[0], offset, length) :
         (buffer->chunkCount == 2 ?
            netBufferTwoChunkRangeInitialized(&buffer->chunk[0], offset, length) :
            netBufferRangeInitializedTail(&buffer->chunk[0], buffer->chunkCount, offset, length))) :
      netBufferChunksInitialized(&buffer->chunk[0], buffer->chunkCount);
   terminates \true;
   exits \false;
   assigns \nothing;
*/
uint16_t ipCalcUpperLayerChecksumEx(const void *pseudoHeader,
   size_t pseudoHeaderLen, const NetBuffer *buffer, size_t offset, size_t length)
{
   uint32_t checksum;

   //Process pseudo header
   checksum = ipCalcChecksum(pseudoHeader, pseudoHeaderLen) ^ 0xFFFF;
   //Process upper-layer data
   checksum += ipCalcChecksumEx(buffer, offset, length) ^ 0xFFFF;
   //Fold 32-bit sum to 16 bits
   checksum = (checksum & 0xFFFF) + (checksum >> 16);

   //Return 1's complement value
   return checksum ^ 0xFFFF;
}


/**
 * @brief Allocate a buffer to hold an IP packet
 * @param[in] length Desired payload length
 * @param[out] offset Offset to the first byte of the payload
 * @return The function returns a pointer to the newly allocated
 *   buffer. If the system is out of resources, NULL is returned
 **/

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
NetBuffer *ipAllocBuffer(size_t length, size_t *offset)
{
   size_t headerLen;
   NetBuffer *buffer;

#if (IPV6_SUPPORT == ENABLED)
   //Maximum overhead when using IPv6
   headerLen = sizeof(Ipv6Header) + sizeof(Ipv6FragmentHeader);
#else
   //Maximum overhead when using IPv4
   headerLen = sizeof(Ipv4Header) + sizeof(Ipv4RouterAlertOption);
#endif

#if (IPV4_IPSEC_SUPPORT == ENABLED && AH_SUPPORT == ENABLED)
   //Maximum overhead caused by AH security protocol
   headerLen += AH_MAX_OVERHEAD;
#endif

   //Reject an unrepresentable IP packet size before allocating any storage
   if(length > (SIZE_MAX - headerLen))
   {
#if (ETH_SUPPORT == DISABLED && PPP_SUPPORT == DISABLED)
      //The no-link profile clears offset on allocation failure as well
      *offset = 0;
#endif
      return NULL;
   }

#if (ETH_SUPPORT == ENABLED)
   //Allocate a buffer to hold the Ethernet header and the IP packet
   buffer = ethAllocBuffer(length + headerLen, offset);
#elif (PPP_SUPPORT == ENABLED)
   //Allocate a buffer to hold the PPP header and the IP packet
   buffer = pppAllocBuffer(length + headerLen, offset);
#else
   //Allocate a buffer to hold the IP packet
   buffer = netBufferAlloc(length + headerLen);
   //Clear offset value
   *offset = 0;
#endif

   //Successful memory allocation?
   if(buffer != NULL)
   {
      //Offset to the first byte of the payload
      *offset += headerLen;
   }

   //Return a pointer to the freshly allocated buffer
   return buffer;
}


/**
 * @brief Convert a string representation of an IP address to a binary IP address
 * @param[in] str NULL-terminated string representing the IP address
 * @param[out] ipAddr Binary representation of the IP address
 * @return Error code
 **/

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t ipStringToAddr(const char_t *str, IpAddr *ipAddr)
{
   error_t error;

#if (IPV6_SUPPORT == ENABLED)
   //IPv6 address?
   if(osStrchr(str, ':') != NULL)
   {
      //IPv6 addresses are 16-byte long
      ipAddr->length = sizeof(Ipv6Addr);
      //Convert the string to IPv6 address
      error = ipv6StringToAddr(str, &ipAddr->ipv6Addr);
   }
   else
#endif
#if (IPV4_SUPPORT == ENABLED)
   //IPv4 address?
   if(osStrchr(str, '.') != NULL)
   {
      //IPv4 addresses are 4-byte long
      ipAddr->length = sizeof(Ipv4Addr);
      //Convert the string to IPv4 address
      error = ipv4StringToAddr(str, &ipAddr->ipv4Addr);
   }
   else
#endif
   //Invalid IP address?
   {
      //Report an error
      error = ERROR_FAILURE;
   }

   //Return status code
   return error;
}


/**
 * @brief Convert a binary IP address to a string representation
 * @param[in] ipAddr Binary representation of the IP address
 * @param[out] str NULL-terminated string representing the IP address
 * @return Pointer to the formatted string
 **/

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
char_t *ipAddrToString(const IpAddr *ipAddr, char_t *str)
{
#if (IPV4_SUPPORT == ENABLED)
   //IPv4 address?
   if(ipAddr->length == sizeof(Ipv4Addr))
   {
      //Convert IPv4 address to string representation
      return ipv4AddrToString(ipAddr->ipv4Addr, str);
   }
   else
#endif
#if (IPV6_SUPPORT == ENABLED)
   //IPv6 address?
   if(ipAddr->length == sizeof(Ipv6Addr))
   {
      //Convert IPv6 address to string representation
      return ipv6AddrToString(&ipAddr->ipv6Addr, str);
   }
   else
#endif
   //Invalid IP address?
   {
      static char_t c;

      //The last parameter is optional
      if(str == NULL)
      {
         str = &c;
      }

      //Properly terminate the string
      str[0] = '\0';

      //Return an empty string
      return str;
   }
}
