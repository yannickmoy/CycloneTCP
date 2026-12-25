/**
 * @file coap_client_observe.h
 * @brief CoAP observe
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

#ifndef _COAP_CLIENT_OBSERVE_H
#define _COAP_CLIENT_OBSERVE_H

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
error_t coapClientProcessNotification(CoapClientRequest *request,
   const CoapMessage *response);

/*@
#if (COAP_CLIENT_OBSERVE_SUPPORT == ENABLED)
   requires \valid_read(request);
   requires \initialized(&request->state);
   requires request->state == COAP_REQ_STATE_OBSERVE ==>
      \initialized(&request->observeSeqNum) && \initialized(&request->retransmitStartTime);
   terminates \true;
   exits \false;
   ensures \result == FALSE || \result == TRUE;
   behavior initial:
      assumes request->state != COAP_REQ_STATE_OBSERVE;
      assigns \result \from indirect:request, indirect:request->state;
      ensures \result == TRUE;
   behavior observing:
      assumes request->state == COAP_REQ_STATE_OBSERVE;
      assigns \result \from indirect:request, indirect:request->state,
         indirect:request->observeSeqNum, indirect:request->retransmitStartTime,
         indirect:v2, indirect:t2;
      ensures \result ==
         ((request->observeSeqNum < v2 && v2 - request->observeSeqNum < 0x00800000) ||
          (request->observeSeqNum > v2 && request->observeSeqNum - v2 > 0x00800000) ||
          (int32_t)(uint32_t)(t2 - (uint32_t)(request->retransmitStartTime + 128000)) > 0);
   complete behaviors;
   disjoint behaviors;
#else
   terminates \true;
   exits \false;
#endif
*/
bool_t coapClientCheckSequenceNumber(CoapClientRequest *request,
   uint32_t v2, systime_t t2);

//C++ guard
#ifdef __cplusplus
}
#endif

#endif
