/**
 * @file nbns_common.h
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

#ifndef _NBNS_COMMON_H
#define _NBNS_COMMON_H

//Dependencies
#include "core/net.h"
#include "dns/dns_common.h"

//Default resource record TTL (cache lifetime)
#ifndef NBNS_DEFAULT_RESOURCE_RECORD_TTL
   #define NBNS_DEFAULT_RESOURCE_RECORD_TTL 120
#elif (NBNS_DEFAULT_RESOURCE_RECORD_TTL < 1)
   #error NBNS_DEFAULT_RESOURCE_RECORD_TTL parameter is not valid
#endif

//NBNS port number
#define NBNS_PORT 137

//Macro definition
#define NBNS_ENCODE_H(c) ('A' + (((c) >> 4) & 0x0F))
#define NBNS_ENCODE_L(c) ('A' + ((c) & 0x0F))

//C++ guard
#ifdef __cplusplus
extern "C" {
#endif


/**
 * @brief NBNS flags
 **/

typedef enum
{
   NBNS_FLAG_ONT       = 0x6000, ///<Owner node type
   NBNS_FLAG_ONT_BNODE = 0x0000, ///<Owner node type (B node)
   NBNS_FLAG_ONT_PNODE = 0x2000, ///<Owner node type (P node)
   NBNS_FLAG_ONT_MNODE = 0x4000, ///<Owner node type (M node)
   NBNS_FLAG_G         = 0x8000  ///<Group name flag
} NbnsFlags;


/**
 * @brief NBNS name flags
 **/

typedef enum
{
   NBNS_NAME_FLAG_PRM       = 0x0200, ///<Permanent name flag
   NBNS_NAME_FLAG_ACT       = 0x0400, ///<Active name flag
   NBNS_NAME_FLAG_CNF       = 0x0800, ///<Conflict flag
   NBNS_NAME_FLAG_DRG       = 0x1000, ///<Deregister flag
   NBNS_NAME_FLAG_ONT       = 0x6000, ///<Owner node type
   NBNS_NAME_FLAG_ONT_BNODE = 0x0000, ///<Owner node type (B node)
   NBNS_NAME_FLAG_ONT_PNODE = 0x2000, ///<Owner node type (P node)
   NBNS_NAME_FLAG_ONT_MNODE = 0x4000, ///<Owner node type (M node)
   NBNS_NAME_FLAG_G         = 0x8000  ///<Group name flag
} NbnsNameFlags;


//CC-RX, CodeWarrior or Win32 compiler?
#if defined(__CCRX__)
   #pragma pack
#elif defined(__CWCC__) || defined(_WIN32)
   #pragma pack(push, 1)
#endif


/**
 * @brief NBNS message header
 **/

typedef __packed_struct
{
   uint16_t id;         //0-1
#if defined(_CPU_BIG_ENDIAN) && !defined(__ICCRX__)
   uint8_t qr : 1;      //2
   uint8_t opcode : 4;
   uint8_t aa : 1;
   uint8_t tc : 1;
   uint8_t rd : 1;
   uint8_t ra : 1;      //3
   uint8_t z : 2;
   uint8_t b : 1;
   uint8_t rcode : 4;
#else
   uint8_t rd : 1;      //2
   uint8_t tc : 1;
   uint8_t aa : 1;
   uint8_t opcode : 4;
   uint8_t qr : 1;
   uint8_t rcode : 4;   //3
   uint8_t b : 1;
   uint8_t z : 2;
   uint8_t ra : 1;
#endif
   uint16_t qdcount;    //4-5
   uint16_t ancount;    //6-7
   uint16_t nscount;    //8-9
   uint16_t arcount;    //10-11
   uint8_t questions[]; //12
} NbnsHeader;


/**
 * @brief Address entry
 **/

typedef __packed_struct
{
   uint16_t flags;
   Ipv4Addr addr;
} NbnsAddrEntry;


/**
 * @brief Node name entry
 **/

typedef __packed_struct
{
   uint8_t name[16];
   uint16_t flags;
} NbnsNodeNameEntry;


/**
 * @brief Node name array
 **/

typedef __packed_struct
{
   uint8_t numNames;
   NbnsNodeNameEntry names[];
} NbnsNodeNameArray;


/**
 * @brief Statistics
 **/

typedef __packed_struct
{
   MacAddr unitId;
   uint8_t jumpers;
   uint8_t testResult;
   uint16_t versionNumber;
   uint16_t periodOfStatistics;
   uint16_t numberOfCrcs;
   uint16_t numberAlignmentErrors;
   uint16_t numberOfCollisions;
   uint16_t numberSendAborts;
   uint32_t numberGoodSends;
   uint32_t numberGoodReceives;
   uint16_t numberRetransmits;
   uint16_t numberNoResourceConditions;
   uint16_t numberFreeCommandBlocks;
   uint16_t totalNumberCommandBlocks;
   uint16_t maxTotalNumberCommandBlocks;
   uint16_t numberPendingSessions;
   uint16_t maxNumberPendingSessions;
   uint16_t maxTotalSessionsPossible;
   uint16_t sessionDataPacketSize;
} NbnsStatistics;


//CC-RX, CodeWarrior or Win32 compiler?
#if defined(__CCRX__)
   #pragma unpack
#elif defined(__CWCC__) || defined(_WIN32)
   #pragma pack(pop)
#endif

//NBNS related functions
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \false;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t nbnsInit(NetInterface *interface);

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
   void *param);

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
size_t nbnsEncodeName(const char_t *src, uint8_t *dest);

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
   char_t *dest);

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
   const char_t *name);

//C++ guard
#ifdef __cplusplus
}
#endif

#endif
