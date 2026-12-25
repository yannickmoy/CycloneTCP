/**
 * @file ftp_server_misc.h
 * @brief Helper functions for FTP server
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

#ifndef _FTP_SERVER_MISC_H
#define _FTP_SERVER_MISC_H

//Dependencies
#include "core/net.h"
#include "ftp/ftp_server.h"

//Time constant
#define FTP_SERVER_180_DAYS (180 * 86400)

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
void ftpServerTick(FtpServerContext *context);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
uint16_t ftpServerGetPassivePort(FtpServerContext *context);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t ftpServerGetPath(FtpClientConnection *connection,
   const char_t *inputPath, char_t *outputPath, size_t maxLen);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
uint_t ftpServerGetFilePermissions(FtpClientConnection *connection,
   const char_t *path);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
size_t ftpServerFormatDirEntry(const FsDirEntry *dirEntry, uint_t perm,
   char_t *buffer);

/*@
   requires \valid_read(connection);
   requires valid_read_string(connection->rootDir+0);
   requires strlen(connection->rootDir+0) < sizeof(connection->rootDir);
   requires \initialized(connection->rootDir + (0 .. strlen(connection->rootDir+0)));
   requires \object_pointer(path);
   requires strlen(connection->rootDir+0) > 0 ==>
      ((\valid_read(path+(0 .. strlen(connection->rootDir+0)-1)) &&
        \initialized(path+(0 .. strlen(connection->rootDir+0)-1))) ||
       (valid_read_string(path) && \initialized(path+(0 .. strlen(path)))));
   requires strlen(connection->rootDir+0) > 0 &&
      strncmp(path,connection->rootDir+0,strlen(connection->rootDir+0)) == 0 ==>
      \valid_read(path+strlen(connection->rootDir+0));
   requires strlen(connection->rootDir+0) > 0 &&
      strncmp(path,connection->rootDir+0,strlen(connection->rootDir+0)) == 0 ==>
      \initialized(path+strlen(connection->rootDir+0));
   terminates \true;
   exits \false;
   ensures \result == FALSE || \result == TRUE;
   behavior empty:
      assumes strlen(connection->rootDir+0) == 0;
      assigns \result \from indirect:connection,indirect:path,
         indirect:connection->rootDir[0 .. strlen(connection->rootDir+0)];
      ensures \result == TRUE;
   behavior mismatch:
      assumes strlen(connection->rootDir+0) > 0;
      assumes strncmp(path,connection->rootDir+0,strlen(connection->rootDir+0)) != 0;
      assigns \result \from indirect:connection,indirect:path,
         indirect:connection->rootDir[0 .. strlen(connection->rootDir+0)],
         indirect:{path[k] | integer k; 0 <= k < strlen(connection->rootDir+0) &&
            (\forall integer j; 0 <= j < k ==> path[j] != 0)};
      ensures \result == FALSE;
   behavior matched:
      assumes strlen(connection->rootDir+0) > 0;
      assumes strncmp(path,connection->rootDir+0,strlen(connection->rootDir+0)) == 0;
      assigns \result \from indirect:connection,indirect:path,
         indirect:connection->rootDir[0 .. strlen(connection->rootDir+0)],
         indirect:path[0 .. strlen(connection->rootDir+0)];
      ensures (\result == TRUE) <==>
         (path[strlen(connection->rootDir+0)] == 0 ||
          path[strlen(connection->rootDir+0)] == '/' ||
          connection->rootDir[strlen(connection->rootDir+0)-1] == '/');
   complete behaviors;
   disjoint behaviors;
*/
bool_t ftpServerIsPathInRootDir(FtpClientConnection *connection,
   const char_t *path);

/*@
   requires \valid_read(context);
   requires valid_read_string(context->rootDir+0);
   requires \initialized(context->rootDir + (0 .. strlen(context->rootDir+0)));
   requires valid_read_string(path);
   requires \initialized(path + (0 .. strlen(path)));
   terminates \true;
   exits \false;
   assigns \result \from path,context->rootDir[0 .. strlen(context->rootDir+0)],
      indirect:context,indirect:path[0 .. strlen(path)];
   ensures valid_read_string(\result);
   behavior identity:
      assumes strlen(context->rootDir+0) <= 1;
      ensures \initialized(\result + (0 .. strlen(\result)));
      ensures \result == path;
   behavior suffix:
      assumes 1 < strlen(context->rootDir+0) < strlen(path);
      ensures \initialized(\result + (0 .. strlen(\result)));
      ensures \result == path + strlen(context->rootDir+0);
   behavior fallback:
      assumes strlen(context->rootDir+0) > 1 && strlen(context->rootDir+0) >= strlen(path);
      ensures \initialized(\result + (0 .. strlen(\result)));
      ensures \valid_read(\result + (0 .. 1));
      ensures \result[0] == '/' && \result[1] == 0;
      ensures strlen(\result) == 1;
   complete behaviors;
   disjoint behaviors;
*/
const char_t *ftpServerStripRootDir(FtpServerContext *context,
   const char_t *path);

/*@
   requires \valid_read(connection);
   requires valid_read_string(connection->rootDir+0);
   requires \initialized(connection->rootDir + (0 .. strlen(connection->rootDir+0)));
   requires valid_read_string(path);
   requires \initialized(path + (0 .. strlen(path)));
   terminates \true;
   exits \false;
   assigns \result \from path,connection->rootDir[0 .. strlen(connection->rootDir+0)],
      indirect:connection,indirect:path[0 .. strlen(path)];
   ensures valid_read_string(\result);
   behavior identity:
      assumes strlen(connection->rootDir+0) <= 1;
      ensures \initialized(\result + (0 .. strlen(\result)));
      ensures \result == path;
   behavior suffix:
      assumes 1 < strlen(connection->rootDir+0) < strlen(path);
      ensures \initialized(\result + (0 .. strlen(\result)));
      ensures \result == path + strlen(connection->rootDir+0);
   behavior fallback:
      assumes strlen(connection->rootDir+0) > 1 && strlen(connection->rootDir+0) >= strlen(path);
      ensures \initialized(\result + (0 .. strlen(\result)));
      ensures \valid_read(\result + (0 .. 1));
      ensures \result[0] == '/' && \result[1] == 0;
      ensures strlen(\result) == 1;
   complete behaviors;
   disjoint behaviors;
*/
const char_t *ftpServerStripUserRootDir(FtpClientConnection *connection,
   const char_t *path);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void ftpServerCloseConnection(FtpClientConnection *connection);

//C++ guard
#ifdef __cplusplus
}
#endif

#endif
