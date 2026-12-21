/**
 * @file tftp_server_misc.h
 * @brief Helper functions for TFTP server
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

#ifndef _TFTP_SERVER_MISC_H
#define _TFTP_SERVER_MISC_H

//Dependencies
#include "core/net.h"
#include "tftp/tftp_server.h"

//C++ guard
#ifdef __cplusplus
extern "C" {
#endif

//TFTP server related functions
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void tftpServerTick(TftpServerContext *context);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
TftpClientConnection *tftpServerOpenConnection(TftpServerContext *context,
   NetInterface *interface, const IpAddr *clientIpAddr, uint16_t clientPort);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
TftpClientConnection *tftpServerFindConnection(TftpServerContext *context,
   NetInterface *interface, const IpAddr *clientIpAddr, uint16_t clientPort);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void tftpServerCloseConnection(TftpClientConnection *connection);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void tftpServerAcceptRequest(TftpServerContext *context);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void tftpServerProcessPacket(TftpServerContext *context,
   TftpClientConnection *connection);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void tftpServerProcessRrqPacket(TftpServerContext *context,
   NetInterface *interface, const IpAddr *clientIpAddr, uint16_t clientPort,
   const TftpRrqPacket *rrqPacket, size_t length);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void tftpServerProcessWrqPacket(TftpServerContext *context,
   NetInterface *interface, const IpAddr *clientIpAddr, uint16_t clientPort,
   const TftpWrqPacket *wrqPacket, size_t length);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void tftpServerProcessDataPacket(TftpClientConnection *connection,
   const TftpDataPacket *dataPacket, size_t length);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void tftpServerProcessAckPacket(TftpClientConnection *connection,
   const TftpAckPacket *ackPacket, size_t length);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void tftpServerProcessErrorPacket(TftpClientConnection *connection,
   const TftpErrorPacket *errorPacket, size_t length);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t tftpServerSendDataPacket(TftpClientConnection *connection);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t tftpServerSendAckPacket(TftpClientConnection *connection);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t tftpServerSendErrorPacket(TftpClientConnection *connection,
   uint16_t errorCode, const char_t *errorMsg);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t tftpServerRetransmitPacket(TftpClientConnection *connection);

//C++ guard
#ifdef __cplusplus
}
#endif

#endif
