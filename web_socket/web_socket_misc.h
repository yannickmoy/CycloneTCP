/**
 * @file web_socket_misc.h
 * @brief Helper functions for WebSockets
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

#ifndef _WEB_SOCKET_MISC_H
#define _WEB_SOCKET_MISC_H

//Dependencies
#include "core/net.h"
#include "web_socket/web_socket.h"

//C++ guard
#ifdef __cplusplus
extern "C" {
#endif


/**
 * @brief HTTP status code
 **/

typedef struct
{
   uint_t value;
   const char_t message[28];
} WebSocketStatusCodeDesc;


//WebSocket related functions
/*@
#if defined(_OS_PORT_NONE_H)
   requires \valid(webSocket);
   requires \initialized(&systemTicks);
   terminates \true;
   exits \false;
   assigns webSocket->state \from newState,indirect:webSocket;
   assigns webSocket->timestamp \from systemTicks,indirect:webSocket;
   assigns webSocket->txContext.state \from indirect:webSocket;
   assigns webSocket->rxContext.state \from indirect:webSocket;
   ensures webSocket->state == newState;
   ensures \initialized(&webSocket->state);
   ensures \initialized(&webSocket->timestamp);
   ensures webSocket->txContext.state == WS_SUB_STATE_INIT;
   ensures \initialized(&webSocket->txContext.state);
   ensures webSocket->rxContext.state == WS_SUB_STATE_INIT;
   ensures \initialized(&webSocket->rxContext.state);
#endif
*/
void webSocketChangeState(WebSocket *webSocket, WebSocketState newState);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t webSocketParseHandshake(WebSocket *webSocket);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t webSocketParseRequestLine(WebSocket *webSocket, char_t *line);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t webSocketParseStatusLine(WebSocket *webSocket, char_t *line);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t webSocketParseHeaderField(WebSocket *webSocket, char_t *line);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void webSocketParseConnectionField(WebSocket *webSocket, char_t *value);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t webSocketFormatClientHandshake(WebSocket *webSocket, uint16_t serverPort);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t webSocketFormatServerHandshake(WebSocket *webSocket);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t webSocketFormatErrorResponse(WebSocket *webSocket,
   uint_t statusCode, const char_t *message);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t webSocketVerifyClientHandshake(WebSocket *webSocket);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t webSocketVerifyServerHandshake(WebSocket *webSocket);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t webSocketGenerateClientKey(WebSocket *webSocket);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t webSocketGenerateServerKey(WebSocket *webSocket);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t webSocketVerifyClientKey(WebSocket *webSocket);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t webSocketVerifyServerKey(WebSocket *webSocket);

/*@
   terminates \true;
   exits \false;
   assigns \result \from indirect:statusCode;
   ensures \result == ((1000 <= statusCode <= 1003 || 1007 <= statusCode <= 1011 || statusCode >= 3000) ? TRUE : FALSE);
*/
bool_t webSocketCheckStatusCode(uint16_t statusCode);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t webSocketDecodePercentEncodedString(const char_t *input,
   char_t *output, size_t outputSize);

/*@
   requires length > 0 ==> \valid(context);
   requires length > 0 ==> \valid_read(data + (0 .. length-1));
   requires length > 0 ==> \initialized(data + (0 .. length-1));
   requires length > 0 ==> \initialized(&context->utf8CharIndex);
   requires length > 0 ==> \initialized(&context->utf8CharSize);
   //Protocol state: new streams start at zero; successful calls preserve this bound.
   requires length > 0 ==> context->utf8CharIndex <= 3;
   requires length > 0 && context->utf8CharIndex > 0 && (data[0] & 0xC0) == 0x80 ==> \initialized(&context->utf8CodePoint);
   terminates \true;
   exits \false;
   ensures \result == TRUE || \result == FALSE;
   ensures length > 0 ==> \initialized(&context->utf8CharIndex) && \initialized(&context->utf8CharSize);
   ensures length > 0 && \result == TRUE ==> context->utf8CharIndex <= 3;
   ensures length > 0 && \result == TRUE ==> \initialized(&context->utf8CodePoint);
   behavior empty:
      assumes length == 0;
      assigns \result \from \nothing;
      ensures \result == TRUE;
   behavior nonempty:
      assumes length > 0;
      assigns context->utf8CharIndex \from context->utf8CharIndex, context->utf8CharSize, context->utf8CodePoint, data[0 .. length-1], indirect:context, indirect:data, indirect:length, indirect:remaining, indirect:context->utf8CharIndex, indirect:context->utf8CharSize, indirect:context->utf8CodePoint, indirect:data[0 .. length-1];
      assigns context->utf8CharSize \from context->utf8CharIndex, context->utf8CharSize, context->utf8CodePoint, data[0 .. length-1], indirect:context, indirect:data, indirect:length, indirect:remaining, indirect:context->utf8CharIndex, indirect:context->utf8CharSize, indirect:context->utf8CodePoint, indirect:data[0 .. length-1];
      assigns context->utf8CodePoint \from context->utf8CharIndex, context->utf8CharSize, context->utf8CodePoint, data[0 .. length-1], indirect:context, indirect:data, indirect:length, indirect:remaining, indirect:context->utf8CharIndex, indirect:context->utf8CharSize, indirect:context->utf8CodePoint, indirect:data[0 .. length-1];
      assigns \result \from context->utf8CharIndex, context->utf8CharSize, context->utf8CodePoint, data[0 .. length-1], indirect:context, indirect:data, indirect:length, indirect:remaining, indirect:context->utf8CharIndex, indirect:context->utf8CharSize, indirect:context->utf8CodePoint, indirect:data[0 .. length-1];
   complete behaviors;
   disjoint behaviors;
*/
bool_t webSocketCheckUtf8Stream(WebSocketUtf8Context *context,
   const uint8_t *data, size_t length, size_t remaining);

//C++ guard
#ifdef __cplusplus
}
#endif

#endif
