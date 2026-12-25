/**
 * @file sntp_client_misc.h
 * @brief Helper functions for SNTP client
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

#ifndef _SNTP_CLIENT_MISC_H
#define _SNTP_CLIENT_MISC_H

//Dependencies
#include "core/net.h"
#include "sntp/sntp_client.h"

//C++ guard
#ifdef __cplusplus
extern "C" {
#endif

//SNTP client related functions
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t sntpClientOpenConnection(SntpClientContext *context);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void sntpClientCloseConnection(SntpClientContext *context);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t sntpClientSendRequest(SntpClientContext *context);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t sntpClientReceiveResponse(SntpClientContext *context);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t sntpClientCheckResponse(SntpClientContext *context,
   const IpAddr *ipAddr, uint16_t port, const uint8_t *message,
   size_t length);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t sntpClientParseResponse(SntpClientContext *context,
   NtpTimestamp *timestamp);

/*@
#if defined(_OS_PORT_NONE_H)
   requires \valid(context);
   requires \initialized(&context->startTime);
   requires \initialized(&context->timeout);
   requires \initialized(&context->retransmitStartTime);
   requires \initialized(&context->retransmitTimeout);
   requires \initialized(&systemTicks);
   terminates \true;
   exits \false;
   assigns context->state \from context->state,indirect:context,indirect:context->startTime,indirect:context->timeout,indirect:context->retransmitStartTime,indirect:context->retransmitTimeout,indirect:systemTicks;
   assigns context->retransmitTimeout \from context->retransmitTimeout,indirect:context->retransmitTimeout,indirect:context,indirect:context->startTime,indirect:context->timeout,indirect:context->retransmitStartTime,indirect:systemTicks;
   assigns \result \from indirect:context,indirect:context->startTime,indirect:context->timeout,indirect:context->retransmitStartTime,indirect:context->retransmitTimeout,indirect:systemTicks;
   ensures \result == ERROR_TIMEOUT || \result == ERROR_WOULD_BLOCK || \result == NO_ERROR;
   ensures \result == NO_ERROR ==> context->state == SNTP_CLIENT_STATE_SENDING;
   ensures \result == NO_ERROR ==> \initialized(&context->state);
   ensures \result == NO_ERROR ==> context->retransmitTimeout == (((2 * \old(context->retransmitTimeout)) % 4294967296 < SNTP_CLIENT_MAX_RETRANSMIT_TIMEOUT) ? ((2 * \old(context->retransmitTimeout)) % 4294967296) : SNTP_CLIENT_MAX_RETRANSMIT_TIMEOUT);
   ensures \result != NO_ERROR ==> context->retransmitTimeout == \old(context->retransmitTimeout);
   ensures \result != NO_ERROR && \initialized{Pre}(&context->state) ==> context->state == \old(context->state);
   ensures \result != NO_ERROR ==> (\initialized(&context->state) <==> \initialized{Pre}(&context->state));
#endif
*/
error_t sntpClientCheckTimeout(SntpClientContext *context);

//C++ guard
#ifdef __cplusplus
}
#endif

#endif
