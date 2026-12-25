/**
 * @file http_server_misc.h
 * @brief HTTP server (miscellaneous functions)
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

#ifndef _HTTP_SERVER_MISC_H
#define _HTTP_SERVER_MISC_H

//Dependencies
#include "http/http_server.h"

//C++ guard
#ifdef __cplusplus
extern "C" {
#endif

//HTTP server related functions
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t httpReadRequestHeader(HttpConnection *connection);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t httpParseRequestLine(HttpConnection *connection, char_t *requestLine);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t httpReadHeaderField(HttpConnection *connection,
   char_t *buffer, size_t size, char_t *firstChar);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void httpParseHeaderField(HttpConnection *connection,
   const char_t *name, char_t *value);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void httpParseConnectionField(HttpConnection *connection,
   char_t *value);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void httpParseContentTypeField(HttpConnection *connection,
   char_t *value);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void httpParseAcceptEncodingField(HttpConnection *connection,
   char_t *value);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void httpParseCookieField(HttpConnection *connection, char_t *value);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t httpReadChunkSize(HttpConnection *connection);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \false;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void httpInitResponseHeader(HttpConnection *connection);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t httpFormatResponseHeader(HttpConnection *connection, char_t *buffer);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t httpSend(HttpConnection *connection,
   const void *data, size_t length, uint_t flags);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t httpReceive(HttpConnection *connection,
   void *data, size_t size, size_t *received, uint_t flags);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void httpGetAbsolutePath(HttpConnection *connection,
   const char_t *relative, char_t *absolute, size_t maxLen);

/*@
   requires valid_read_string(filename);
   requires \initialized(filename+(0 .. strlen(filename)));
   requires valid_read_string(extension);
   requires \initialized(extension+(0 .. strlen(extension)));
   terminates \true;
   exits \false;
   assigns \result \from indirect:filename, indirect:extension,
      indirect:filename[0 .. strlen(filename)], indirect:extension[0 .. strlen(extension)];
   ensures \result == FALSE || \result == TRUE;
   ensures (uint_t)strlen(filename) < (uint_t)strlen(extension) ==> \result == FALSE;
*/
bool_t httpCompExtension(const char_t *filename, const char_t *extension);

/*@
   requires input != \null && output != \null ==> \valid_read(input);
   requires input != \null && output != \null ==> \initialized(input);
   requires input != \null && output != \null && outputSize > 0 ==> valid_read_string(input);
   requires input != \null && output != \null && outputSize > 0 ==> \initialized(input+(0 .. strlen(input)));
   requires input != \null && output != \null && outputSize > 0 ==> \valid(output+(0 .. outputSize-1));
   requires input != \null && output != \null && outputSize > 0 ==>
      (\separated(input+(0 .. strlen(input)),output+(0 .. outputSize-1)) ||
       (\base_addr(output)==\base_addr(input) && output<=input));
   //The existing strtoul model may modify errno; preserve unread input.
   requires input != \null && output != \null && outputSize > 0 ==>
      \separated(input+(0 .. strlen(input)), &__fc_errno);
   terminates \true;
   exits \false;
   behavior invalid:
      assumes input == \null || output == \null;
      assigns \result \from indirect:input,indirect:output;
      ensures \result == ERROR_INVALID_PARAMETER;
   behavior zero:
      assumes input != \null && output != \null && outputSize == 0;
      assigns \result \from indirect:input,indirect:output,indirect:outputSize,indirect:input[0];
      ensures \result == ERROR_FAILURE;
   behavior decode:
      assumes input != \null && output != \null && outputSize > 0;
      assigns output[0 .. outputSize-1] \from output[0 .. outputSize-1],input[0 .. strlen(input)],outputSize,indirect:input,indirect:output,indirect:input[0 .. strlen(input)];
      assigns __fc_errno \from __fc_errno,input[0 .. strlen(input)],outputSize,indirect:input,indirect:output,indirect:input[0 .. strlen(input)];
      assigns \result \from indirect:input,indirect:output,indirect:outputSize,indirect:input[0 .. strlen(input)];
      ensures \result == NO_ERROR || \result == ERROR_FAILURE;
      ensures \result == ERROR_FAILURE ==> \initialized(output+(0 .. outputSize-1));
      ensures \result == NO_ERROR ==> (\exists integer k; 0<=k<outputSize && output[k]==0 && \initialized(output+(0 .. k)));
      ensures \old(input[0])==0 ==> (\result==NO_ERROR && output[0]==0 && \initialized(output));
   complete behaviors;
   disjoint behaviors;
*/
error_t httpDecodePercentEncodedString(const char_t *input,
   char_t *output, size_t outputSize);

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
void httpConvertArrayToHexString(const uint8_t *input,
   size_t inputLen, char_t *output);

//C++ guard
#ifdef __cplusplus
}
#endif

#endif
