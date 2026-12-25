/**
 * @file coap_server_observe.h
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

#ifndef _COAP_SERVER_OBSERVE_H
#define _COAP_SERVER_OBSERVE_H

//Dependencies
#include "core/net.h"
#include "coap/coap_server.h"

//C++ guard
#ifdef __cplusplus
extern "C" {
#endif

//CoAP server related functions
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void coapServerProcessObserveEvents(CoapServerContext *context);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t coapServerProcessRegistrationRequest(CoapServerContext *context);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void coapServerRestoreRegistrationRequest(CoapServerContext *context,
   CoapObserver *observer);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void coapServerInitNotificationResponse(CoapServerContext *context,
   CoapObserver *observer);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t coapServerSendNotificationResponse(CoapServerContext *context,
   CoapObserver *observer);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t coapServerProcessAck(CoapServerContext *context);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t coapServerProcessReset(CoapServerContext *context);

/*@
   requires \valid_read(context);
   requires \initialized(&context->numResources);
   requires context->numResources > 0 ==> \initialized(&context->resources);
   requires context->numResources > 0 ==>
      \valid_read(context->resources + (0 .. context->numResources-1));
   requires \forall integer k; 0 <= k < context->numResources ==>
      \initialized(&context->resources[k].uri[0]);
   requires \forall integer k; 0 <= k < context->numResources && context->resources[k].uri[0] != 0 ==>
      valid_read_string(&context->resources[k].uri[0]) &&
      \initialized(&context->resources[k].uri[0] + (0 .. strlen(&context->resources[k].uri[0])));
   requires (\exists integer k; 0 <= k < context->numResources && context->resources[k].uri[0] != 0) ==>
      valid_read_string(uri) && \initialized(uri + (0 .. strlen(uri)));
   terminates \true;
   exits \false;
   assigns \result \from context->resources, indirect:context,
      indirect:context->resources, indirect:context->numResources,
      indirect:context->resources[0 .. context->numResources-1].uri[0 .. COAP_SERVER_MAX_URI_LEN],
      indirect:uri,
      indirect:uri[0 .. ((\exists integer k; 0 <= k < context->numResources && context->resources[k].uri[0] != 0) ? strlen(uri) : -1)];
   ensures \result == \null <==>
      (\forall integer k; 0 <= k < context->numResources ==>
         context->resources[k].uri[0] == 0 || strcmp(&context->resources[k].uri[0],uri) != 0);
   ensures \result != \null ==> \exists integer k; 0 <= k < context->numResources &&
      \result == context->resources+k && context->resources[k].uri[0] != 0 &&
      strcmp(&context->resources[k].uri[0],uri) == 0 &&
      (\forall integer j; 0 <= j < k ==> context->resources[j].uri[0] == 0 || strcmp(&context->resources[j].uri[0],uri) != 0);
*/
CoapResource *coapServerFindResource(CoapServerContext *context,
   const char_t *uri);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
CoapObserver *coapServerCreateObserver(CoapServerContext *context,
   const uint8_t *token, size_t tokenLen, CoapResource *resource);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
CoapObserver *coapServerFindObserver(CoapServerContext *context,
   const uint8_t *token, size_t tokenLen);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void coapServerDeleteObserver(CoapObserver *observer);

//C++ guard
#ifdef __cplusplus
}
#endif

#endif
