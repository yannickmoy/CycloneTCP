/**
 * @file nts_client_misc.h
 * @brief Helper functions for NTS client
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

#ifndef _NTS_CLIENT_MISC_H
#define _NTS_CLIENT_MISC_H

//Dependencies
#include "core/net.h"
#include "nts/nts_client.h"

//C++ guard
#ifdef __cplusplus
extern "C" {
#endif

//NTS client related functions
/*@
#if defined(_OS_PORT_NONE_H)
   requires \valid(context);
   requires \initialized(&systemTicks);
   terminates \true;
   exits \false;
   assigns context->state \from newState,indirect:context;
   assigns context->timestamp \from systemTicks,indirect:context;
   ensures context->state == newState;
   ensures \initialized(&context->state);
   ensures \initialized(&context->timestamp);
#endif
*/
void ntsClientChangeState(NtsClientContext *context,
   NtsClientState newState);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t ntsClientOpenNtsKeConnection(NtsClientContext *context);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t ntsClientEstablishNtsKeConnection(NtsClientContext *context);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t ntsClientFormatNtsKeRequest(NtsClientContext *context);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t ntsClientSendNtsKeRequest(NtsClientContext *context);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t ntsClientReceiveNtsKeResponse(NtsClientContext *context);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t ntsClientParseEndOfMessageRecord(NtsClientContext *context,
   const uint8_t *body, size_t length);

/*@
   requires readable_flag: \valid_read(&context->ntsNextProtoNegoRecordReceived);
   requires initialized_flag: \initialized(&context->ntsNextProtoNegoRecordReceived);
   requires writable_new_flag: context->ntsNextProtoNegoRecordReceived==0 ==> \valid(&context->ntsNextProtoNegoRecordReceived);
   requires readable_record: context->ntsNextProtoNegoRecordReceived==0 && length==sizeof(uint16_t) ==> \valid_read(body+(0 .. 1));
   requires initialized_record: context->ntsNextProtoNegoRecordReceived==0 && length==sizeof(uint16_t) ==> \initialized(body+(0 .. 1));
   terminates \true;
   exits \false;
   behavior duplicate:
      assumes context->ntsNextProtoNegoRecordReceived!=0;
      assigns \result \from indirect:context,indirect:context->ntsNextProtoNegoRecordReceived;
      ensures \result==ERROR_INVALID_SYNTAX;
      ensures context->ntsNextProtoNegoRecordReceived==\old(context->ntsNextProtoNegoRecordReceived);
   behavior wrong_length:
      assumes context->ntsNextProtoNegoRecordReceived==0 && length!=sizeof(uint16_t);
      assigns context->ntsNextProtoNegoRecordReceived \from indirect:context,indirect:context->ntsNextProtoNegoRecordReceived;
      assigns \result \from indirect:context,indirect:context->ntsNextProtoNegoRecordReceived,indirect:length;
      ensures \result==ERROR_INVALID_PROTOCOL;
      ensures context->ntsNextProtoNegoRecordReceived==TRUE;
      ensures \initialized(&context->ntsNextProtoNegoRecordReceived);
   behavior record:
      assumes context->ntsNextProtoNegoRecordReceived==0 && length==sizeof(uint16_t);
      assigns context->ntsNextProtoNegoRecordReceived \from indirect:context,indirect:context->ntsNextProtoNegoRecordReceived;
      assigns \result \from body[0 .. 1],indirect:body[0 .. 1],indirect:body,indirect:context,indirect:context->ntsNextProtoNegoRecordReceived,indirect:length;
      //The C body reads payload bytes AFTER setting the flag. Post-state
      //bytes intentionally preserve this behavior when payload aliases it.
      ensures \result==((body[0]==MSB(NTS_PROTOCOL_ID_NTPV4) && body[1]==LSB(NTS_PROTOCOL_ID_NTPV4)) ? NO_ERROR : ERROR_INVALID_PROTOCOL);
      ensures context->ntsNextProtoNegoRecordReceived==TRUE;
      ensures \initialized(&context->ntsNextProtoNegoRecordReceived);
   complete behaviors;
   disjoint behaviors;
*/
error_t ntsClientParseNtsNextProtoNegoRecord(NtsClientContext *context,
   const uint8_t *body, size_t length);

error_t ntsClientParseErrorRecord(NtsClientContext *context,
   const uint8_t *body, size_t length);

error_t ntsClientParseWarningRecord(NtsClientContext *context,
   const uint8_t *body, size_t length);

/*@
   requires readable_flag: \valid_read(&context->aeadAlgoNegoRecordReceived);
   requires initialized_flag: \initialized(&context->aeadAlgoNegoRecordReceived);
   requires writable_new_flag: context->aeadAlgoNegoRecordReceived==0 ==> \valid(&context->aeadAlgoNegoRecordReceived);
   requires readable_record: context->aeadAlgoNegoRecordReceived==0 && length==sizeof(uint16_t) ==> \valid_read(body+(0 .. 1));
   requires initialized_record: context->aeadAlgoNegoRecordReceived==0 && length==sizeof(uint16_t) ==> \initialized(body+(0 .. 1));
   terminates \true;
   exits \false;
   behavior duplicate:
      assumes context->aeadAlgoNegoRecordReceived!=0;
      assigns \result \from indirect:context,indirect:context->aeadAlgoNegoRecordReceived;
      ensures \result==ERROR_INVALID_SYNTAX;
      ensures context->aeadAlgoNegoRecordReceived==\old(context->aeadAlgoNegoRecordReceived);
   behavior wrong_length:
      assumes context->aeadAlgoNegoRecordReceived==0 && length!=sizeof(uint16_t);
      assigns context->aeadAlgoNegoRecordReceived \from indirect:context,indirect:context->aeadAlgoNegoRecordReceived;
      assigns \result \from indirect:context,indirect:context->aeadAlgoNegoRecordReceived,indirect:length;
      ensures \result==ERROR_UNSUPPORTED_ALGO;
      ensures context->aeadAlgoNegoRecordReceived==TRUE;
      ensures \initialized(&context->aeadAlgoNegoRecordReceived);
   behavior record:
      assumes context->aeadAlgoNegoRecordReceived==0 && length==sizeof(uint16_t);
      assigns context->aeadAlgoNegoRecordReceived \from indirect:context,indirect:context->aeadAlgoNegoRecordReceived;
      assigns \result \from body[0 .. 1],indirect:body[0 .. 1],indirect:body,indirect:context,indirect:context->aeadAlgoNegoRecordReceived,indirect:length;
      //The C body reads payload bytes AFTER setting the flag. Post-state
      //bytes intentionally preserve this behavior when payload aliases it.
      ensures \result==((body[0]==MSB(AEAD_AES_SIV_CMAC_256) && body[1]==LSB(AEAD_AES_SIV_CMAC_256)) ? NO_ERROR : ERROR_UNSUPPORTED_ALGO);
      ensures context->aeadAlgoNegoRecordReceived==TRUE;
      ensures \initialized(&context->aeadAlgoNegoRecordReceived);
   complete behaviors;
   disjoint behaviors;
*/
error_t ntsClientParseAeadAlgoNegoRecord(NtsClientContext *context,
   const uint8_t *body, size_t length);

error_t ntsClientParseNewCookieForNtpv4Record(NtsClientContext *context,
   const uint8_t *body, size_t length);

error_t ntsClientParseNtpv4ServerRecord(NtsClientContext *context,
   const uint8_t *body, size_t length);

/*@
   requires writable_port: length==sizeof(uint16_t) ==> \valid(&context->ntpServerPort);
   requires readable_body: length==sizeof(uint16_t) ==> \valid_read(body+(0 .. 1));
   requires initialized_body: length==sizeof(uint16_t) ==> \initialized(body+(0 .. 1));
   terminates \true;
   exits \false;
   behavior wrong_length:
      assumes length!=sizeof(uint16_t);
      assigns \result \from indirect:length;
      ensures \result==ERROR_INVALID_SYNTAX;
   behavior success:
      assumes length==sizeof(uint16_t);
      assigns context->ntpServerPort \from body[0 .. 1],indirect:body,indirect:context,indirect:length;
      assigns \result \from indirect:length;
      ensures \result==NO_ERROR;
      ensures context->ntpServerPort==256*\old(body[0])+\old(body[1]);
      ensures \initialized(&context->ntpServerPort);
   complete behaviors;
   disjoint behaviors;
*/
error_t ntsClientParseNtpv4PortRecord(NtsClientContext *context,
   const uint8_t *body, size_t length);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t ntsClientShutdownNtsKeConnection(NtsClientContext *context);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void ntsClientCloseNtsKeConnection(NtsClientContext *context);
/*@
#if defined(_OS_PORT_NONE_H)
#if (NET_RTOS_SUPPORT == DISABLED)
   requires \valid_read(context);
   requires \initialized(&context->timestamp);
   requires \initialized(&context->timeout);
   requires \initialized(&systemTicks);
   terminates \true;
   exits \false;
   assigns \result \from indirect:context, indirect:context->timestamp,
      indirect:context->timeout, indirect:systemTicks;
   ensures \result == ERROR_TIMEOUT || \result == ERROR_WOULD_BLOCK;
#else
   terminates \true;
   exits \false;
   assigns \result \from \nothing;
   ensures \result == ERROR_TIMEOUT;
#endif
#endif
*/
error_t ntsClientCheckNtsKeTimeout(NtsClientContext *context);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t ntsClientOpenNtpConnection(NtsClientContext *context);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t ntsClientSendNtpRequest(NtsClientContext *context);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t ntsClientReceiveNtpResponse(NtsClientContext *context);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t ntsClientDecryptNtpResponse(NtsClientContext *context,
   const IpAddr *ipAddr, uint16_t port, const uint8_t *message,
   size_t length);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t ntsClientParseNtpResponse(NtsClientContext *context,
   NtpTimestamp *timestamp);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void ntsClientCloseNtpConnection(NtsClientContext *context);
/*@
#if defined(_OS_PORT_NONE_H) && (NET_RTOS_SUPPORT == DISABLED)
   requires \valid(context);
   requires \initialized(&context->startTime);
   requires \initialized(&context->timeout);
   requires \initialized(&context->retransmitStartTime);
   requires \initialized(&context->retransmitTimeout);
   requires \initialized(&systemTicks);
   terminates \true;
   exits \false;
   assigns context->retransmitTimeout \from context->retransmitTimeout,
      indirect:context, indirect:context->startTime, indirect:context->timeout,
      indirect:context->retransmitStartTime, indirect:context->retransmitTimeout, indirect:systemTicks;
   assigns context->state \from context->state, indirect:context, indirect:context->startTime, indirect:context->timeout,
      indirect:context->retransmitStartTime, indirect:context->retransmitTimeout, indirect:systemTicks;
   assigns context->timestamp \from context->timestamp, systemTicks, indirect:context, indirect:context->startTime, indirect:context->timeout,
      indirect:context->retransmitStartTime, indirect:context->retransmitTimeout, indirect:systemTicks;
   assigns \result \from indirect:context, indirect:context->startTime, indirect:context->timeout,
      indirect:context->retransmitStartTime, indirect:context->retransmitTimeout, indirect:systemTicks;
   ensures \result == ERROR_TIMEOUT || \result == ERROR_WOULD_BLOCK || \result == NO_ERROR;
   ensures \initialized(&context->retransmitTimeout);
   ensures \result == NO_ERROR ==> context->state == NTS_CLIENT_STATE_NTP_SENDING &&
      \initialized(&context->state) && \initialized(&context->timestamp);
   ensures \result == NO_ERROR ==> context->retransmitTimeout ==
      ((uint32_t)(2*\old(context->retransmitTimeout)) < NTS_CLIENT_MAX_NTP_RETRANSMIT_TIMEOUT ?
         (uint32_t)(2*\old(context->retransmitTimeout)) : NTS_CLIENT_MAX_NTP_RETRANSMIT_TIMEOUT);
   ensures \result != NO_ERROR ==> context->retransmitTimeout == \old(context->retransmitTimeout);
   ensures \result != NO_ERROR ==> (\initialized(&context->state) <==> \initialized{Pre}(&context->state));
   ensures \result != NO_ERROR ==> (\initialized(&context->timestamp) <==> \initialized{Pre}(&context->timestamp));
   ensures \result != NO_ERROR && \initialized{Pre}(&context->state) ==> context->state == \old(context->state);
   ensures \result != NO_ERROR && \initialized{Pre}(&context->timestamp) ==> context->timestamp == \old(context->timestamp);
#endif
*/
error_t ntsClientCheckNtpTimeout(NtsClientContext *context);

//C++ guard
#ifdef __cplusplus
}
#endif

#endif
