/**
 * @file modbus_server_misc.h
 * @brief Helper functions for Modbus/TCP server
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

#ifndef _MODBUS_SERVER_MISC_H
#define _MODBUS_SERVER_MISC_H

//Dependencies
#include "core/net.h"
#include "modbus/modbus_server.h"

//C++ guard
#ifdef __cplusplus
extern "C" {
#endif

//Modbus/TCP server related functions
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void modbusServerTick(ModbusServerContext *context);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void modbusServerRegisterConnectionEvents(ModbusClientConnection *connection,
   SocketEventDesc *eventDesc);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void modbusServerProcessConnectionEvents(ModbusClientConnection *connection);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t modbusServerParseMbapHeader(ModbusClientConnection *connection);

/*@
   //Finite formatter; any enabled logging backend is required to terminate.
   terminates \true;
#if !defined(MODBUS_TRACE_LEVEL) || (MODBUS_TRACE_LEVEL < 5)
   exits \false;
#else
   exits \true;
#endif
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t modbusServerFormatMbapHeader(ModbusClientConnection *connection,
   size_t length);

void *modbusServerGetRequestPdu(ModbusClientConnection *connection,
   size_t *length);

/*@
   requires \valid_read(connection->responseAdu + (0 .. MODBUS_MAX_ADU_SIZE-1));
   terminates \true;
   exits \false;
   assigns \result \from connection;
   ensures \result == connection->responseAdu + sizeof(ModbusHeader);
   ensures \result != \null;
   ensures \valid_read((uint8_t *)\result + (0 .. MODBUS_MAX_ADU_SIZE-sizeof(ModbusHeader)-1));
   ensures \valid{Pre}(connection->responseAdu + (0 .. MODBUS_MAX_ADU_SIZE-1)) ==>
      \valid((uint8_t *)\result + (0 .. MODBUS_MAX_ADU_SIZE-sizeof(ModbusHeader)-1));
*/
void *modbusServerGetResponsePdu(ModbusClientConnection *connection);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void modbusServerLock(ModbusClientConnection *connection);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void modbusServerUnlock(ModbusClientConnection *connection);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t modbusServerReadCoil(ModbusClientConnection *connection,
   uint16_t address, bool_t *state);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t modbusServerReadDiscreteInput(ModbusClientConnection *connection,
   uint16_t address, bool_t *state);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t modbusServerWriteCoil(ModbusClientConnection *connection,
   uint16_t address, bool_t state, bool_t commit);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t modbusServerReadHoldingReg(ModbusClientConnection *connection,
   uint16_t address, uint16_t *value);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t modbusServerReadInputReg(ModbusClientConnection *connection,
   uint16_t address, uint16_t *value);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t modbusServerWriteReg(ModbusClientConnection *connection,
   uint16_t address, uint16_t value, bool_t commit);

/*@
   terminates \true;
   exits \false;
   assigns \result \from indirect:status;
   ensures translation: \result ==
      (status == ERROR_INVALID_FUNCTION_CODE ? MODBUS_EXCEPTION_ILLEGAL_FUNCTION :
       status == ERROR_INVALID_ADDRESS ? MODBUS_EXCEPTION_ILLEGAL_DATA_ADDRESS :
       status == ERROR_INVALID_VALUE ? MODBUS_EXCEPTION_ILLEGAL_DATA_VALUE :
       status == ERROR_DEVICE_BUSY ? MODBUS_EXCEPTION_SLAVE_DEVICE_BUSY :
       MODBUS_EXCEPTION_SLAVE_DEVICE_FAILURE);
   ensures \result == 1 || \result == 2 || \result == 3 || \result == 4 || \result == 6;
*/
ModbusExceptionCode modbusServerTranslateExceptionCode(error_t status);

//C++ guard
#ifdef __cplusplus
}
#endif

#endif
