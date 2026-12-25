/**
 * @file ftp_server_commands.h
 * @brief FTP server (command processing)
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

#ifndef _FTP_SERVER_COMMANDS_H
#define _FTP_SERVER_COMMANDS_H

//Dependencies
#include "core/net.h"
#include "ftp/ftp_server.h"

//C++ guard
#ifdef __cplusplus
extern "C" {
#endif

//FTP server related functions
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void ftpServerProcessCommand(FtpClientConnection *connection);

/*@
   requires \valid(connection->response+(0 .. 18));
   terminates \true;
   exits \false;
   assigns connection->response[0 .. 18] \from indirect:connection;
   ensures \initialized(connection->response+(0 .. 18));
   ensures connection->response[0]==50 && connection->response[1]==48 && connection->response[2]==48 && connection->response[3]==32 && connection->response[4]==67 && connection->response[5]==111 && connection->response[6]==109 && connection->response[7]==109 && connection->response[8]==97 && connection->response[9]==110 && connection->response[10]==100 && connection->response[11]==32 && connection->response[12]==111 && connection->response[13]==107 && connection->response[14]==97 && connection->response[15]==121 && connection->response[16]==13 && connection->response[17]==10 && connection->response[18]==0;
   ensures connection->response[18]==0;
*/
void ftpServerProcessNoop(FtpClientConnection *connection, char_t *param);
/*@
   requires \valid(connection->response+(0 .. 19));
   terminates \true;
   exits \false;
   assigns connection->response[0 .. 19] \from indirect:connection;
   ensures \initialized(connection->response+(0 .. 19));
   ensures connection->response[0]==50 && connection->response[1]==49 && connection->response[2]==53 && connection->response[3]==32 && connection->response[4]==85 && connection->response[5]==78 && connection->response[6]==73 && connection->response[7]==88 && connection->response[8]==32 && connection->response[9]==84 && connection->response[10]==121 && connection->response[11]==112 && connection->response[12]==101 && connection->response[13]==58 && connection->response[14]==32 && connection->response[15]==76 && connection->response[16]==56 && connection->response[17]==13 && connection->response[18]==10 && connection->response[19]==0;
   ensures connection->response[19]==0;
*/
void ftpServerProcessSyst(FtpClientConnection *connection, char_t *param);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \true;
   exits \false;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void ftpServerProcessFeat(FtpClientConnection *connection, char_t *param);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void ftpServerProcessAuth(FtpClientConnection *connection, char_t *param);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void ftpServerProcessPbsz(FtpClientConnection *connection, char_t *param);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void ftpServerProcessProt(FtpClientConnection *connection, char_t *param);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \true;
   exits \false;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void ftpServerProcessType(FtpClientConnection *connection, char_t *param);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \true;
   exits \false;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void ftpServerProcessStru(FtpClientConnection *connection, char_t *param);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \true;
   exits \false;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void ftpServerProcessMode(FtpClientConnection *connection, char_t *param);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void ftpServerProcessUser(FtpClientConnection *connection, char_t *param);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void ftpServerProcessPass(FtpClientConnection *connection, char_t *param);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void ftpServerProcessRein(FtpClientConnection *connection, char_t *param);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void ftpServerProcessQuit(FtpClientConnection *connection, char_t *param);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void ftpServerProcessPort(FtpClientConnection *connection, char_t *param);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void ftpServerProcessEprt(FtpClientConnection *connection, char_t *param);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void ftpServerProcessPasv(FtpClientConnection *connection, char_t *param);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void ftpServerProcessEpsv(FtpClientConnection *connection, char_t *param);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void ftpServerProcessAbor(FtpClientConnection *connection, char_t *param);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void ftpServerProcessPwd(FtpClientConnection *connection, char_t *param);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void ftpServerProcessCwd(FtpClientConnection *connection, char_t *param);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void ftpServerProcessCdup(FtpClientConnection *connection, char_t *param);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void ftpServerProcessList(FtpClientConnection *connection, char_t *param);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void ftpServerProcessNlst(FtpClientConnection *connection, char_t *param);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void ftpServerProcessMkd(FtpClientConnection *connection, char_t *param);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void ftpServerProcessRmd(FtpClientConnection *connection, char_t *param);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void ftpServerProcessSize(FtpClientConnection *connection, char_t *param);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void ftpServerProcessRetr(FtpClientConnection *connection, char_t *param);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void ftpServerProcessStor(FtpClientConnection *connection, char_t *param);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void ftpServerProcessAppe(FtpClientConnection *connection, char_t *param);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void ftpServerProcessRnfr(FtpClientConnection *connection, char_t *param);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void ftpServerProcessRnto(FtpClientConnection *connection, char_t *param);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void ftpServerProcessDele(FtpClientConnection *connection, char_t *param);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void ftpServerProcessUnknownCmd(FtpClientConnection *connection, char_t *param);

//C++ guard
#ifdef __cplusplus
}
#endif

#endif
