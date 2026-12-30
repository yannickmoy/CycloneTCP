/**
 * @file nbns_common.c
 * @brief Definitions common to NBNS client and NBNS responder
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
#define TRACE_LEVEL NBNS_TRACE_LEVEL

//Dependencies
#include "core/net.h"
#include "netbios/nbns_client.h"
#include "netbios/nbns_responder.h"
#include "netbios/nbns_common.h"
#include "dns/dns_debug.h"
#include "debug.h"

//Check TCP/IP stack configuration
#if (NBNS_CLIENT_SUPPORT == ENABLED || NBNS_RESPONDER_SUPPORT == ENABLED)
#if (IPV4_SUPPORT == ENABLED)


/**
 * @brief NBNS related initialization
 * @param[in] interface Underlying network interface
 * @return Error code
 **/

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \false;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t nbnsInit(NetInterface *interface)
{
   error_t error;

   //Callback function to be called when a NBNS message is received
   error = udpRegisterRxCallback(interface, NBNS_PORT, nbnsProcessMessage,
      NULL);
   //Any error to report?
   if(error)
   {
      return error;
   }

   //Successful initialization
   return NO_ERROR;
}


/**
 * @brief Process incoming NBNS message
 * @param[in] interface Underlying network interface
 * @param[in] pseudoHeader UDP pseudo header
 * @param[in] udpHeader UDP header
 * @param[in] buffer Multi-part buffer containing the incoming NBNS message
 * @param[in] offset Offset to the first byte of the NBNS message
 * @param[in] ancillary Additional options passed to the stack along with
 *   the packet
 * @param[in] param Callback function parameter (not used)
 **/

/*@
   requires \valid_read(pseudoHeader) && \initialized(&pseudoHeader->length);
   requires pseudoHeader->length == sizeof(Ipv4PseudoHeader) ==> \valid_read(buffer);
   requires pseudoHeader->length == sizeof(Ipv4PseudoHeader) ==> \initialized(&buffer->chunkCount);
   requires pseudoHeader->length == sizeof(Ipv4PseudoHeader) ==> netBufferChunkMetadataReadable(&buffer->chunk[0],buffer->chunkCount);
   requires pseudoHeader->length == sizeof(Ipv4PseudoHeader) ==> netBufferChunkMetadataInitialized(&buffer->chunk[0],buffer->chunkCount);
   requires pseudoHeader->length == sizeof(Ipv4PseudoHeader) ==> netBufferChunksReadable(&buffer->chunk[0],buffer->chunkCount);
   requires pseudoHeader->length == sizeof(Ipv4PseudoHeader) ==> netBufferChunksInitialized(&buffer->chunk[0],buffer->chunkCount);
   requires pseudoHeader->length == sizeof(Ipv4PseudoHeader) ==> \valid(interface);
   requires pseudoHeader->length == sizeof(Ipv4PseudoHeader) ==> \valid_read(udpHeader);
   requires pseudoHeader->length == sizeof(Ipv4PseudoHeader) ==> \initialized(&pseudoHeader->ipv4Data);
   //The flexible payload is supplied through buffer; only fixed UDP fields are required.
   requires pseudoHeader->length == sizeof(Ipv4PseudoHeader) ==> \initialized(&udpHeader->srcPort);
   requires pseudoHeader->length == sizeof(Ipv4PseudoHeader) ==> \initialized(&udpHeader->destPort);
   requires pseudoHeader->length == sizeof(Ipv4PseudoHeader) ==> \initialized(&udpHeader->length);
   requires pseudoHeader->length == sizeof(Ipv4PseudoHeader) ==> \initialized(&udpHeader->checksum);
   terminates \false; exits \true;
   //Callee effects remain open; this pass does not assume protocol handlers pure.
*/
void nbnsProcessMessage(NetInterface *interface,
   const IpPseudoHeader *pseudoHeader, const UdpHeader *udpHeader,
   const NetBuffer *buffer, size_t offset, const NetRxAncillary *ancillary,
   void *param)
{
   size_t length;
   NbnsHeader *message;

   //Make sure the NBNS message was received from an IPv4 peer
   if(pseudoHeader->length != sizeof(Ipv4PseudoHeader))
   {
      return;
   }

   //Retrieve the length of the NBNS message
   length = netBufferGetLength(buffer) - offset;

   //Malformed NBNS message?
   if(length < sizeof(NbnsHeader))
   {
      return;
   }

   //Point to the NBNS message header
   message = netBufferAt(buffer, offset, length);
   //Malformed NBNS message?
   if(message == NULL)
   {
      return;
   }

   //Debug message
   TRACE_INFO("NBNS message received (%" PRIuSIZE " bytes)...\r\n", length);
   //Dump message
   dnsDumpMessage((DnsHeader *) message, length);

   //NBNS messages received with an opcode other than zero must be silently
   //ignored
   if(message->opcode != DNS_OPCODE_QUERY)
   {
      return;
   }

   //NBNS messages received with non-zero response codes must be silently
   //ignored
   if(message->rcode != DNS_RCODE_NOERROR)
   {
      return;
   }

   //NBNS query received?
   if(!message->qr)
   {
#if (NBNS_RESPONDER_SUPPORT == ENABLED)
      //Process incoming NBNS query message
      nbnsProcessQuery(interface, &pseudoHeader->ipv4Data,
         udpHeader, message, length);
#endif
   }
   //NBNS response received?
   else
   {
#if (NBNS_CLIENT_SUPPORT == ENABLED)
      //Process incoming NBNS response message
      nbnsProcessResponse(interface, &pseudoHeader->ipv4Data,
         udpHeader, message, length);
#endif
   }
}


/**
 * @brief Encode a NetBIOS name
 * @param[in] src Pointer to the name to encode
 * @param[out] dest Pointer to the encoded NetBIOS name
 * @return Length of the encoded NetBIOS name
 **/

/*@
   requires valid_read_string(src);
   requires \valid(dest+(0..33));
   requires strlen(src) < 15 ==> \separated(src+(0..strlen(src)),dest+(0..33));
   requires strlen(src) >= 15 ==> \separated(dest,src+strlen(src));
   terminates \true;
   exits \false;
   assigns dest[0..33] \from src[0..strlen(src)],indirect:src,indirect:dest;
   assigns \result \from \nothing;
   ensures \result == 34;
   ensures \initialized(dest+(0..33));
   ensures dest[0] == 32;
   ensures dest[31] == 'A' && dest[32] == 'A' && dest[33] == 0;
   ensures \forall integer k; 1 <= k <= 32 ==> 'A' <= dest[k] <= 'P';
   ensures \old(strlen(src)) == 1 && \old(src[0]) == '*' ==> dest[1]=='C' && dest[2]=='K';
   ensures \old(strlen(src)) == 1 && \old(src[0]) == '*' ==> (\forall integer k;3<=k<=32 ==> dest[k]=='A');
   ensures \old(strlen(src)) == 0 ==> (\forall integer k;0<=k<15 ==> dest[2*k+1]=='C' && dest[2*k+2]=='A');
*/
size_t nbnsEncodeName(const char_t *src, uint8_t *dest)
{
   size_t i;
   size_t j;
   char_t c;

   //Point to first byte of the output buffer
   j = 0;

   //NetBIOS names are 32-byte long
   dest[j++] = 32;

   //Broadcast NetBIOS name?
   if(osStrcmp(src, "*") == 0)
   {
      //Format Broadcast NetBIOS name
      dest[j++] = NBNS_ENCODE_H('*');
      dest[j++] = NBNS_ENCODE_L('*');

      //The '*' character (hexadecimal 2A) is followed by 15 bytes of
      //hexidecimal 00 (refer to RFC 1001, section 17.2)
      /*@
         loop invariant 1 <= i <= 15;
         loop invariant j == 2*i+1;
         loop invariant dest[0] == 32;
         loop invariant \initialized(dest+(0..j-1));
         loop invariant \forall integer k;1<=k<j ==> 'A'<=dest[k]<='P';
         loop invariant dest[1]=='C' && dest[2]=='K';
         loop invariant \forall integer k;3<=k<j ==> dest[k]=='A';
         loop assigns i,j,dest[3..30];
         loop variant 15-i;
      */
      for(i = 1; i < 15; i++)
      {
         dest[j++] = NBNS_ENCODE_H(0);
         dest[j++] = NBNS_ENCODE_L(0);
      }
   }
   else
   {
      //The 16 byte NetBIOS name is mapped into a 32 byte wide field using a
      //reversible, half-ASCII, biased encoding (refer to RFC 1001,
      //section 14.1)
      /*@
         loop invariant 0 <= i <= 15;
         loop invariant i <= strlen{Pre}(src);
         loop invariant i < 15 ==> \valid_read(src+i);
         loop invariant i < 15 ==> \initialized(src+i);
         loop invariant strlen{Pre}(src)<15 ==> (\forall integer k;0<=k<=strlen{Pre}(src) ==> src[k]==\at(src[k],Pre));
         loop invariant j == 2*i+1;
         loop invariant dest[0] == 32;
         loop invariant \initialized(dest+(0..j-1));
         loop invariant \forall integer k;1<=k<j ==> 'A'<=dest[k]<='P';
         loop assigns i,j,c,dest[1..30];
         loop variant 15-i;
      */
      for(i = 0; i < 15 && src[i] != '\0'; i++)
      {
         //Convert current character to uppercase
         c = osToupper(src[i]);

         //Each half-octet of the NetBIOS name is encoded into one byte of the
         //32 byte field. The first half octet is encoded into the first byte,
         //the second half-octet into the second byte, etc
         dest[j++] = NBNS_ENCODE_H(c);
         dest[j++] = NBNS_ENCODE_L(c);
      }

      //Pad NetBIOS name with space characters
      /*@
         loop invariant 0 <= i <= 15;
         loop invariant j == 2*i+1;
         loop invariant dest[0] == 32;
         loop invariant \initialized(dest+(0..j-1));
         loop invariant \forall integer k;1<=k<j ==> 'A'<=dest[k]<='P';
         loop invariant strlen{Pre}(src)==0 ==> (\forall integer k;0<=k<i ==> dest[2*k+1]=='C' && dest[2*k+2]=='A');
         loop assigns i,j,dest[1..30];
         loop variant 15-i;
      */
      for(; i < 15; i++)
      {
         dest[j++] = NBNS_ENCODE_H(' ');
         dest[j++] = NBNS_ENCODE_L(' ');
      }
   }

   //The 16th character is the NetBIOS suffix
   dest[j++] = NBNS_ENCODE_H(0);
   dest[j++] = NBNS_ENCODE_L(0);

   //Terminate the NetBIOS name with a zero length count
   dest[j++] = 0;

   //Return the length of the encoded NetBIOS name
   return j;
}


/**
 * @brief Decode a NetBIOS name
 * @param[in] message Pointer to the NBNS message
 * @param[in] length Length of the NBNS message
 * @param[in] pos Offset of the name to decode
 * @param[out] dest Pointer to the decoded name (optional)
 * @return The position of the resource record that immediately follows the
 *   NetBIOS name
 **/

/*@
   requires (size_t)(pos + 34) < length ==> \object_pointer((const uint8_t *)message);
   //Only a wrapped guard that admits the scan is excluded; early errors are retained.
   requires (size_t)(pos + 34) < length ==> pos <= SIZE_MAX - 34;
   requires (size_t)(pos + 34) < length ==> \valid_read((const uint8_t *)message + (pos .. pos+33));
   requires (size_t)(pos + 34) < length ==> \initialized((const uint8_t *)message + (pos .. pos+33));
   requires (size_t)(pos + 34) < length && dest != \null ==> \valid(dest + (0 .. 15));
   terminates \true;
   exits \false;
   ensures \result == 0 || \result == \old(pos) + 34;
   ensures \result != 0 ==> \result < length;
   ensures \result != 0 && dest != \null ==> (\exists integer k; 0 <= k <= 15 && \initialized(dest + (0 .. k)) && dest[k] == 0);
   behavior skipped:
      assumes (size_t)(pos + 34) >= length;
      assigns \result \from indirect:length, indirect:pos;
      ensures \result == 0;
   behavior scan_only:
      assumes (size_t)(pos + 34) < length && dest == \null;
      assigns \result \from ((const uint8_t *)message)[pos .. pos+33], pos, indirect:message, indirect:length, indirect:dest, indirect:pos, indirect:((const uint8_t *)message)[pos .. pos+33];
   behavior decode:
      assumes (size_t)(pos + 34) < length && dest != \null;
      assigns dest[0 .. 15] \from dest[0 .. 15], ((const uint8_t *)message)[pos .. pos+33], indirect:message, indirect:pos, indirect:length, indirect:dest, indirect:((const uint8_t *)message)[pos .. pos+33];
      assigns \result \from ((const uint8_t *)message)[pos .. pos+33], pos, indirect:message, indirect:length, indirect:dest, indirect:pos, indirect:((const uint8_t *)message)[pos .. pos+33];
   complete behaviors;
   disjoint behaviors;
*/
size_t nbnsParseName(const NbnsHeader *message, size_t length, size_t pos,
   char_t *dest)
{
   size_t i;
   size_t n;
   char_t c;

   //Cast the input NBNS message to byte array
   uint8_t *src = (uint8_t *) message;

   //Malformed NBNS message?
   if((pos + 34) >= length)
   {
      return 0;
   }

   //Retrieve the length of the first label
   n = src[pos++];

   //NetBIOS names must be 32-byte long
   if(n != 32)
   {
      return 0;
   }

   //The 16 byte NetBIOS name is mapped into a 32 byte wide field using a
   //reversible, half-ASCII, biased encoding (refer to RFC 1001, section 14.1)
   /*@
      loop invariant 0 <= i <= 15;
      loop invariant pos == \at(pos,Pre) + 1 + 2*i;
      loop invariant \initialized(&i) && \initialized(&pos) && \initialized(&dest) && \initialized(&src);
      loop invariant \at(pos,Pre) <= SIZE_MAX - 34;
      loop invariant \initialized(src + (\at(pos,Pre) .. \at(pos,Pre)+33));
      loop invariant \at(dest,Pre) == \null ==> dest == \null;
      loop invariant \at(dest,Pre) != \null ==> dest == \at(dest,Pre)+i;
      loop invariant \at(dest,Pre) != \null ==> \initialized(\at(dest,Pre) + (0 .. i-1));
      for skipped, scan_only: loop assigns i, pos, c, dest;
      for decode: loop assigns i, pos, c, dest, \at(dest,Pre)[0 .. 15];
      loop variant 15-i;
   */
   for(i = 0; i < 15; i++)
   {
      //The NetBIOS name is represented as a sequence of 32 ASCII, upper-case
      //characters from the set {A,B,C...N,O,P}
      if(src[pos] < 'A' || src[pos + 1] < 'A' ||
         src[pos] > 'P' || src[pos + 1] > 'P')
      {
         return 0;
      }

      //Each half-octet of the NetBIOS name is encoded into one byte of the
      //32 byte field. The first half octet is encoded into the first byte,
      //the second half-octet into the second byte, etc
      c = ((src[pos] - 'A') << 4) | (src[pos + 1] - 'A');

      //Padding character found?
      if(c == ' ')
      {
         break;
      }

      //Save current ASCII character
      if(dest != NULL)
      {
         *(dest++) = c;
      }

      //Advance data pointer
      pos += 2;
   }

   //Skip padding characters
   /*@
      loop invariant 0 <= i <= 16;
      loop invariant pos == \at(pos,Pre) + 1 + 2*i;
      loop invariant \initialized(&i) && \initialized(&pos);
      loop assigns i, pos;
      loop variant 16-i;
   */
   for(; i < 16; i++)
   {
      //Make sure the nibbles are valid
      if(src[pos] < 'A' || src[pos + 1] < 'A' ||
         src[pos] > 'P' || src[pos + 1] > 'P')
      {
         return 0;
      }

      //Advance data pointer
      pos += 2;
   }

   //Retrieve the length of the next label
   n = src[pos++];

   //NetBIOS names are terminated with a zero length count
   if(n != 0)
   {
      return 0;
   }

   //Properly terminate the string
   if(dest != NULL)
   {
      *(dest++) = '\0';
   }

   //Return the position of the resource record that is immediately following
   //the NetBIOS name
   return pos;
}


/**
 * @brief Compare NetBIOS names
 * @param[in] message Pointer to the NBNS message
 * @param[in] length Length of the NBNS message
 * @param[in] pos Offset of the encoded domain name
 * @param[in] name NULL-terminated string that holds a domain name
 * @return TRUE if the NetBIOS names match, else FALSE
 **/

/*@
   requires (size_t)(pos + 34) < length ==> \object_pointer((const uint8_t *)message);
   requires (size_t)(pos + 34) < length ==> pos <= SIZE_MAX - 34;
   requires (size_t)(pos + 34) < length ==> \valid_read((const uint8_t *)message + (pos .. pos+33));
   requires (size_t)(pos + 34) < length ==> \initialized((const uint8_t *)message + (pos .. pos+33));
   //Read the initialized reference prefix through NUL, or all fifteen bytes when no NUL appears.
   requires (size_t)(pos + 34) < length && (((const uint8_t *)message)[pos] == 32 && 'A' <= ((const uint8_t *)message)[pos+1] <= 'P' && 'A' <= ((const uint8_t *)message)[pos+2] <= 'P') ==> (\forall integer k; 0 <= k < 15 && (\forall integer j; 0 <= j < k ==> name[j] != 0) ==> \valid_read(name+k) && \initialized(name+k));
   terminates \true;
   exits \false;
   ensures \result == FALSE || \result == TRUE;
   behavior skipped:
      assumes (size_t)(pos + 34) >= length;
      assigns \result \from indirect:length, indirect:pos;
      ensures \result == FALSE;
   behavior scan:
      assumes (size_t)(pos + 34) < length;
      assigns \result \from indirect:message, indirect:length, indirect:pos, indirect:name,
         indirect:((const uint8_t *)message)[pos .. pos+33], indirect:name[0 .. 14];
   complete behaviors;
   disjoint behaviors;
*/
bool_t nbnsCompareName(const NbnsHeader *message, size_t length, size_t pos,
   const char_t *name)
{
   size_t i;
   size_t n;
   char_t c;

   //Cast the input NBNS message to byte array
   uint8_t *src = (uint8_t *) message;

   //Malformed NBNS message?
   if((pos + 34) >= length)
   {
      return FALSE;
   }

   //Retrieve the length of the first label
   n = src[pos++];

   //NetBIOS names must be 32-byte long
   if(n != 32)
   {
      return FALSE;
   }

   //The 16 byte NetBIOS name is mapped into a 32 byte wide field using a
   //reversible, half-ASCII, biased encoding (refer to RFC 1001, section 14.1)
   /*@
      loop invariant 0 <= i <= 15;
      loop invariant pos == \at(pos,Pre) + 1 + 2*i;
      loop invariant \forall integer k; 0 <= k < i ==> \at(name,Pre)[k] != 0;
      loop invariant name == \at(name,Pre) + i;
      loop invariant \initialized(&i) && \initialized(&pos) && \initialized(&name) && \initialized(&src);
      loop invariant \at(pos,Pre) <= SIZE_MAX - 34;
      loop invariant i > 0 ==> ('A' <= src[\at(pos,Pre)+1] <= 'P' && 'A' <= src[\at(pos,Pre)+2] <= 'P');
      loop assigns i, pos, c, name;
      loop variant 15-i;
   */
   for(i = 0; i < 15; i++)
   {
      //The NetBIOS name is represented as a sequence of 32 ASCII, upper-case
      //characters from the set {A,B,C...N,O,P}
      if(src[pos] < 'A' || src[pos + 1] < 'A' ||
         src[pos] > 'P' || src[pos + 1] > 'P')
      {
         return FALSE;
      }

      //Each half-octet of the NetBIOS name is encoded into one byte of the
      //32 byte field. The first half octet is encoded into the first byte,
      //the second half-octet into the second byte, etc
      c = ((src[pos] - 'A') << 4) | (src[pos + 1] - 'A');

      //Padding character found?
      if(c == ' ' && *name == '\0')
      {
         break;
      }

      //The NetBIOS name is longer than the reference name (any character
      //following the end of the reference name must be a padding character)
      if(*name == '\0')
      {
         return FALSE;
      }

      //Perform case insensitive comparison
      if(osToupper(c) != osToupper(*name))
      {
         return FALSE;
      }

      //Advance data pointer
      pos += 2;
      name++;
   }

   //Skip padding characters
   /*@
      loop invariant 0 <= i <= 16;
      loop invariant pos == \at(pos,Pre) + 1 + 2*i;
      loop invariant \initialized(&i) && \initialized(&pos);
      loop assigns i, pos;
      loop variant 16-i;
   */
   for(; i < 16; i++)
   {
      //Make sure the nibbles are valid
      if(src[pos] < 'A' || src[pos + 1] < 'A' ||
         src[pos] > 'P' || src[pos + 1] > 'P')
      {
         return FALSE;
      }

      //Advance data pointer
      pos += 2;
   }

   //Retrieve the length of the next label
   n = src[pos];

   //NetBIOS names are terminated with a zero length count
   if(n != 0)
   {
      return FALSE;
   }

   //The NetBIOS names match
   return TRUE;
}

#endif
#endif
