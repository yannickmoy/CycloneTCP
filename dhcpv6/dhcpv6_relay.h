/**
 * @file dhcpv6_relay.h
 * @brief DHCPv6 relay agent (Dynamic Host Configuration Protocol for IPv6)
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

#ifndef _DHCPV6_RELAY_H
#define _DHCPV6_RELAY_H

//Dependencies
#include "dhcpv6/dhcpv6_common.h"
#include "core/socket.h"

//DHCPv6 relay agent support
#ifndef DHCPV6_RELAY_SUPPORT
   #define DHCPV6_RELAY_SUPPORT DISABLED
#elif (DHCPV6_RELAY_SUPPORT != ENABLED && DHCPV6_RELAY_SUPPORT != DISABLED)
   #error DHCPV6_RELAY_SUPPORT parameter is not valid
#endif

//Stack size required to run the DHCPv6 relay agent
#ifndef DHCPV6_RELAY_STACK_SIZE
   #define DHCPV6_RELAY_STACK_SIZE 500
#elif (DHCPV6_RELAY_STACK_SIZE < 1)
   #error DHCPV6_RELAY_STACK_SIZE parameter is not valid
#endif

//Priority at which the DHCPv6 relay agent should run
#ifndef DHCPV6_RELAY_PRIORITY
   #define DHCPV6_RELAY_PRIORITY OS_TASK_PRIORITY_NORMAL
#endif

//Maximum number of client-facing interfaces
#ifndef DHCPV6_RELAY_MAX_CLIENT_INTERFACES
   #define DHCPV6_RELAY_MAX_CLIENT_INTERFACES 8
#elif (DHCPV6_RELAY_MAX_CLIENT_INTERFACES < 1)
   #error DHCPV6_RELAY_MAX_CLIENT_INTERFACES parameter is not valid
#endif

//The amount of overhead added by relay forwarding
#define DHCPV6_RELAY_FORWARDING_OVERHEAD (sizeof(Dhcpv6RelayMessage) + \
   2 * sizeof(Dhcpv6Option) + sizeof(uint32_t))

//C++ guard
#ifdef __cplusplus
extern "C" {
#endif


/**
 * @brief DHCPv6 relay agent settings
 **/

typedef struct
{
   OsTaskParameters task;                                              ///<Task parameters
   NetInterface *serverInterface;                                      ///<Network-facing interface
   uint_t numClientInterfaces;                                         ///<Number of client-facing interfaces
   NetInterface *clientInterfaces[DHCPV6_RELAY_MAX_CLIENT_INTERFACES]; ///<Client-facing interfaces
   Ipv6Addr serverIpAddr;                                              ///<Address to be used when relaying messages to the server
} Dhcpv6RelaySettings;


/**
 * @brief DHCPv6 relay agent context
 **/

typedef struct
{
   NetContext *netContext;                                             ///<TCP/IP stack context
   NetInterface *serverInterface;                                      ///<Network-facing interface
   uint_t numClientInterfaces;                                         ///<Number of client-facing interfaces
   NetInterface *clientInterfaces[DHCPV6_RELAY_MAX_CLIENT_INTERFACES]; ///<Client-facing interfaces
   Ipv6Addr serverIpAddr;                                              ///<Address to be used when relaying messages to the server
   Socket *serverSocket;                                               ///<Socket that handles the network-facing interface
   Socket *clientSockets[DHCPV6_RELAY_MAX_CLIENT_INTERFACES];          ///<Sockets that handle client-facing interfaces
   SocketEventDesc eventDesc[DHCPV6_RELAY_MAX_CLIENT_INTERFACES + 1];  ///<The events the application is interested in
   bool_t running;                                                     ///<Operational state of the DHCPv6 relay agent
   bool_t stop;                                                        ///<Stop request
   OsEvent event;                                                      ///<Event object used to poll the sockets
   OsTaskParameters taskParams;                                        ///<Task parameters
   OsTaskId taskId;                                                    ///<Task identifier
   uint8_t buffer[DHCPV6_MAX_MSG_SIZE];                                ///<Scratch buffer to store DHCPv6 messages
} Dhcpv6RelayContext;


//DHCPv6 relay agent related functions
#if defined(_OS_PORT_NONE_H)
/*@
   requires writable_settings: \valid(settings);
   requires representable_count: DHCPV6_RELAY_MAX_CLIENT_INTERFACES <= UINT_MAX;
   terminates \true;
   exits \false;
   assigns settings->task \from OS_TASK_DEFAULT_PARAMS,indirect:settings;
   assigns settings->serverInterface,settings->numClientInterfaces,settings->clientInterfaces[0 .. DHCPV6_RELAY_MAX_CLIENT_INTERFACES - 1] \from indirect:settings;
   assigns settings->serverIpAddr \from DHCPV6_ALL_SERVERS_ADDR,indirect:settings;
   ensures settings->task.stackSize==DHCPV6_RELAY_STACK_SIZE;
   ensures settings->task.priority==DHCPV6_RELAY_PRIORITY;
   ensures \initialized(&settings->task.stackSize) && \initialized(&settings->task.priority);
   ensures settings->serverInterface==\null;
   ensures \initialized(&settings->serverInterface);
   ensures settings->numClientInterfaces==0;
   ensures \initialized(&settings->numClientInterfaces);
   ensures \forall integer k; 0 <= k < DHCPV6_RELAY_MAX_CLIENT_INTERFACES ==> settings->clientInterfaces[k]==\null;
   ensures \initialized(&settings->clientInterfaces[0 .. DHCPV6_RELAY_MAX_CLIENT_INTERFACES - 1]);
   ensures settings->serverIpAddr==DHCPV6_ALL_SERVERS_ADDR;
   ensures \initialized(&settings->serverIpAddr);
*/
#endif
void dhcpv6RelayGetDefaultSettings(Dhcpv6RelaySettings *settings);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t dhcpv6RelayInit(Dhcpv6RelayContext *context,
   const Dhcpv6RelaySettings *settings);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t dhcpv6RelayStart(Dhcpv6RelayContext *context);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t dhcpv6RelayStop(Dhcpv6RelayContext *context);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void dhcpv6RelayTask(Dhcpv6RelayContext *context);

/*@
#if defined(_OS_PORT_NONE_H)
   requires context==\null || \valid((char *)context+(0..sizeof(*context)-1));
   terminates \true;
   exits \false;
   behavior absent:
      assumes context==\null;
      assigns \nothing;
   behavior present:
      assumes context!=\null;
      assigns ((char *)context)[0..sizeof(*context)-1] \from indirect:context;
      ensures \initialized((char *)context+(0..sizeof(*context)-1));
      ensures \forall integer k;0<=k<sizeof(*context) ==> ((char *)context)[k]==0;
   complete behaviors;
   disjoint behaviors;
#else
   terminates \false;
   exits \true;
#endif
*/
void dhcpv6RelayDeinit(Dhcpv6RelayContext *context);

//C++ guard
#ifdef __cplusplus
}
#endif

#endif
