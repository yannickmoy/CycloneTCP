/**
 * @file tcp_misc.h
 * @brief Helper functions for TCP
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

#ifndef _TCP_MISC_H
#define _TCP_MISC_H

//Dependencies
#include "core/tcp.h"

//C++ guard
#ifdef __cplusplus
extern "C" {
#endif

//TCP related functions
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t tcpSendSegment(Socket *socket, uint8_t flags, uint32_t seqNum,
   uint32_t ackNum, size_t length, bool_t addToQueue);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t tcpSendResetSegment(Socket *socket, uint32_t seqNum);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t tcpRejectSegment(NetInterface *interface,
   const IpPseudoHeader *pseudoHeader, const TcpHeader *segment, size_t length);

error_t tcpAddOption(TcpHeader *segment, uint8_t kind, const void *value,
   uint8_t length);

/*@
   requires \valid_read(segment);
   requires \valid_read((const uint8_t *)segment+(0 .. sizeof(TcpHeader)-1));
   requires \initialized((const uint8_t *)segment+(0 .. sizeof(TcpHeader)-1));
   requires segment->dataOffset>sizeof(TcpHeader)/4 ==> \valid_read(segment->options+(0 .. segment->dataOffset*4-sizeof(TcpHeader)-1));
   requires segment->dataOffset>sizeof(TcpHeader)/4 ==> \initialized(segment->options+(0 .. segment->dataOffset*4-sizeof(TcpHeader)-1));
   terminates \true;
   exits \false;
   behavior short:
      assumes segment->dataOffset<=sizeof(TcpHeader)/4;
      assigns \result \from indirect:segment,indirect:segment->dataOffset;
      ensures \result==\null;
   behavior parse:
      assumes segment->dataOffset>sizeof(TcpHeader)/4;
      assigns \result \from segment,segment->options[0 .. segment->dataOffset*4-sizeof(TcpHeader)-1],indirect:segment,indirect:segment->dataOffset,indirect:segment->options[0 .. segment->dataOffset*4-sizeof(TcpHeader)-1],indirect:kind;
      ensures \result==\null || \valid_read(\result);
      ensures \result==\null || \valid_read((const uint8_t *)\result+(0 .. 1));
      ensures \result==\null || \initialized((const uint8_t *)\result+(0 .. 1));
      ensures \result!=\null ==> (\exists integer j; 0<=j && j+2<=segment->dataOffset*4-sizeof(TcpHeader) && (const uint8_t *)\result==segment->options+j && segment->options[j]==kind && kind!=TCP_OPTION_END && kind!=TCP_OPTION_NOP && segment->options[j+1]>=2 && j+segment->options[j+1]<=segment->dataOffset*4-sizeof(TcpHeader));
      ensures kind==TCP_OPTION_END || kind==TCP_OPTION_NOP ==> \result==\null;
      ensures segment->options[0]==TCP_OPTION_END ==> \result==\null;
      ensures segment->options[0]!=TCP_OPTION_END && segment->options[0]!=TCP_OPTION_NOP && (segment->options[1]<2 || segment->options[1]>segment->dataOffset*4-sizeof(TcpHeader)) ==> \result==\null;
      ensures segment->options[0]==kind && kind!=TCP_OPTION_END && kind!=TCP_OPTION_NOP && 2<=segment->options[1]<=segment->dataOffset*4-sizeof(TcpHeader) ==> (const uint8_t *)\result==&segment->options[0];
   complete behaviors;
   disjoint behaviors;
*/
const TcpOption *tcpGetOption(const TcpHeader *segment, uint8_t kind);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
uint32_t tcpGenerateInitialSeqNum(Socket *socket);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t tcpCheckSeqNum(Socket *socket, const TcpHeader *segment, size_t length);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t tcpCheckSyn(Socket *socket, const TcpHeader *segment, size_t length);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t tcpCheckAck(Socket *socket, const TcpHeader *segment, size_t length);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
bool_t tcpIsDuplicateSyn(Socket *socket, const IpPseudoHeader *pseudoHeader,
   const TcpHeader *segment);

bool_t tcpIsDuplicateAck(Socket *socket, const TcpHeader *segment,
   size_t length);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void tcpFastRetransmit(Socket *socket);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void tcpFastRecovery(Socket *socket, const TcpHeader *segment, uint32_t n);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void tcpFastLossRecovery(Socket *socket, const TcpHeader *segment);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void tcpProcessSegmentData(Socket *socket, const TcpHeader *segment,
   const NetBuffer *buffer, size_t offset, size_t length);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void tcpDeleteControlBlock(Socket *socket);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void tcpUpdateRetransmitQueue(Socket *socket);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void tcpFlushRetransmitQueue(Socket *socket);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void tcpFlushSynQueue(Socket *socket);

/*@
#if (TCP_WINDOW_SCALE_SUPPORT == ENABLED)
   requires \valid_read(&socket->rxBufferSize);
   requires \initialized(&socket->rxBufferSize);
   requires \valid(&socket->rcvWndShift);
#endif
   terminates \true;
   exits \false;
#if (TCP_WINDOW_SCALE_SUPPORT == ENABLED)
   assigns socket->rcvWndShift \from socket->rxBufferSize,indirect:socket->rxBufferSize,indirect:socket;
   ensures 0 <= socket->rcvWndShift <= 16;
   ensures ((uint32_t)\old(socket->rxBufferSize) >> socket->rcvWndShift) <= UINT16_MAX;
   ensures socket->rcvWndShift > 0 ==> ((uint32_t)\old(socket->rxBufferSize) >> (socket->rcvWndShift-1)) > UINT16_MAX;
   ensures \initialized(&socket->rcvWndShift);
#else
   assigns \nothing;
#endif
*/
void tcpComputeWindowScaleFactor(Socket *socket);

void tcpUpdateSackBlocks(Socket *socket, uint32_t *leftEdge, uint32_t *rightEdge);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void tcpUpdateSendWindow(Socket *socket, const TcpHeader *segment);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void tcpUpdateReceiveWindow(Socket *socket);
#if defined(_OS_PORT_NONE_H)
/*@
   requires \valid(socket);
   requires \initialized(&systemTicks);
   terminates \true;
   exits \false;
   assigns socket->wndProbeCount \from indirect:socket;
   assigns socket->wndProbeInterval \from indirect:socket;
   assigns socket->persistTimer.startTime \from systemTicks,indirect:socket;
   assigns socket->persistTimer.interval \from indirect:socket;
   assigns socket->persistTimer.running \from indirect:socket;
   ensures socket->wndProbeCount == 0;
   ensures \initialized(&socket->wndProbeCount);
   ensures socket->wndProbeInterval == TCP_DEFAULT_PROBE_INTERVAL;
   ensures \initialized(&socket->wndProbeInterval);
   ensures \initialized(&socket->persistTimer.startTime);
   ensures socket->persistTimer.interval == TCP_DEFAULT_PROBE_INTERVAL;
   ensures \initialized(&socket->persistTimer.interval);
   ensures socket->persistTimer.running == TRUE;
   ensures \initialized(&socket->persistTimer.running);
*/
#endif
void tcpStartPersistTimer(Socket *socket);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
bool_t tcpComputeRto(Socket *socket);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t tcpRetransmitSegment(Socket *socket);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t tcpNagleAlgo(Socket *socket, uint_t flags);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void tcpChangeState(Socket *socket, TcpState newState);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void tcpUpdateEvents(Socket *socket);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
uint_t tcpWaitForEvents(Socket *socket, uint_t eventMask, systime_t timeout);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void tcpWriteTxBuffer(Socket *socket, uint32_t seqNum,
   const uint8_t *data, size_t length);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t tcpReadTxBuffer(Socket *socket, uint32_t seqNum,
   NetBuffer *buffer, size_t length);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void tcpWriteRxBuffer(Socket *socket, uint32_t seqNum,
   const NetBuffer *data, size_t dataOffset, size_t length);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void tcpReadRxBuffer(Socket *socket, uint32_t seqNum, uint8_t *data,
   size_t length);

void tcpDumpHeader(const TcpHeader *segment, size_t length, uint32_t iss,
   uint32_t irs);

//C++ guard
#ifdef __cplusplus
}
#endif

#endif
