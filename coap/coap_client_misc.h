/**
 * @file coap_client_misc.h
 * @brief Helper functions for CoAP client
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

#ifndef _COAP_CLIENT_MISC_H
#define _COAP_CLIENT_MISC_H

//Dependencies
#include "core/net.h"
#include "coap/coap_client.h"

//C++ guard
#ifdef __cplusplus
extern "C" {
#endif

//CoAP client related functions
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t coapClientProcessEvents(CoapClientContext *context, systime_t timeout);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t coapClientProcessRequestEvents(CoapClientRequest *request);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t coapClientChangeRequestState(CoapClientRequest *request,
   CoapRequestState newState);

/*@
   requires \valid_read(request) && \valid_read(response);
   requires \initialized(&request->state);
   requires \initialized(request->message.buffer + (0 .. sizeof(CoapMessageHeader)+15-1));
   requires \initialized(response->buffer + (0 .. sizeof(CoapMessageHeader)+15-1));
   terminates \true;
   exits \false;
   assigns \nothing;
*/
error_t coapClientMatchResponse(const CoapClientRequest *request,
   const CoapMessage *response);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t coapClientProcessResponse(CoapClientRequest *request,
   const CoapMessage *response);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t coapClientRejectResponse(CoapClientContext *context,
   const CoapMessage *response);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t coapClientSendAck(CoapClientContext *context, uint16_t mid);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t coapClientSendReset(CoapClientContext *context, uint16_t mid);

/*@
   requires \valid(context);
   requires \valid(&header->mid);
   requires \initialized(&context->mid);
   terminates \true;
   exits \false;
   assigns context->mid, header->mid \from context->mid, indirect:context, indirect:header;
   ensures \initialized(&context->mid);
   ensures \initialized(&header->mid);
   ensures \separated(&context->mid, &header->mid) ==>
      context->mid == (uint16_t)(\old(context->mid) + 1);
   ensures \separated(&context->mid, &header->mid) ==>
      header->mid == (uint16_t) HTONS(\old(context->mid));
*/
void coapClientGenerateMessageId(CoapClientContext *context,
   CoapMessageHeader *header);

/*@
#if defined(_OS_PORT_NONE_H)
   requires \valid_read(&context->netContext);
   requires \initialized(&context->netContext);
   requires \valid_read((const uint8_t *)header+(0..sizeof(CoapMessageHeader)-1));
   requires \initialized(&header->tokenLen);
   requires \valid_read(context->netContext);
   requires \initialized(&context->netContext->running);
   requires header->tokenLen>0 ==> \valid(context->netContext);
   requires header->tokenLen>0 ==> \valid(header->token+(0..header->tokenLen-1));
   requires header->tokenLen>0 ==> \initialized(context->netContext->randState.s+(0..35));
   requires header->tokenLen>0 ==> \initialized(&context->netContext->entropy);
   terminates \true;
   exits \false;
   assigns context->netContext->randState.s[0..(header->tokenLen>0 ? 35 : -1)],
      header->token[0..header->tokenLen-1]
      \from context->netContext->randState.s[0..(header->tokenLen>0 ? 35 : -1)],
         (&context->netContext->entropy)[0..(header->tokenLen>0 ? 0 : -1)],
         indirect:context,indirect:context->netContext,indirect:header,indirect:header->tokenLen;
   ensures \old(header->tokenLen)>0 ==>
      \initialized(\old(context->netContext)->randState.s+(0..35));
   ensures \initialized(header->token+(0..\old(header->tokenLen)-1));
#else
   terminates \false;
   exits \true;
#endif
*/
void coapClientGenerateToken(CoapClientContext *context,
   CoapMessageHeader *header);

//C++ guard
#ifdef __cplusplus
}
#endif

#endif
