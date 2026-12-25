/**
 * @file web_socket_auth.h
 * @brief HTTP authentication for WebSockets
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

#ifndef _WEB_SOCKET_AUTH_H
#define _WEB_SOCKET_AUTH_H

//Dependencies
#include "core/net.h"
#include "web_socket/web_socket.h"

//C++ guard
#ifdef __cplusplus
extern "C" {
#endif

//WebSocket related functions
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t webSocketParseAuthenticateField(WebSocket *webSocket, char_t *value);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
size_t webSocketAddAuthorizationField(WebSocket *webSocket, char_t *output);

/*@
   requires bounded_length: inputLen <= (SIZE_MAX - 1) / 2;
   requires readable_input: \valid_read(input + (0 .. inputLen - 1));
   requires initialized_input: \initialized(input + (0 .. inputLen - 1));
   requires writable_output: \valid(output + (0 .. 2 * inputLen));
   requires separate_buffers: \separated(input + (0 .. inputLen - 1), output + (0 .. 2 * inputLen));
   terminates \true;
   exits \false;
   assigns output[0 .. 2 * inputLen] \from output[0 .. 2 * inputLen],input[0 .. inputLen-1],inputLen,indirect:input,indirect:output,indirect:inputLen,indirect:input[0 .. inputLen-1];
   ensures terminated: output[2 * inputLen] == 0;
   ensures initialized_output: \initialized(output + (0 .. 2 * inputLen));
   ensures alphabet: \forall integer k; 0<=k<2*inputLen ==> ('0'<=output[k]<='9') || ('a'<=output[k]<='f');
   ensures hexadecimal: \forall integer k; 0<=k<inputLen ==>
      output[2*k] == (\old(input[k])/16 < 10 ? '0'+\old(input[k])/16 : 'a'+\old(input[k])/16-10) &&
      output[2*k+1] == (\old(input[k])%16 < 10 ? '0'+\old(input[k])%16 : 'a'+\old(input[k])%16-10);
*/
void webSocketConvertArrayToHexString(const uint8_t *input,
   size_t inputLen, char_t *output);

//C++ guard
#ifdef __cplusplus
}
#endif

#endif
