/**
 * @file coap_server_request.h
 * @brief CoAP request handling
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

#ifndef _COAP_SERVER_REQUEST_H
#define _COAP_SERVER_REQUEST_H

//Dependencies
#include "core/net.h"
#include "coap/coap_server.h"
#include "coap/coap_option.h"

//C++ guard
#ifdef __cplusplus
extern "C" {
#endif

/*@
   requires (context != \null && code != \null) ==> \valid_read(context);
   requires (context != \null && code != \null) ==> \initialized(&context->request.length);
   requires (context != \null && code != \null) && context->request.length >= sizeof(CoapMessageHeader) ==> \valid(code);
   requires (context != \null && code != \null) && context->request.length >= sizeof(CoapMessageHeader) ==> \initialized(&context->request.buffer[1]);
   terminates \true;
   exits \false;
   assigns \result, code[0 .. (((context != \null && code != \null) && context->request.length >= sizeof(CoapMessageHeader)) ? 0 : -1)];
   behavior absent:
      assumes context == \null || code == \null;
      assigns \result \from indirect:context, indirect:code;
      ensures \result == ERROR_INVALID_PARAMETER;
   behavior malformed:
      assumes (context != \null && code != \null) && context->request.length < sizeof(CoapMessageHeader);
      assigns \result \from indirect:context, indirect:context->request.length, indirect:code;
      ensures \result == ERROR_INVALID_MESSAGE;
   behavior present:
      assumes (context != \null && code != \null) && context->request.length >= sizeof(CoapMessageHeader);
      assigns *code \from context->request.buffer[1], indirect:context, indirect:context->request.length, indirect:code;
      assigns \result \from indirect:context, indirect:context->request.length, indirect:code;
      ensures \result == NO_ERROR;
      ensures *code == (CoapCode)\at(context->request.buffer[1],Pre);
      ensures \initialized(code);
   complete behaviors;
   disjoint behaviors;
*/
error_t coapServerGetMethodCode(CoapServerContext *context, CoapCode *code);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \false;
   assigns ((char *)path)[..];
*/
error_t coapServerGetUriPath(CoapServerContext *context, char_t *path,
   size_t maxLen);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \false;
   assigns ((char *)queryString)[..];
*/
error_t coapServerGetUriQuery(CoapServerContext *context, char_t *queryString,
   size_t maxLen);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \false;
   assigns ((char *)optionValue)[..], ((char *)optionLen)[..];
*/
error_t coapServerGetOpaqueOption(CoapServerContext *context, uint16_t optionNum,
   uint_t optionIndex, const uint8_t **optionValue, size_t *optionLen);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \false;
   assigns ((char *)optionValue)[..], ((char *)optionLen)[..];
*/
error_t coapServerGetStringOption(CoapServerContext *context, uint16_t optionNum,
   uint_t optionIndex, const char_t **optionValue, size_t *optionLen);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \false;
   assigns ((char *)optionValue)[..];
*/
error_t coapServerGetUintOption(CoapServerContext *context, uint16_t optionNum,
   uint_t optionIndex, uint32_t *optionValue);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \false;
   assigns ((char *)payload)[..], ((char *)payloadLen)[..];
*/
error_t coapServerGetPayload(CoapServerContext *context, const uint8_t **payload,
   size_t *payloadLen);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \false;
   assigns ((char *)context)[..], ((char *)data)[..], ((char *)length)[..];
*/
error_t coapServerReadPayload(CoapServerContext *context, void *data, size_t size,
   size_t *length);

/*@
   requires context!=\null ==> \object_pointer(&context->response);
   requires context!=\null ==> \valid_read(&context->response.length);
   requires context!=\null ==> \initialized(&context->response.length);
   requires context!=\null && context->response.length>=sizeof(CoapMessageHeader) ==> \valid(&context->response.buffer[1]);
   requires context!=\null && context->response.length>=sizeof(CoapMessageHeader) ==> \object_pointer(&context->response.buffer[0]);
   terminates \true;
   exits \false;
   assigns \result, context->response.buffer[1..(context!=\null && context->response.length>=sizeof(CoapMessageHeader) ? 1 : 0)];
   behavior absent:
      assumes context==\null;
      assigns \result \from indirect:context;
      ensures \result==ERROR_INVALID_PARAMETER;
   behavior short:
      assumes context!=\null && context->response.length<sizeof(CoapMessageHeader);
      assigns \result \from indirect:context,indirect:context->response.length;
      ensures \result==ERROR_INVALID_MESSAGE;
   behavior present:
      assumes context!=\null && context->response.length>=sizeof(CoapMessageHeader);
      assigns context->response.buffer[1] \from code,indirect:context,indirect:context->response.length;
      assigns \result \from indirect:context,indirect:context->response.length;
      ensures \result==NO_ERROR;
      ensures context->response.buffer[1]==(uint8_t)code;
      ensures \initialized(&context->response.buffer[1]);
   complete behaviors;
   disjoint behaviors;
*/
error_t coapServerSetResponseCode(CoapServerContext *context, CoapCode code);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t coapServerSetLocationPath(CoapServerContext *context,
   const char_t *path);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t coapServerSetLocationQuery(CoapServerContext *context,
   const char_t *queryString);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t coapServerSetOpaqueOption(CoapServerContext *context, uint16_t optionNum,
   uint_t optionIndex, const uint8_t *optionValue, size_t optionLen);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t coapServerSetStringOption(CoapServerContext *context, uint16_t optionNum,
   uint_t optionIndex, const char_t *optionValue);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t coapServerSetUintOption(CoapServerContext *context, uint16_t optionNum,
   uint_t optionIndex, uint32_t optionValue);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t coapServerDeleteOption(CoapServerContext *context, uint16_t optionNum,
   uint_t optionIndex);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \false;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t coapServerSetPayload(CoapServerContext *context, const void *payload,
   size_t payloadLen);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \false;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t coapServerWritePayload(CoapServerContext *context, const void *data,
   size_t length);

/*@
#if (COAP_SERVER_OBSERVE_SUPPORT == ENABLED)
   requires writable_on_success: observer == \null ||
      (type != COAP_TYPE_CON && type != COAP_TYPE_NON) || \valid(observer);
   terminates \true;
   exits \false;
   behavior invalid_observer:
      assumes observer == \null;
      assigns \result \from indirect:observer, indirect:type;
      ensures \result == ERROR_INVALID_PARAMETER;
   behavior invalid_type:
      assumes observer != \null &&
         type != COAP_TYPE_CON && type != COAP_TYPE_NON;
      assigns \result \from indirect:observer, indirect:type;
      ensures \result == ERROR_INVALID_TYPE;
   behavior success:
      assumes observer != \null &&
         (type == COAP_TYPE_CON || type == COAP_TYPE_NON);
      assigns observer->type \from type, indirect:observer, indirect:type;
      assigns \result \from indirect:observer, indirect:type;
      ensures \result == NO_ERROR;
      ensures observer->type == type;
      ensures \initialized(&observer->type);
   complete behaviors;
   disjoint behaviors;
#else
   terminates \true;
   exits \false;
   assigns \result \from \nothing;
   ensures \result == ERROR_NOT_IMPLEMENTED;
#endif
*/
error_t coapServerSetNotificationType(CoapObserver *observer,
   CoapMessageType type);

//C++ guard
#ifdef __cplusplus
}
#endif

#endif
