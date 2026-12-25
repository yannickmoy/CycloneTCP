/**
 * @file coap_message.h
 * @brief CoAP message formatting and parsing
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

#ifndef _COAP_MESSAGE_H
#define _COAP_MESSAGE_H

//Dependencies
#include "core/net.h"
#include "coap/coap_common.h"

//Maximum size of CoAP messages
#ifndef COAP_MAX_MSG_SIZE
   #define COAP_MAX_MSG_SIZE 1152
#elif (COAP_MAX_MSG_SIZE < 16)
   #error COAP_MAX_MSG_SIZE parameter is not valid
#endif

//C++ guard
#ifdef __cplusplus
extern "C" {
#endif


/**
 * @brief CoAP message
 **/

typedef struct
{
   uint8_t buffer[COAP_MAX_MSG_SIZE];
   size_t length;
   size_t pos;
} CoapMessage;


//CoAP related functions
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \false;
   assigns \nothing;
*/
error_t coapParseMessage(const CoapMessage *message);

/*@
   requires length <= PTRDIFF_MAX;
   requires \valid_read(p + (0 .. length-1));
   requires \initialized(p + (0 .. length-1));
   requires \valid(consumed);
   requires \separated(consumed, p + (0 .. length-1));
   terminates \true;
   exits \false;
   assigns *consumed \from *consumed, length, p[0 .. length-1],
      indirect:p, indirect:length, indirect:p[0 .. length-1], indirect:consumed;
   assigns \result \from indirect:p, indirect:length, indirect:p[0 .. length-1];
   ensures \result == NO_ERROR ==> \initialized(consumed);
   ensures \result == NO_ERROR ==> sizeof(CoapMessageHeader) <= *consumed <= length;
*/
error_t coapParseMessageHeader(const uint8_t *p, size_t length,
   size_t *consumed);

/*@
   requires \valid_read(&message->length);
   requires \initialized(&message->length);
   requires message->length>=sizeof(CoapMessageHeader) ==> \valid(&message->buffer[0]);
   requires message->length>=sizeof(CoapMessageHeader) ==> \initialized(&message->buffer[0]);
   terminates \true;
   exits \false;
   assigns \result, message->buffer[0..(message->length>=sizeof(CoapMessageHeader) ? 0 : -1)];
   behavior short:
      assumes message->length<sizeof(CoapMessageHeader);
      assigns \result \from indirect:message,indirect:message->length;
      ensures \result==ERROR_INVALID_MESSAGE;
   behavior present:
      assumes message->length>=sizeof(CoapMessageHeader);
      assigns message->buffer[0] \from type,message->buffer[0],indirect:message,indirect:message->length;
      assigns \result \from indirect:message,indirect:message->length;
      ensures \result==NO_ERROR;
      ensures message->buffer[0]==(\old(message->buffer[0])/64)*64+((integer)type%4)*16+\old(message->buffer[0])%16;
      ensures \initialized(&message->buffer[0]);
   complete behaviors;
   disjoint behaviors;
*/
error_t coapSetType(CoapMessage *message, CoapMessageType type);
/*@
   requires \valid_read(message);
   requires \initialized(&message->length);
   requires message->length <= sizeof(message->buffer);
   requires \initialized(message->buffer + (0 .. message->length-1));
   requires \valid(type);
   requires \separated(message,type);
   terminates \true;
   exits \false;
   assigns *type \from *type, message->buffer[0 .. message->length-1],
      indirect:message, indirect:message->length, indirect:type;
   assigns \result \from indirect:message, indirect:message->length;
   ensures \result == NO_ERROR ==> \initialized(type);
*/
error_t coapGetType(const CoapMessage *message, CoapMessageType *type);

/*@
   requires \valid_read(&message->length);
   requires \initialized(&message->length);
   requires message->length>=sizeof(CoapMessageHeader) ==> \valid(&message->buffer[1]);
   requires message->length>=sizeof(CoapMessageHeader) ==> \object_pointer(&message->buffer[0]);
   terminates \true;
   exits \false;
   assigns \result, message->buffer[1..(message->length>=sizeof(CoapMessageHeader) ? 1 : 0)];
   behavior short:
      assumes message->length<sizeof(CoapMessageHeader);
      assigns \result \from indirect:message,indirect:message->length;
      ensures \result==ERROR_INVALID_MESSAGE;
   behavior present:
      assumes message->length>=sizeof(CoapMessageHeader);
      assigns message->buffer[1] \from code,indirect:message,indirect:message->length;
      assigns \result \from indirect:message,indirect:message->length;
      ensures \result==NO_ERROR;
      ensures message->buffer[1]==(uint8_t)code;
      ensures \initialized(&message->buffer[1]);
   complete behaviors;
   disjoint behaviors;
*/
error_t coapSetCode(CoapMessage *message, CoapCode code);
/*@
   requires (\true) ==> \valid_read(message);
   requires (\true) ==> \initialized(&(*message).length);
   requires (\true) && (*message).length >= sizeof(CoapMessageHeader) ==> \valid(code);
   requires (\true) && (*message).length >= sizeof(CoapMessageHeader) ==> \initialized(&(*message).buffer[1]);
   terminates \true;
   exits \false;
   assigns \result, code[0 .. (((\true) && (*message).length >= sizeof(CoapMessageHeader)) ? 0 : -1)];
   behavior malformed:
      assumes (\true) && (*message).length < sizeof(CoapMessageHeader);
      assigns \result \from indirect:message, indirect:(*message).length;
      ensures \result == ERROR_INVALID_MESSAGE;
   behavior present:
      assumes (\true) && (*message).length >= sizeof(CoapMessageHeader);
      assigns *code \from (*message).buffer[1], indirect:message, indirect:(*message).length, indirect:code;
      assigns \result \from indirect:message, indirect:(*message).length;
      ensures \result == NO_ERROR;
      ensures *code == (CoapCode)\at((*message).buffer[1],Pre);
      ensures \initialized(code);
   complete behaviors;
   disjoint behaviors;
*/
error_t coapGetCode(const CoapMessage *message, CoapCode *code);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \false;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t coapSetPayload(CoapMessage *message, const void *payload,
   size_t payloadLen);

/*@
   requires \valid_read(message);
   requires \initialized(&message->length);
   requires message->length <= sizeof(message->buffer);
   requires \initialized(message->buffer + (0 .. message->length-1));
   requires \valid(payload) && \valid(payloadLen);
   requires \separated(message, payload, payloadLen);
   terminates \true;
   exits \false;
   assigns *payload \from *payload, message, indirect:message, indirect:message->length,
      indirect:message->buffer[0 .. message->length-1], indirect:payload;
   assigns *payloadLen \from *payloadLen, message->length,
      message->buffer[0 .. message->length-1], indirect:message,
      indirect:message->length, indirect:message->buffer[0 .. message->length-1],
      indirect:payloadLen;
   assigns \result \from indirect:message, indirect:message->length,
      indirect:message->buffer[0 .. message->length-1];
   ensures \result == NO_ERROR ==> \initialized(payload) && \initialized(payloadLen);
   ensures \result == NO_ERROR ==> *payloadLen <= message->length;
*/
error_t coapGetPayload(const CoapMessage *message, const uint8_t **payload,
   size_t *payloadLen);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \false;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t coapWritePayload(CoapMessage *message, const void *data,
   size_t length);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \false;
   assigns ((char *)message)[..], ((char *)data)[..], ((char *)length)[..];
*/
error_t coapReadPayload(CoapMessage *message, void *data, size_t size,
   size_t *length);

/*@
   requires \valid_read(header1) && \valid_read(header2);
   requires \initialized((const uint8_t *)header1 + (0 .. sizeof(CoapMessageHeader)-1));
   requires \initialized((const uint8_t *)header2 + (0 .. sizeof(CoapMessageHeader)-1));
   requires \valid_read(header1->token + (0 .. header1->tokenLen-1));
   requires \valid_read(header2->token + (0 .. header2->tokenLen-1));
   requires \initialized(header1->token + (0 .. header1->tokenLen-1));
   requires \initialized(header2->token + (0 .. header2->tokenLen-1));
   terminates \true;
   exits \false;
   assigns \nothing;
*/
bool_t coapCompareToken(const CoapMessageHeader *header1,
   const CoapMessageHeader *header2);

//C++ guard
#ifdef __cplusplus
}
#endif

#endif
