/**
 * @file tftp_client.h
 * @brief TFTP client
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

#ifndef _TFTP_CLIENT_H
#define _TFTP_CLIENT_H

//Dependencies
#include "core/net.h"
#include "tftp/tftp_common.h"

//TFTP client support
#ifndef TFTP_CLIENT_SUPPORT
   #define TFTP_CLIENT_SUPPORT ENABLED
#elif (TFTP_CLIENT_SUPPORT != ENABLED && TFTP_CLIENT_SUPPORT != DISABLED)
   #error TFTP_CLIENT_SUPPORT parameter is not valid
#endif

//TFTP client tick interval
#ifndef TFTP_CLIENT_TICK_INTERVAL
   #define TFTP_CLIENT_TICK_INTERVAL 500
#elif (TFTP_CLIENT_TICK_INTERVAL < 100)
   #error TFTP_CLIENT_TICK_INTERVAL parameter is not valid
#endif

//Maximum number of retransmissions of packets
#ifndef TFTP_CLIENT_MAX_RETRIES
   #define TFTP_CLIENT_MAX_RETRIES 5
#elif (TFTP_CLIENT_MAX_RETRIES < 1)
   #error TFTP_CLIENT_MAX_RETRIES parameter is not valid
#endif

//Retransmission timeout
#ifndef TFTP_CLIENT_TIMEOUT
   #define TFTP_CLIENT_TIMEOUT 5000
#elif (TFTP_CLIENT_TIMEOUT < 1000)
   #error TFTP_CLIENT_TIMEOUT parameter is not valid
#endif

//Additional delay before closing the connection (when sending the final ACK)
#ifndef TFTP_CLIENT_FINAL_DELAY
   #define TFTP_CLIENT_FINAL_DELAY 10000
#elif (TFTP_CLIENT_FINAL_DELAY < 1000)
   #error TFTP_CLIENT_FINAL_DELAY parameter is not valid
#endif

//Application specific context
#ifndef TFTP_CLIENT_CONTEXT_PRIVATE
   #define TFTP_CLIENT_CONTEXT_PRIVATE
#endif

//Block size
#define TFTP_CLIENT_BLOCK_SIZE 512
//Maximum size of TFTP packets
#define TFTP_CLIENT_MAX_PACKET_SIZE (sizeof(TftpDataPacket) + TFTP_CLIENT_BLOCK_SIZE)

//C++ guard
#ifdef __cplusplus
extern "C" {
#endif


/**
 * @brief File access modes
 **/

typedef enum
{
   TFTP_FILE_MODE_READ     = 0,
   TFTP_FILE_MODE_WRITE    = 1,
   TFTP_FILE_MODE_OCTET    = 0,
   TFTP_FILE_MODE_NETASCII = 2
} TftpFileMode;


/**
 * @brief TFTP client state
 **/

typedef enum
{
   TFTP_CLIENT_STATE_CLOSED    = 0,
   TFTP_CLIENT_STATE_RRQ       = 1,
   TFTP_CLIENT_STATE_WRQ       = 2,
   TFTP_CLIENT_STATE_DATA      = 3,
   TFTP_CLIENT_STATE_ACK       = 4,
   TFTP_CLIENT_STATE_LAST_DATA = 5,
   TFTP_CLIENT_STATE_COMPLETE  = 6,
   TFTP_CLIENT_STATE_ERROR     = 7
} TftpClientState;


/**
 * @brief TFTP client context
 **/

typedef struct
{
   NetContext *netContext;                         ///<TCP/IP stack context
   NetInterface *interface;                        ///<Underlying network interface
   IpAddr serverIpAddr;
   uint16_t serverPort;
   uint16_t serverTid;
   Socket *socket;                                 ///<Underlying UDP socket
   TftpClientState state;                          ///<TFTP client state
   uint16_t block;                                 ///<Block number
   systime_t timestamp;                            ///<Time stamp to manage retransmissions
   uint_t retransmitCount;                         ///<Retransmission counter
   uint8_t inPacket[TFTP_CLIENT_MAX_PACKET_SIZE];  ///<Incoming TFTP packet
   size_t inPacketLen;                             ///<Length of the outgoing packet
   size_t inDataLen;
   size_t inDataPos;
   uint8_t outPacket[TFTP_CLIENT_MAX_PACKET_SIZE]; ///<Outgoing TFTP packet
   size_t outPacketLen;                            ///<Length of the outgoing packet
   size_t outDataLen;
   TFTP_CLIENT_CONTEXT_PRIVATE                     ///<Application specific context
} TftpClientContext;


//TFTP client related functions
error_t tftpClientInit(TftpClientContext *context);

/*@
   requires context != \null ==> \valid(context);
   terminates \true;
   exits \false;
   behavior invalid:
      assumes context == \null;
      assigns \result \from indirect:context;
      ensures \result == ERROR_INVALID_PARAMETER;
   behavior success:
      assumes context != \null;
      assigns context->interface \from interface,indirect:context;
      assigns \result \from indirect:context;
      ensures \result == NO_ERROR;
      ensures context->interface == interface;
      ensures \initialized(&context->interface);
   complete behaviors;
   disjoint behaviors;
*/
error_t tftpClientBindToInterface(TftpClientContext *context,
   NetInterface *interface);

/*@
   requires context!=\null && serverIpAddr!=\null ==> \valid_read(&context->state);
   requires context!=\null && serverIpAddr!=\null ==> \initialized(&context->state);
   requires context!=\null && serverIpAddr!=\null && context->state==TFTP_CLIENT_STATE_CLOSED ==> \valid(&context->serverIpAddr);
   requires context!=\null && serverIpAddr!=\null && context->state==TFTP_CLIENT_STATE_CLOSED ==> \valid(&context->serverPort);
   requires context!=\null && serverIpAddr!=\null && context->state==TFTP_CLIENT_STATE_CLOSED ==> \valid_read(serverIpAddr);
   requires context!=\null && serverIpAddr!=\null && context->state==TFTP_CLIENT_STATE_CLOSED ==> \initialized(serverIpAddr);
   requires context!=\null && serverIpAddr!=\null && context->state==TFTP_CLIENT_STATE_CLOSED ==> (serverIpAddr==&context->serverIpAddr || \separated(serverIpAddr,&context->serverIpAddr));
   terminates \true;
   exits \false;
   behavior invalid:
      assumes context==\null || serverIpAddr==\null;
      assigns \result \from indirect:context,indirect:serverIpAddr;
      ensures \result==ERROR_INVALID_PARAMETER;
   behavior wrong_state:
      assumes context!=\null && serverIpAddr!=\null && context->state!=TFTP_CLIENT_STATE_CLOSED;
      assigns \result \from indirect:context,indirect:serverIpAddr,indirect:context->state;
      ensures \result==ERROR_WRONG_STATE;
   behavior success:
      assumes context!=\null && serverIpAddr!=\null && context->state==TFTP_CLIENT_STATE_CLOSED;
      assigns context->serverIpAddr \from *serverIpAddr,indirect:context,indirect:serverIpAddr,indirect:context->state;
      assigns context->serverPort \from serverPort,indirect:context,indirect:serverIpAddr,indirect:context->state;
      assigns \result \from indirect:context,indirect:serverIpAddr,indirect:context->state;
      ensures \result==NO_ERROR;
      ensures context->serverIpAddr==\old(*serverIpAddr);
      ensures context->serverPort==serverPort;
      ensures \initialized(&context->serverIpAddr);
      ensures \initialized(&context->serverPort);
   complete behaviors;
   disjoint behaviors;
*/
error_t tftpClientConnect(TftpClientContext *context,
   const IpAddr *serverIpAddr, uint16_t serverPort);

error_t tftpClientOpenFile(TftpClientContext *context,
   const char_t *filename, uint_t mode);

error_t tftpClientWriteFile(TftpClientContext *context,
   const void *data, size_t length, size_t *written, uint_t flags);

error_t tftpClientFlushFile(TftpClientContext *context);

error_t tftpClientReadFile(TftpClientContext *context,
   void *data, size_t size, size_t *received, uint_t flags);

error_t tftpClientCloseFile(TftpClientContext *context);

void tftpClientDeinit(TftpClientContext *context);

//C++ guard
#ifdef __cplusplus
}
#endif

#endif
