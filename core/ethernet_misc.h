/**
 * @file ethernet_misc.h
 * @brief Helper functions for Ethernet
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

#ifndef _ETHERNET_MISC_H
#define _ETHERNET_MISC_H

//Dependencies
#include "core/net.h"
#include "core/ethernet.h"

//C++ guard
#ifdef __cplusplus
extern "C" {
#endif

//Ethernet related functions
/*@
 requires \valid_read(length);
 requires \initialized(length);
 requires *length<(ETH_MIN_FRAME_SIZE-ETH_CRC_SIZE) ==> \valid_read(&buffer->chunkCount) && \valid_read(&buffer->maxChunkCount);
 requires *length<(ETH_MIN_FRAME_SIZE-ETH_CRC_SIZE) ==> \initialized(&buffer->chunkCount) && \initialized(&buffer->maxChunkCount);
 requires (*length<(ETH_MIN_FRAME_SIZE-ETH_CRC_SIZE) && buffer->chunkCount<buffer->maxChunkCount) ==> \valid(length) && \valid(&buffer->chunkCount);
 requires (*length<(ETH_MIN_FRAME_SIZE-ETH_CRC_SIZE) && buffer->chunkCount<buffer->maxChunkCount) ==> \valid(&buffer->chunk[buffer->chunkCount].address) && \valid(&buffer->chunk[buffer->chunkCount].length) && \valid(&buffer->chunk[buffer->chunkCount].size);
 requires (*length<(ETH_MIN_FRAME_SIZE-ETH_CRC_SIZE) && buffer->chunkCount<buffer->maxChunkCount) ==> \separated(length,&buffer->chunkCount);
 requires (*length<(ETH_MIN_FRAME_SIZE-ETH_CRC_SIZE) && buffer->chunkCount<buffer->maxChunkCount) ==> \separated(length,&buffer->chunk[buffer->chunkCount].address);
 requires (*length<(ETH_MIN_FRAME_SIZE-ETH_CRC_SIZE) && buffer->chunkCount<buffer->maxChunkCount) ==> \separated(length,&buffer->chunk[buffer->chunkCount].length);
 requires (*length<(ETH_MIN_FRAME_SIZE-ETH_CRC_SIZE) && buffer->chunkCount<buffer->maxChunkCount) ==> \separated(length,&buffer->chunk[buffer->chunkCount].size);
 terminates \true;
 exits \false;
 behavior sufficient:
  assumes !(*length<(ETH_MIN_FRAME_SIZE-ETH_CRC_SIZE));
  assigns \result \from indirect:length,indirect:*length;
  ensures \result==NO_ERROR;
 behavior full:
  assumes *length<(ETH_MIN_FRAME_SIZE-ETH_CRC_SIZE);
  assumes buffer->chunkCount>=buffer->maxChunkCount;
  assigns \result \from indirect:length,indirect:*length,indirect:buffer,indirect:buffer->chunkCount,indirect:buffer->maxChunkCount;
  ensures \result==ERROR_FAILURE;
 behavior padded:
  assumes (*length<(ETH_MIN_FRAME_SIZE-ETH_CRC_SIZE) && buffer->chunkCount<buffer->maxChunkCount);
  assigns \result \from indirect:length,indirect:*length,indirect:buffer,indirect:buffer->chunkCount,indirect:buffer->maxChunkCount;
  assigns *length \from *length,indirect:length,indirect:*length,indirect:buffer,indirect:buffer->chunkCount,indirect:buffer->maxChunkCount;
  assigns buffer->chunkCount \from buffer->chunkCount,indirect:length,indirect:*length,indirect:buffer,indirect:buffer->chunkCount,indirect:buffer->maxChunkCount;
  assigns buffer->chunk[buffer->chunkCount].address \from indirect:length,indirect:*length,indirect:buffer,indirect:buffer->chunkCount,indirect:buffer->maxChunkCount;
  assigns buffer->chunk[buffer->chunkCount].length \from *length,indirect:length,indirect:*length,indirect:buffer,indirect:buffer->chunkCount,indirect:buffer->maxChunkCount;
  assigns buffer->chunk[buffer->chunkCount].size \from indirect:length,indirect:*length,indirect:buffer,indirect:buffer->chunkCount,indirect:buffer->maxChunkCount;
  ensures \result==NO_ERROR;
  ensures *length==ETH_MIN_FRAME_SIZE-ETH_CRC_SIZE;
  ensures buffer->chunkCount==\old(buffer->chunkCount)+1;
  ensures buffer->chunk[\old(buffer->chunkCount)].length==ETH_MIN_FRAME_SIZE-ETH_CRC_SIZE-\old(*length);
  ensures buffer->chunk[\old(buffer->chunkCount)].size==0;
  ensures \initialized(length) && \initialized(&buffer->chunkCount);
  ensures \initialized(&buffer->chunk[\old(buffer->chunkCount)].address) && \initialized(&buffer->chunk[\old(buffer->chunkCount)].length) && \initialized(&buffer->chunk[\old(buffer->chunkCount)].size);
 complete behaviors;
 disjoint behaviors;
*/
error_t ethPadFrame(NetBuffer *buffer, size_t *length);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t ethEncodeVlanTag(NetBuffer *buffer, size_t *offset, uint16_t vlanId,
   int8_t vlanPcp, int8_t vlanDei, uint16_t type);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t ethDecodeVlanTag(const uint8_t *frame, size_t length, uint16_t *vlanId,
   uint16_t *type);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t ethCheckDestAddr(NetInterface *interface, const MacAddr *macAddr);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
bool_t ethTrapIgmpPacket(EthHeader *header, uint8_t *data, size_t length);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void ethUpdateInStats(NetInterface *interface, const MacAddr *destMacAddr);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void ethUpdateOutStats(NetInterface *interface, const MacAddr *destMacAddr,
   size_t length);

/*@
#if (NET_IF_STATS_SUPPORT == ENABLED)
 requires (error==ERROR_INVALID_ADDRESS || error==ERROR_WRONG_IDENTIFIER) ==> \valid(&interface->ifStats.inDiscards);
 requires (error==ERROR_INVALID_ADDRESS || error==ERROR_WRONG_IDENTIFIER) ==> \initialized(&interface->ifStats.inDiscards);
 requires (error==ERROR_INVALID_LENGTH || error==ERROR_WRONG_CHECKSUM) ==> \valid(&interface->ifStats.inErrors);
 requires (error==ERROR_INVALID_LENGTH || error==ERROR_WRONG_CHECKSUM) ==> \initialized(&interface->ifStats.inErrors);
 requires error==ERROR_INVALID_PROTOCOL ==> \valid(&interface->ifStats.inUnknownProtos);
 requires error==ERROR_INVALID_PROTOCOL ==> \initialized(&interface->ifStats.inUnknownProtos);
 terminates \true;
 exits \false;
 behavior ignored:
  assumes !((error==ERROR_INVALID_ADDRESS || error==ERROR_WRONG_IDENTIFIER)) && !((error==ERROR_INVALID_LENGTH || error==ERROR_WRONG_CHECKSUM)) && !(error==ERROR_INVALID_PROTOCOL);
  assigns \nothing;
 behavior discards:
  assumes (error==ERROR_INVALID_ADDRESS || error==ERROR_WRONG_IDENTIFIER);
  assigns interface->ifStats.inDiscards \from interface->ifStats.inDiscards,indirect:interface,indirect:error;
  ensures interface->ifStats.inDiscards==(uint32_t)(\old(interface->ifStats.inDiscards)+1);
  ensures \initialized(&interface->ifStats.inDiscards);
 behavior errors:
  assumes (error==ERROR_INVALID_LENGTH || error==ERROR_WRONG_CHECKSUM);
  assigns interface->ifStats.inErrors \from interface->ifStats.inErrors,indirect:interface,indirect:error;
  ensures interface->ifStats.inErrors==(uint32_t)(\old(interface->ifStats.inErrors)+1);
  ensures \initialized(&interface->ifStats.inErrors);
 behavior unknown:
  assumes error==ERROR_INVALID_PROTOCOL;
  assigns interface->ifStats.inUnknownProtos \from interface->ifStats.inUnknownProtos,indirect:interface,indirect:error;
  ensures interface->ifStats.inUnknownProtos==(uint32_t)(\old(interface->ifStats.inUnknownProtos)+1);
  ensures \initialized(&interface->ifStats.inUnknownProtos);
 complete behaviors;
 disjoint behaviors;
#else
 terminates \false;
 exits \true;
 //Disabled statistics profile has not been registered as a proof.
#endif
*/
void ethUpdateErrorStats(NetInterface *interface, error_t error);

/*@
   requires \valid_read((const uint8_t *)data + (0 .. (length <= UINT_MAX ? length : (integer)UINT_MAX+1)-1));
   requires \initialized((const uint8_t *)data + (0 .. (length <= UINT_MAX ? length : (integer)UINT_MAX+1)-1));
   terminates length <= UINT_MAX;
   exits \false;
   ensures length == 0 ==> \result == 0;
*/
uint32_t ethCalcCrc(const void *data, size_t length);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \false;
   assigns \nothing;
*/
uint32_t ethCalcCrcEx(const NetBuffer *buffer, size_t offset, size_t length);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \false;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t ethCheckCrc(NetInterface *interface, const uint8_t *frame,
   size_t length);

//C++ guard
#ifdef __cplusplus
}
#endif

#endif
