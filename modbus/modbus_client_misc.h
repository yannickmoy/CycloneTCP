/**
 * @file modbus_client_misc.h
 * @brief Helper functions for Modbus/TCP client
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

#ifndef _MODBUS_CLIENT_MISC_H
#define _MODBUS_CLIENT_MISC_H

//Dependencies
#include "core/net.h"
#include "modbus/modbus_client.h"

//C++ guard
#ifdef __cplusplus
extern "C" {
#endif

//Modbus/TCP client related functions
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t modbusClientTransaction(ModbusClientContext *context);
/*@
   requires \valid(context);
   requires \initialized(&context->responseAduLen);
   requires context->responseAduLen <= sizeof(context->responseAdu);
   requires \initialized(context->responseAdu + (0 .. context->responseAduLen-1));
   requires \initialized(&context->requestAduLen);
   requires context->requestAduLen <= sizeof(context->requestAdu);
   requires \initialized(context->requestAdu + (0 .. context->requestAduLen-1));
   terminates \true;
   exits \false;
   assigns context->exceptionCode;
*/
error_t modbusClientCheckResp(ModbusClientContext *context);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t modbusClientFormatMbapHeader(ModbusClientContext *context,
   size_t length);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t modbusClientParseMbapHeader(ModbusClientContext *context);

/*@
   requires \valid(context);
   terminates \true;
   exits \false;
   assigns \result \from context;
   ensures \result == context->requestAdu + sizeof(ModbusHeader);
   ensures \valid((uint8_t *) \result + (0 .. MODBUS_MAX_PDU_SIZE-1));
*/
void *modbusClientGetRequestPdu(ModbusClientContext *context);
/*@
   requires \valid(context);
   requires \initialized(&context->responseAduLen);
   requires context->responseAduLen <= sizeof(context->responseAdu);
   requires \initialized(context->responseAdu + (0 .. context->responseAduLen-1));
   requires \valid(length);
   requires \separated(context, length);
   terminates \true;
   exits \false;
   assigns *length \from context->responseAduLen,
      indirect:context->responseAduLen, indirect:context, indirect:length;
   assigns \result \from context;
   ensures \initialized(length);
   ensures \result == context->responseAdu + sizeof(ModbusHeader);
   ensures *length == (context->responseAduLen >= sizeof(ModbusHeader) ?
    context->responseAduLen-sizeof(ModbusHeader) : 0);
*/
void *modbusClientGetResponsePdu(ModbusClientContext *context, size_t *length);

/*@
#if defined(_OS_PORT_NONE_H)
#if (NET_RTOS_SUPPORT == DISABLED)
   requires \valid_read(context);
   requires \initialized(&context->timestamp);
   requires \initialized(&context->timeout);
   requires \initialized(&systemTicks);
   terminates \true;
   exits \false;
   assigns \result \from indirect:context,indirect:context->timestamp,indirect:context->timeout,indirect:systemTicks;
   ensures \result == ERROR_TIMEOUT || \result == ERROR_WOULD_BLOCK;
#else
   terminates \true;
   exits \false;
   assigns \result \from \nothing;
   ensures \result == ERROR_TIMEOUT;
#endif
#endif
*/
error_t modbusClientCheckTimeout(ModbusClientContext *context);

//C++ guard
#ifdef __cplusplus
}
#endif

#endif
