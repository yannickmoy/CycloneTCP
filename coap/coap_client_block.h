/**
 * @file coap_client_block.h
 * @brief CoAP block-wise transfer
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

#ifndef _COAP_CLIENT_BLOCK_H
#define _COAP_CLIENT_BLOCK_H

//Dependencies
#include "core/net.h"
#include "coap/coap_client.h"

//C++ guard
#ifdef __cplusplus
extern "C" {
#endif

//CoAP client related functions
#if defined(_OS_PORT_NONE_H)
/*@
   requires request == \null || \valid(request);
   requires request != \null ==> \initialized(&request->context);
   requires request != \null ==> \valid(request->context);
   terminates \true;
   exits \false;
   behavior invalid:
      assumes request == \null;
      assigns \result \from indirect:request;
      ensures \result == ERROR_INVALID_PARAMETER;
   behavior success:
      assumes request != \null;
      assigns request->txBlockSzx \from indirect:blockSize, indirect:request;
      assigns \result \from indirect:request;
      ensures \result == NO_ERROR;
      ensures request->txBlockSzx == ((blockSize == 16 ? COAP_BLOCK_SIZE_16 : blockSize == 32 ? COAP_BLOCK_SIZE_32 : blockSize == 64 ? COAP_BLOCK_SIZE_64 : blockSize == 128 ? COAP_BLOCK_SIZE_128 : blockSize == 256 ? COAP_BLOCK_SIZE_256 : blockSize == 512 ? COAP_BLOCK_SIZE_512 : COAP_BLOCK_SIZE_1024) < (COAP_MAX_MSG_SIZE >= COAP_HEADER_SIZE+1024 ? COAP_BLOCK_SIZE_1024 : COAP_MAX_MSG_SIZE >= COAP_HEADER_SIZE+512 ? COAP_BLOCK_SIZE_512 : COAP_MAX_MSG_SIZE >= COAP_HEADER_SIZE+256 ? COAP_BLOCK_SIZE_256 : COAP_MAX_MSG_SIZE >= COAP_HEADER_SIZE+128 ? COAP_BLOCK_SIZE_128 : COAP_MAX_MSG_SIZE >= COAP_HEADER_SIZE+64 ? COAP_BLOCK_SIZE_64 : COAP_MAX_MSG_SIZE >= COAP_HEADER_SIZE+32 ? COAP_BLOCK_SIZE_32 : COAP_BLOCK_SIZE_16) ? (blockSize == 16 ? COAP_BLOCK_SIZE_16 : blockSize == 32 ? COAP_BLOCK_SIZE_32 : blockSize == 64 ? COAP_BLOCK_SIZE_64 : blockSize == 128 ? COAP_BLOCK_SIZE_128 : blockSize == 256 ? COAP_BLOCK_SIZE_256 : blockSize == 512 ? COAP_BLOCK_SIZE_512 : COAP_BLOCK_SIZE_1024) : (COAP_MAX_MSG_SIZE >= COAP_HEADER_SIZE+1024 ? COAP_BLOCK_SIZE_1024 : COAP_MAX_MSG_SIZE >= COAP_HEADER_SIZE+512 ? COAP_BLOCK_SIZE_512 : COAP_MAX_MSG_SIZE >= COAP_HEADER_SIZE+256 ? COAP_BLOCK_SIZE_256 : COAP_MAX_MSG_SIZE >= COAP_HEADER_SIZE+128 ? COAP_BLOCK_SIZE_128 : COAP_MAX_MSG_SIZE >= COAP_HEADER_SIZE+64 ? COAP_BLOCK_SIZE_64 : COAP_MAX_MSG_SIZE >= COAP_HEADER_SIZE+32 ? COAP_BLOCK_SIZE_32 : COAP_BLOCK_SIZE_16));
      ensures \initialized(&request->txBlockSzx);
   complete behaviors;
   disjoint behaviors;
*/
#endif
error_t coapClientSetTxBlockSize(CoapClientRequest *request, uint_t blockSize);
#if defined(_OS_PORT_NONE_H)
/*@
   requires request == \null || \valid(request);
   requires request != \null ==> \initialized(&request->context);
   requires request != \null ==> \valid(request->context);
   terminates \true;
   exits \false;
   behavior invalid:
      assumes request == \null;
      assigns \result \from indirect:request;
      ensures \result == ERROR_INVALID_PARAMETER;
   behavior success:
      assumes request != \null;
      assigns request->rxBlockSzx \from indirect:blockSize, indirect:request;
      assigns \result \from indirect:request;
      ensures \result == NO_ERROR;
      ensures request->rxBlockSzx == ((blockSize == 16 ? COAP_BLOCK_SIZE_16 : blockSize == 32 ? COAP_BLOCK_SIZE_32 : blockSize == 64 ? COAP_BLOCK_SIZE_64 : blockSize == 128 ? COAP_BLOCK_SIZE_128 : blockSize == 256 ? COAP_BLOCK_SIZE_256 : blockSize == 512 ? COAP_BLOCK_SIZE_512 : COAP_BLOCK_SIZE_1024) < (COAP_MAX_MSG_SIZE >= COAP_HEADER_SIZE+1024 ? COAP_BLOCK_SIZE_1024 : COAP_MAX_MSG_SIZE >= COAP_HEADER_SIZE+512 ? COAP_BLOCK_SIZE_512 : COAP_MAX_MSG_SIZE >= COAP_HEADER_SIZE+256 ? COAP_BLOCK_SIZE_256 : COAP_MAX_MSG_SIZE >= COAP_HEADER_SIZE+128 ? COAP_BLOCK_SIZE_128 : COAP_MAX_MSG_SIZE >= COAP_HEADER_SIZE+64 ? COAP_BLOCK_SIZE_64 : COAP_MAX_MSG_SIZE >= COAP_HEADER_SIZE+32 ? COAP_BLOCK_SIZE_32 : COAP_BLOCK_SIZE_16) ? (blockSize == 16 ? COAP_BLOCK_SIZE_16 : blockSize == 32 ? COAP_BLOCK_SIZE_32 : blockSize == 64 ? COAP_BLOCK_SIZE_64 : blockSize == 128 ? COAP_BLOCK_SIZE_128 : blockSize == 256 ? COAP_BLOCK_SIZE_256 : blockSize == 512 ? COAP_BLOCK_SIZE_512 : COAP_BLOCK_SIZE_1024) : (COAP_MAX_MSG_SIZE >= COAP_HEADER_SIZE+1024 ? COAP_BLOCK_SIZE_1024 : COAP_MAX_MSG_SIZE >= COAP_HEADER_SIZE+512 ? COAP_BLOCK_SIZE_512 : COAP_MAX_MSG_SIZE >= COAP_HEADER_SIZE+256 ? COAP_BLOCK_SIZE_256 : COAP_MAX_MSG_SIZE >= COAP_HEADER_SIZE+128 ? COAP_BLOCK_SIZE_128 : COAP_MAX_MSG_SIZE >= COAP_HEADER_SIZE+64 ? COAP_BLOCK_SIZE_64 : COAP_MAX_MSG_SIZE >= COAP_HEADER_SIZE+32 ? COAP_BLOCK_SIZE_32 : COAP_BLOCK_SIZE_16));
      ensures \initialized(&request->rxBlockSzx);
   complete behaviors;
   disjoint behaviors;
*/
#endif
error_t coapClientSetRxBlockSize(CoapClientRequest *request, uint_t blockSize);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t coapClientWriteBody(CoapClientRequest *request, const void *data,
   size_t length, size_t *written, bool_t last);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t coapClientReadBody(CoapClientRequest *request, void *data,
   size_t size, size_t *received);

/*@
   terminates \true;
   exits \false;
   assigns \result \from \nothing;
   ensures \result == (COAP_MAX_MSG_SIZE >= COAP_HEADER_SIZE+1024 ? COAP_BLOCK_SIZE_1024 : COAP_MAX_MSG_SIZE >= COAP_HEADER_SIZE+512 ? COAP_BLOCK_SIZE_512 : COAP_MAX_MSG_SIZE >= COAP_HEADER_SIZE+256 ? COAP_BLOCK_SIZE_256 : COAP_MAX_MSG_SIZE >= COAP_HEADER_SIZE+128 ? COAP_BLOCK_SIZE_128 : COAP_MAX_MSG_SIZE >= COAP_HEADER_SIZE+64 ? COAP_BLOCK_SIZE_64 : COAP_MAX_MSG_SIZE >= COAP_HEADER_SIZE+32 ? COAP_BLOCK_SIZE_32 : COAP_BLOCK_SIZE_16);
*/
CoapBlockSize coapClientGetMaxBlockSize(void);

//C++ guard
#ifdef __cplusplus
}
#endif

#endif
