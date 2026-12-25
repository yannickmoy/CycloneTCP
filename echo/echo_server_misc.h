/**
 * @file echo_server_misc.h
 * @brief Helper functions for Echo server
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

#ifndef _ECHO_SERVER_MISC_H
#define _ECHO_SERVER_MISC_H

//Dependencies
#include "core/net.h"
#include "echo/echo_server.h"

//C++ guard
#ifdef __cplusplus
extern "C" {
#endif

//Echo server related functions
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void echoServerTick(EchoServerContext *context);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void echoServerAcceptTcpConnection(EchoServerContext *context);

/*@
   requires \valid_read(connection);
   requires \initialized(&connection->state);
   requires connection->state == ECHO_TCP_CONNECTION_STATE_OPEN ==> \initialized(&connection->bufferPos) && \initialized(&connection->bufferLen) && \initialized(&connection->socket);
   requires connection->state == ECHO_TCP_CONNECTION_STATE_OPEN ==> \valid(eventDesc);
   requires connection->state == ECHO_TCP_CONNECTION_STATE_OPEN ==> connection->socket == \null || \object_pointer(connection->socket);
   terminates \true;
   exits \false;
   assigns (&eventDesc->socket)[0 .. (connection->state == ECHO_TCP_CONNECTION_STATE_OPEN ? 0 : -1)],
      (&eventDesc->eventMask)[0 .. (connection->state == ECHO_TCP_CONNECTION_STATE_OPEN ? 0 : -1)];
   behavior inactive:
      assumes connection->state != ECHO_TCP_CONNECTION_STATE_OPEN;
      assigns \nothing;
   behavior active:
      assumes connection->state == ECHO_TCP_CONNECTION_STATE_OPEN;
      assigns eventDesc->socket \from connection->socket,indirect:connection->socket,indirect:connection,indirect:connection->state,indirect:connection->bufferPos,indirect:connection->bufferLen,indirect:eventDesc;
      assigns eventDesc->eventMask \from indirect:connection,indirect:connection->state,indirect:connection->bufferPos,indirect:connection->bufferLen,indirect:eventDesc;
      ensures eventDesc->socket == \old(connection->socket);
      ensures eventDesc->eventMask == (\old(connection->bufferPos) < \old(connection->bufferLen) ? SOCKET_EVENT_TX_READY : SOCKET_EVENT_RX_READY);
      ensures \initialized(&eventDesc->socket);
      ensures \initialized(&eventDesc->eventMask);
   complete behaviors;
   disjoint behaviors;
*/
void echoServerRegisterTcpConnectionEvents(EchoTcpConnection *connection,
   SocketEventDesc *eventDesc);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void echoServerProcessTcpConnectionEvents(EchoTcpConnection *connection);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void echoServerCloseTcpConnection(EchoTcpConnection *connection);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void echoServerProcessUdpDatagram(EchoServerContext *context);

//C++ guard
#ifdef __cplusplus
}
#endif

#endif
