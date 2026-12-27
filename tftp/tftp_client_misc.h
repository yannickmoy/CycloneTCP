/**
 * @file tftp_client_misc.h
 * @brief Helper functions for TFTP client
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

#ifndef _TFTP_CLIENT_MISC_H
#define _TFTP_CLIENT_MISC_H

//Dependencies
#include "core/net.h"
#include "tftp/tftp_client.h"

//C++ guard
#ifdef __cplusplus
extern "C" {
#endif

//TFTP client related functions
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t tftpClientOpenConnection(TftpClientContext *context);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void tftpClientCloseConnection(TftpClientContext *context);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t tftpClientProcessEvents(TftpClientContext *context);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void tftpClientProcessPacket(TftpClientContext *context,
   const IpAddr *srcIpAddr, uint16_t srcPort);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void tftpClientProcessDataPacket(TftpClientContext *context,
   uint16_t srcPort, const TftpDataPacket *dataPacket, size_t length);

/*@
 logic integer tftpAckHostBlock(uint16_t raw) = (uint16_t) SWAPINT16(raw);
 predicate tftpAckNeedsBlock{L}(TftpClientContext *c,uint16_t port,size_t length) =
  length>=sizeof(TftpAckPacket) && (c->state==TFTP_CLIENT_STATE_WRQ || ((c->state==TFTP_CLIENT_STATE_DATA || c->state==TFTP_CLIENT_STATE_LAST_DATA) && port==c->serverTid));
 predicate tftpAckAccepted{L}(TftpClientContext *c,uint16_t port,TftpAckPacket *packet,size_t length) =
  tftpAckNeedsBlock(c,port,length) && tftpAckHostBlock(packet->block)==c->block;
*/
/*@
#if !defined(_CPU_BIG_ENDIAN) && !defined(TFTP_TRACE_LEVEL)
 requires length>=sizeof(TftpAckPacket) ==> \valid_read(&context->state);
 requires length>=sizeof(TftpAckPacket) ==> \initialized(&context->state);
 requires length>=sizeof(TftpAckPacket) && (context->state==TFTP_CLIENT_STATE_DATA || context->state==TFTP_CLIENT_STATE_LAST_DATA) ==> \valid_read(&context->serverTid);
 requires length>=sizeof(TftpAckPacket) && (context->state==TFTP_CLIENT_STATE_DATA || context->state==TFTP_CLIENT_STATE_LAST_DATA) ==> \initialized(&context->serverTid);
 requires tftpAckNeedsBlock(context,srcPort,length) ==> \valid_read(&context->block) && \valid_read(&ackPacket->block);
 requires tftpAckNeedsBlock(context,srcPort,length) ==> \initialized(&context->block) && \initialized(&ackPacket->block);
 requires tftpAckAccepted(context,srcPort,ackPacket,length) ==> \valid(&context->state) && \valid(&context->outDataLen);
 requires tftpAckAccepted(context,srcPort,ackPacket,length) && context->state==TFTP_CLIENT_STATE_WRQ ==> \valid(&context->serverTid);
 terminates \true;
 exits \false;
 behavior ignored:
  assumes !tftpAckAccepted(context,srcPort,ackPacket,length);
  assigns \nothing;
 behavior wrq:
  assumes tftpAckAccepted(context,srcPort,ackPacket,length) && context->state==TFTP_CLIENT_STATE_WRQ;
  assigns context->state,context->outDataLen \from indirect:context,indirect:context->state,indirect:context->block,indirect:ackPacket,indirect:ackPacket->block,indirect:length;
  assigns context->serverTid \from srcPort,indirect:context,indirect:context->state,indirect:context->block,indirect:ackPacket,indirect:ackPacket->block,indirect:length;
  ensures context->state==TFTP_CLIENT_STATE_ACK && context->outDataLen==0 && context->serverTid==srcPort;
  ensures \initialized(&context->state) && \initialized(&context->outDataLen) && \initialized(&context->serverTid);
 behavior data:
  assumes tftpAckAccepted(context,srcPort,ackPacket,length) && (context->state==TFTP_CLIENT_STATE_DATA || context->state==TFTP_CLIENT_STATE_LAST_DATA);
  assigns context->state \from context->state,indirect:context,indirect:context->state,indirect:context->serverTid,indirect:srcPort,indirect:context->block,indirect:ackPacket,indirect:ackPacket->block,indirect:length;
  assigns context->outDataLen \from indirect:context,indirect:context->state,indirect:context->serverTid,indirect:srcPort,indirect:context->block,indirect:ackPacket,indirect:ackPacket->block,indirect:length;
  ensures context->state==(\old(context->state)==TFTP_CLIENT_STATE_DATA?TFTP_CLIENT_STATE_ACK:TFTP_CLIENT_STATE_COMPLETE) && context->outDataLen==0;
  ensures context->serverTid==\old(context->serverTid);
  ensures \initialized(&context->state) && \initialized(&context->outDataLen) && \initialized(&context->serverTid);
 complete behaviors;
 disjoint behaviors;
#else
 terminates \false;
 exits \true;
 //Other byte-order or explicitly configured tracing profiles remain unproved.
#endif
*/
void tftpClientProcessAckPacket(TftpClientContext *context,
   uint16_t srcPort, const TftpAckPacket *ackPacket, size_t length);

/*@
 predicate tftpErrorAccepted{L}(TftpClientContext *c,uint16_t port,size_t length) =
  length>=sizeof(TftpErrorPacket) && (!(c->state==TFTP_CLIENT_STATE_DATA || c->state==TFTP_CLIENT_STATE_ACK || c->state==TFTP_CLIENT_STATE_LAST_DATA) || port==c->serverTid);
*/
/*@
#if !defined(TFTP_TRACE_LEVEL)
 requires length>=sizeof(TftpErrorPacket) ==> \valid_read(&context->state);
 requires length>=sizeof(TftpErrorPacket) ==> \initialized(&context->state);
 requires length>=sizeof(TftpErrorPacket) && (context->state==TFTP_CLIENT_STATE_DATA || context->state==TFTP_CLIENT_STATE_ACK || context->state==TFTP_CLIENT_STATE_LAST_DATA) ==> \valid_read(&context->serverTid);
 requires length>=sizeof(TftpErrorPacket) && (context->state==TFTP_CLIENT_STATE_DATA || context->state==TFTP_CLIENT_STATE_ACK || context->state==TFTP_CLIENT_STATE_LAST_DATA) ==> \initialized(&context->serverTid);
 requires tftpErrorAccepted(context,srcPort,length) ==> \valid(&context->state);
 requires tftpErrorAccepted(context,srcPort,length) && length>sizeof(TftpErrorPacket)+1 ==> \object_pointer(&errorPacket->opcode);
 requires tftpErrorAccepted(context,srcPort,length) && length>sizeof(TftpErrorPacket)+1 ==> \valid_read(&errorPacket->errorMsg[length-sizeof(TftpErrorPacket)-1]);
 requires tftpErrorAccepted(context,srcPort,length) && length>sizeof(TftpErrorPacket)+1 ==> \initialized(&errorPacket->errorMsg[length-sizeof(TftpErrorPacket)-1]);
 terminates \true;
 exits \false;
 behavior ignored:
  assumes !tftpErrorAccepted(context,srcPort,length);
  assigns \nothing;
 behavior accepted:
  assumes tftpErrorAccepted(context,srcPort,length);
  assigns context->state \from indirect:context,indirect:length,indirect:context->state,indirect:context->serverTid,indirect:srcPort;
  ensures context->state==TFTP_CLIENT_STATE_ERROR;
  ensures \initialized(&context->state);
 complete behaviors;
 disjoint behaviors;
#else
 terminates \false;
 exits \true;
 //Explicit tracing profiles remain unproved.
#endif
*/
void tftpClientProcessErrorPacket(TftpClientContext *context,
   uint16_t srcPort, const TftpErrorPacket *errorPacket, size_t length);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t tftpClientSendRrqPacket(TftpClientContext *context,
   const char_t *filename, const char_t *mode);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t tftpClientSendWrqPacket(TftpClientContext *context,
   const char_t *filename, const char_t *mode);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t tftpClientSendDataPacket(TftpClientContext *context);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t tftpClientSendAckPacket(TftpClientContext *context);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t tftpClientSendErrorPacket(TftpClientContext *context,
   uint16_t errorCode, const char_t *errorMsg);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t tftpClientRetransmitPacket(TftpClientContext *context);

//C++ guard
#ifdef __cplusplus
}
#endif

#endif
