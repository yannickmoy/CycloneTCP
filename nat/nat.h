/**
 * @file nat.h
 * @brief NAT (IP Network Address Translator)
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

#ifndef _NAT_H
#define _NAT_H

//Dependencies
#include "core/net.h"

//NAT support
#ifndef NAT_SUPPORT
   #define NAT_SUPPORT DISABLED
#elif (NAT_SUPPORT != ENABLED && NAT_SUPPORT != DISABLED)
   #error NAT_SUPPORT parameter is not valid
#endif

//NAT support
#ifndef NAT_MAX_PRIVATE_INTERFACES
   #define NAT_MAX_PRIVATE_INTERFACES 4
#elif (NAT_MAX_PRIVATE_INTERFACES < 1)
   #error NAT_MAX_PRIVATE_INTERFACES parameter is not valid
#endif

//NAT tick interval
#ifndef NAT_TICK_INTERVAL
   #define NAT_TICK_INTERVAL 1000
#elif (NAT_TICK_INTERVAL < 10)
   #error NAT_TICK_INTERVAL parameter is not valid
#endif

//TCP session timeout
#ifndef NAT_TCP_SESSION_TIMEOUT
   #define NAT_TCP_SESSION_TIMEOUT 120000
#elif (NAT_TCP_SESSION_TIMEOUT < 1000)
   #error NAT_TCP_SESSION_TIMEOUT parameter is not valid
#endif

//UDP session timeout
#ifndef NAT_UDP_SESSION_TIMEOUT
   #define NAT_UDP_SESSION_TIMEOUT 120000
#elif (NAT_UDP_SESSION_TIMEOUT < 1000)
   #error NAT_UDP_SESSION_TIMEOUT parameter is not valid
#endif

//ICMP session timeout
#ifndef NAT_ICMP_SESSION_TIMEOUT
   #define NAT_ICMP_SESSION_TIMEOUT 10000
#elif (NAT_ICMP_SESSION_TIMEOUT < 1000)
   #error NAT_ICMP_SESSION_TIMEOUT parameter is not valid
#endif

//TCP/UDP port range (lower limit)
#ifndef NAT_TCP_UDP_PORT_MIN
   #define NAT_TCP_UDP_PORT_MIN 32768
#elif (NAT_TCP_UDP_PORT_MIN < 1024)
   #error NAT_TCP_UDP_PORT_MIN parameter is not valid
#endif

//TCP/UDP port range (upper limit)
#ifndef NAT_TCP_UDP_PORT_MAX
   #define NAT_TCP_UDP_PORT_MAX 49151
#elif (NAT_TCP_UDP_PORT_MAX <= NAT_TCP_UDP_PORT_MIN || NAT_TCP_UDP_PORT_MAX > 65535)
   #error NAT_TCP_UDP_PORT_MAX parameter is not valid
#endif

//ICMP query identifier range (lower limit)
#ifndef NAT_ICMP_QUERY_ID_MIN
   #define NAT_ICMP_QUERY_ID_MIN 32768
#elif (NAT_ICMP_QUERY_ID_MIN < 0)
   #error NAT_ICMP_QUERY_ID_MIN parameter is not valid
#endif

//ICMP query identifier range (upper limit)
#ifndef NAT_ICMP_QUERY_ID_MAX
   #define NAT_ICMP_QUERY_ID_MAX 65535
#elif (NAT_ICMP_QUERY_ID_MAX <= NAT_ICMP_QUERY_ID_MIN || NAT_ICMP_QUERY_ID_MAX > 65535)
   #error NAT_ICMP_QUERY_ID_MAX parameter is not valid
#endif

//C++ guard
#ifdef __cplusplus
extern "C" {
#endif


/**
 * @brief IP packet
 **/

typedef struct
{
   NetInterface *interface;
   const NetBuffer *buffer;
   size_t offset;
   Ipv4Protocol protocol;
   Ipv4Addr srcIpAddr;
   uint16_t srcPort;
   Ipv4Addr destIpAddr;
   uint16_t destPort;
   uint16_t icmpType;
   uint16_t icmpQueryId;
   uint8_t ttl;
   uint8_t tos;
} NatIpPacket;


/**
 * @brief Port redirection rule
 **/

typedef struct
{
   Ipv4Protocol protocol;          ///<Transport protocol (TCP or UDP)
   uint16_t publicPortMin;         ///<Public port range to be redirected (lower value)
   uint16_t publicPortMax;         ///<Public port range to be redirected (upper value)
   NetInterface *privateInterface; ///<Destination interface
   Ipv4Addr privateIpAddr;         ///<Destination IP address
   uint16_t privatePortMin;        ///<Destination port (lower value)
   uint16_t privatePortMax;        ///<Destination port (upper value)
} NatPortForwardingRule;


/**
 * @brief NAT session
 **/

typedef struct
{
   Ipv4Protocol protocol;          ///<IP protocol (TCP, UDP or ICMP)
   NetInterface *privateInterface; ///<Private interface
   Ipv4Addr privateIpAddr;         ///<Internal IP address
   uint16_t privatePort;           ///<Internal TCP or UDP port number
   uint16_t privateIcmpQueryId;    ///<Internal ICMP query identifier
   Ipv4Addr publicIpAddr;          ///<External IP address
   uint16_t publicPort;            ///<External TCP or UDP port number
   uint16_t publicIcmpQueryId;     ///<External ICMP query identifier
   Ipv4Addr remoteIpAddr;          ///<Remote IP address
   uint16_t remotePort;            ///<Remote TCP or UDP port number
   systime_t timestamp;            ///<Timestamp to manage session timeout
} NatSession;


/**
 * @brief NAT settings
 **/

typedef struct
{
   NetInterface *publicInterface;                               ///<Public interface
   uint_t publicIpAddrIndex;                                    ///<Index of the public IP address to use
   NetInterface *privateInterfaces[NAT_MAX_PRIVATE_INTERFACES]; ///<Private interfaces
   uint_t numPrivateInterfaces;                                 ///<Number of private interfaces
   NatPortForwardingRule *portForwardingRules;                  ///<Port redirection rules
   uint_t numPortForwardingRules;                               ///<Number of port redirection rules
   NatSession *sessions;                                        ///<NAT sessions (initiated from a private host)
   uint_t numSessions;                                          ///<Number of NAT sessions
} NatSettings;


/**
 * @brief NAT context
 **/

typedef struct
{
   NetContext *netContext;                                      ///<TCP/IP stack context
   NetInterface *publicInterface;                               ///<Public interface
   uint_t publicIpAddrIndex;                                    ///<Index of the public IP address to use
   NetInterface *privateInterfaces[NAT_MAX_PRIVATE_INTERFACES]; ///<Private interfaces
   uint_t numPrivateInterfaces;                                 ///<Number of private interfaces
   NatPortForwardingRule *portForwardingRules;                  ///<Port redirection rules
   uint_t numPortForwardingRules;                               ///<Number of port redirection rules
   NatSession *sessions;                                        ///<NAT sessions (initiated from a private host)
   uint_t numSessions;                                          ///<Number of NAT sessions
   bool_t running;                                              ///<Operational state of the NAT
} NatContext;


//NAT related functions
/*@
   requires \valid(settings);
   terminates \true;
   exits \false;
   assigns settings->publicInterface, settings->publicIpAddrIndex, settings->numPrivateInterfaces, settings->numPortForwardingRules, settings->portForwardingRules, settings->numSessions, settings->sessions \from indirect:settings;
   ensures settings->publicInterface==\null;
   ensures \initialized(&settings->publicInterface);
   ensures settings->publicIpAddrIndex==0;
   ensures \initialized(&settings->publicIpAddrIndex);
   ensures settings->numPrivateInterfaces==0;
   ensures \initialized(&settings->numPrivateInterfaces);
   ensures settings->numPortForwardingRules==0;
   ensures \initialized(&settings->numPortForwardingRules);
   ensures settings->portForwardingRules==\null;
   ensures \initialized(&settings->portForwardingRules);
   ensures settings->numSessions==0;
   ensures \initialized(&settings->numSessions);
   ensures settings->sessions==\null;
   ensures \initialized(&settings->sessions);
*/
void natGetDefaultSettings(NatSettings *settings);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t natInit(NatContext *context, const NatSettings *settings);

/*@
#if defined(_OS_PORT_NONE_H)
   requires context != \null && publicInterface != \null ==> \valid(context);
   requires context != \null && publicInterface != \null ==> \initialized(&context->netContext);
   requires context != \null && publicInterface != \null ==> \valid(context->netContext);
   requires context != \null && publicInterface != \null ==> \initialized(&context->numSessions);
   requires context != \null && publicInterface != \null && context->numSessions > 0 ==> \initialized(&context->sessions);
   requires context != \null && publicInterface != \null && context->numSessions > 0 ==> \valid(context->sessions + (0 .. context->numSessions-1));
   requires context != \null && publicInterface != \null && context->numSessions > 0 ==>
      \separated(&context->netContext, &context->publicInterface, &context->numSessions, &context->sessions,
         &context->sessions[0 .. context->numSessions-1].protocol);
   terminates \true;
   exits \false;
   behavior absent:
      assumes context == \null || publicInterface == \null;
      assigns \result \from indirect:context,indirect:publicInterface;
      ensures \result == ERROR_INVALID_PARAMETER;
   behavior present:
      assumes context != \null && publicInterface != \null;
      assigns context->publicInterface \from publicInterface,indirect:publicInterface,indirect:context;
      assigns context->sessions[0 .. context->numSessions-1].protocol \from indirect:context,indirect:publicInterface,indirect:context->numSessions,indirect:context->sessions;
      assigns \result \from indirect:context,indirect:publicInterface;
      ensures \result == NO_ERROR;
      ensures context->publicInterface == publicInterface;
      ensures \initialized(&context->publicInterface);
      ensures \forall integer j; 0 <= j < \old(context->numSessions) ==> \old(context->sessions)[j].protocol == IPV4_PROTOCOL_NONE;
      ensures \forall integer j; 0 <= j < \old(context->numSessions) ==> \initialized(&\old(context->sessions)[j].protocol);
   complete behaviors;
   disjoint behaviors;
#endif
*/
error_t natSetPublicInterface(NatContext *context,
   NetInterface *publicInterface);

/*@
#if defined(_OS_PORT_NONE_H)
   requires context != \null && privateInterface != \null ==> \valid_read(context);
   requires context != \null && privateInterface != \null ==> \initialized(&context->numPortForwardingRules);
   requires context != \null && privateInterface != \null && index < context->numPortForwardingRules && (protocol == IPV4_PROTOCOL_TCP || protocol == IPV4_PROTOCOL_UDP) ==> \initialized(&context->netContext);
   requires context != \null && privateInterface != \null && index < context->numPortForwardingRules && (protocol == IPV4_PROTOCOL_TCP || protocol == IPV4_PROTOCOL_UDP) ==> \valid(context->netContext);
   requires context != \null && privateInterface != \null && index < context->numPortForwardingRules && (protocol == IPV4_PROTOCOL_TCP || protocol == IPV4_PROTOCOL_UDP) ==> \initialized(&context->portForwardingRules);
   requires context != \null && privateInterface != \null && index < context->numPortForwardingRules && (protocol == IPV4_PROTOCOL_TCP || protocol == IPV4_PROTOCOL_UDP) ==> \object_pointer(context->portForwardingRules);
   requires context != \null && privateInterface != \null && index < context->numPortForwardingRules && (protocol == IPV4_PROTOCOL_TCP || protocol == IPV4_PROTOCOL_UDP) ==> \valid(context->portForwardingRules + index);
   requires context != \null && privateInterface != \null && index < context->numPortForwardingRules && (protocol == IPV4_PROTOCOL_TCP || protocol == IPV4_PROTOCOL_UDP) ==> \separated(&context->netContext, &context->portForwardingRules[index].protocol, &context->portForwardingRules[index].publicPortMin, &context->portForwardingRules[index].publicPortMax, &context->portForwardingRules[index].privateInterface, &context->portForwardingRules[index].privateIpAddr, &context->portForwardingRules[index].privatePortMin, &context->portForwardingRules[index].privatePortMax);
   terminates \true;
   exits \false;
   behavior absent:
      assumes context == \null || privateInterface == \null;
      assigns \result \from indirect:context,indirect:privateInterface;
      ensures \result == ERROR_INVALID_PARAMETER;
   behavior outside:
      assumes context != \null && privateInterface != \null && index >= context->numPortForwardingRules;
      assigns \result \from indirect:context,indirect:privateInterface,indirect:index,indirect:context->numPortForwardingRules;
      ensures \result == ERROR_INVALID_PARAMETER;
   behavior unsupported:
      assumes context != \null && privateInterface != \null && index < context->numPortForwardingRules && protocol != IPV4_PROTOCOL_TCP && protocol != IPV4_PROTOCOL_UDP;
      assigns \result \from indirect:context,indirect:privateInterface,indirect:index,indirect:context->numPortForwardingRules,indirect:protocol;
      ensures \result == ERROR_INVALID_PROTOCOL;
   behavior selected:
      assumes context != \null && privateInterface != \null && index < context->numPortForwardingRules && (protocol == IPV4_PROTOCOL_TCP || protocol == IPV4_PROTOCOL_UDP);
      assigns context->portForwardingRules[index].protocol \from protocol,indirect:context,indirect:privateInterface,indirect:index,indirect:context->numPortForwardingRules,indirect:context->portForwardingRules,indirect:protocol;
      assigns context->portForwardingRules[index].publicPortMin \from publicPort,indirect:context,indirect:privateInterface,indirect:index,indirect:context->numPortForwardingRules,indirect:context->portForwardingRules,indirect:protocol;
      assigns context->portForwardingRules[index].publicPortMax \from publicPort,indirect:context,indirect:privateInterface,indirect:index,indirect:context->numPortForwardingRules,indirect:context->portForwardingRules,indirect:protocol;
      assigns context->portForwardingRules[index].privateInterface \from privateInterface,indirect:context,indirect:privateInterface,indirect:index,indirect:context->numPortForwardingRules,indirect:context->portForwardingRules,indirect:protocol;
      assigns context->portForwardingRules[index].privateIpAddr \from privateIpAddr,indirect:context,indirect:privateInterface,indirect:index,indirect:context->numPortForwardingRules,indirect:context->portForwardingRules,indirect:protocol;
      assigns context->portForwardingRules[index].privatePortMin \from privatePort,indirect:context,indirect:privateInterface,indirect:index,indirect:context->numPortForwardingRules,indirect:context->portForwardingRules,indirect:protocol;
      assigns context->portForwardingRules[index].privatePortMax \from privatePort,publicPort,indirect:context,indirect:privateInterface,indirect:index,indirect:context->numPortForwardingRules,indirect:context->portForwardingRules,indirect:protocol;
      assigns \result \from indirect:context,indirect:privateInterface,indirect:index,indirect:context->numPortForwardingRules,indirect:protocol;
      ensures \result == NO_ERROR;
      ensures \old(context->portForwardingRules)[index].protocol == protocol;
      ensures \initialized(&\old(context->portForwardingRules)[index].protocol);
      ensures \old(context->portForwardingRules)[index].publicPortMin == publicPort;
      ensures \initialized(&\old(context->portForwardingRules)[index].publicPortMin);
      ensures \old(context->portForwardingRules)[index].publicPortMax == publicPort;
      ensures \initialized(&\old(context->portForwardingRules)[index].publicPortMax);
      ensures \old(context->portForwardingRules)[index].privateInterface == privateInterface;
      ensures \initialized(&\old(context->portForwardingRules)[index].privateInterface);
      ensures \old(context->portForwardingRules)[index].privateIpAddr == privateIpAddr;
      ensures \initialized(&\old(context->portForwardingRules)[index].privateIpAddr);
      ensures \old(context->portForwardingRules)[index].privatePortMin == privatePort;
      ensures \initialized(&\old(context->portForwardingRules)[index].privatePortMin);
      ensures \old(context->portForwardingRules)[index].privatePortMax == privatePort;
      ensures \initialized(&\old(context->portForwardingRules)[index].privatePortMax);
   complete behaviors;
   disjoint behaviors;
#endif
*/
error_t natSetPortForwardingRule(NatContext *context, uint_t index,
   Ipv4Protocol protocol, uint16_t publicPort, NetInterface *privateInterface,
   Ipv4Addr privateIpAddr, uint16_t privatePort);

/*@
#if defined(_OS_PORT_NONE_H)
   requires context != \null && privateInterface != \null ==> \valid_read(context);
   requires context != \null && privateInterface != \null ==> \initialized(&context->numPortForwardingRules);
   requires context != \null && privateInterface != \null && index < context->numPortForwardingRules && (protocol == IPV4_PROTOCOL_TCP || protocol == IPV4_PROTOCOL_UDP) ==> \initialized(&context->netContext);
   requires context != \null && privateInterface != \null && index < context->numPortForwardingRules && (protocol == IPV4_PROTOCOL_TCP || protocol == IPV4_PROTOCOL_UDP) ==> \valid(context->netContext);
   requires context != \null && privateInterface != \null && index < context->numPortForwardingRules && (protocol == IPV4_PROTOCOL_TCP || protocol == IPV4_PROTOCOL_UDP) ==> \initialized(&context->portForwardingRules);
   requires context != \null && privateInterface != \null && index < context->numPortForwardingRules && (protocol == IPV4_PROTOCOL_TCP || protocol == IPV4_PROTOCOL_UDP) ==> \object_pointer(context->portForwardingRules);
   requires context != \null && privateInterface != \null && index < context->numPortForwardingRules && (protocol == IPV4_PROTOCOL_TCP || protocol == IPV4_PROTOCOL_UDP) ==> \valid(context->portForwardingRules + index);
   requires context != \null && privateInterface != \null && index < context->numPortForwardingRules && (protocol == IPV4_PROTOCOL_TCP || protocol == IPV4_PROTOCOL_UDP) ==> \separated(&context->netContext, &context->portForwardingRules[index].protocol, &context->portForwardingRules[index].publicPortMin, &context->portForwardingRules[index].publicPortMax, &context->portForwardingRules[index].privateInterface, &context->portForwardingRules[index].privateIpAddr, &context->portForwardingRules[index].privatePortMin, &context->portForwardingRules[index].privatePortMax);
   terminates \true;
   exits \false;
   behavior absent:
      assumes context == \null || privateInterface == \null;
      assigns \result \from indirect:context,indirect:privateInterface;
      ensures \result == ERROR_INVALID_PARAMETER;
   behavior outside:
      assumes context != \null && privateInterface != \null && index >= context->numPortForwardingRules;
      assigns \result \from indirect:context,indirect:privateInterface,indirect:index,indirect:context->numPortForwardingRules;
      ensures \result == ERROR_INVALID_PARAMETER;
   behavior unsupported:
      assumes context != \null && privateInterface != \null && index < context->numPortForwardingRules && protocol != IPV4_PROTOCOL_TCP && protocol != IPV4_PROTOCOL_UDP;
      assigns \result \from indirect:context,indirect:privateInterface,indirect:index,indirect:context->numPortForwardingRules,indirect:protocol;
      ensures \result == ERROR_INVALID_PROTOCOL;
   behavior selected:
      assumes context != \null && privateInterface != \null && index < context->numPortForwardingRules && (protocol == IPV4_PROTOCOL_TCP || protocol == IPV4_PROTOCOL_UDP);
      assigns context->portForwardingRules[index].protocol \from protocol,indirect:context,indirect:privateInterface,indirect:index,indirect:context->numPortForwardingRules,indirect:context->portForwardingRules,indirect:protocol;
      assigns context->portForwardingRules[index].publicPortMin \from publicPortMin,indirect:context,indirect:privateInterface,indirect:index,indirect:context->numPortForwardingRules,indirect:context->portForwardingRules,indirect:protocol;
      assigns context->portForwardingRules[index].publicPortMax \from publicPortMax,indirect:context,indirect:privateInterface,indirect:index,indirect:context->numPortForwardingRules,indirect:context->portForwardingRules,indirect:protocol;
      assigns context->portForwardingRules[index].privateInterface \from privateInterface,indirect:context,indirect:privateInterface,indirect:index,indirect:context->numPortForwardingRules,indirect:context->portForwardingRules,indirect:protocol;
      assigns context->portForwardingRules[index].privateIpAddr \from privateIpAddr,indirect:context,indirect:privateInterface,indirect:index,indirect:context->numPortForwardingRules,indirect:context->portForwardingRules,indirect:protocol;
      assigns context->portForwardingRules[index].privatePortMin \from privatePortMin,indirect:context,indirect:privateInterface,indirect:index,indirect:context->numPortForwardingRules,indirect:context->portForwardingRules,indirect:protocol;
      assigns context->portForwardingRules[index].privatePortMax \from privatePortMin,publicPortMax,publicPortMin,indirect:context,indirect:privateInterface,indirect:index,indirect:context->numPortForwardingRules,indirect:context->portForwardingRules,indirect:protocol;
      assigns \result \from indirect:context,indirect:privateInterface,indirect:index,indirect:context->numPortForwardingRules,indirect:protocol;
      ensures \result == NO_ERROR;
      ensures \old(context->portForwardingRules)[index].protocol == protocol;
      ensures \initialized(&\old(context->portForwardingRules)[index].protocol);
      ensures \old(context->portForwardingRules)[index].publicPortMin == publicPortMin;
      ensures \initialized(&\old(context->portForwardingRules)[index].publicPortMin);
      ensures \old(context->portForwardingRules)[index].publicPortMax == publicPortMax;
      ensures \initialized(&\old(context->portForwardingRules)[index].publicPortMax);
      ensures \old(context->portForwardingRules)[index].privateInterface == privateInterface;
      ensures \initialized(&\old(context->portForwardingRules)[index].privateInterface);
      ensures \old(context->portForwardingRules)[index].privateIpAddr == privateIpAddr;
      ensures \initialized(&\old(context->portForwardingRules)[index].privateIpAddr);
      ensures \old(context->portForwardingRules)[index].privatePortMin == privatePortMin;
      ensures \initialized(&\old(context->portForwardingRules)[index].privatePortMin);
      ensures \old(context->portForwardingRules)[index].privatePortMax == (privatePortMin + publicPortMax + 65536 - publicPortMin) % 65536;
      ensures \initialized(&\old(context->portForwardingRules)[index].privatePortMax);
   complete behaviors;
   disjoint behaviors;
#endif
*/
error_t natSetPortRangeForwardingRule(NatContext *context, uint_t index,
   Ipv4Protocol protocol, uint16_t publicPortMin, uint16_t publicPortMax,
   NetInterface *privateInterface, Ipv4Addr privateIpAddr,
   uint16_t privatePortMin);

/*@
#if defined(_OS_PORT_NONE_H)
   requires context == \null || \valid_read(context);
   requires context != \null ==> \initialized(&context->numPortForwardingRules);
   requires context != \null && index < context->numPortForwardingRules ==> \initialized(&context->netContext);
   requires context != \null && index < context->numPortForwardingRules ==> \valid(context->netContext);
   requires context != \null && index < context->numPortForwardingRules ==> \initialized(&context->portForwardingRules);
   requires context != \null && index < context->numPortForwardingRules ==> \object_pointer(context->portForwardingRules);
   requires context != \null && index < context->numPortForwardingRules ==> \valid(context->portForwardingRules + index);
   requires context != \null && index < context->numPortForwardingRules ==>
      \separated(&context->netContext, &context->portForwardingRules[index].protocol);
   terminates \true;
   exits \false;
   behavior absent:
      assumes context == \null;
      assigns \result \from indirect:context;
      ensures \result == ERROR_INVALID_PARAMETER;
   behavior outside:
      assumes context != \null && index >= context->numPortForwardingRules;
      assigns \result \from indirect:context,indirect:index,indirect:context->numPortForwardingRules;
      ensures \result == ERROR_INVALID_PARAMETER;
   behavior selected:
      assumes context != \null && index < context->numPortForwardingRules;
      assigns context->portForwardingRules[index].protocol \from indirect:context,indirect:index,indirect:context->numPortForwardingRules,indirect:context->portForwardingRules;
      assigns \result \from indirect:context,indirect:index,indirect:context->numPortForwardingRules;
      ensures \result == NO_ERROR;
      ensures \old(context->portForwardingRules)[index].protocol == IPV4_PROTOCOL_NONE;
      ensures \initialized(&\old(context->portForwardingRules)[index].protocol);
   complete behaviors;
   disjoint behaviors;
#endif
*/
error_t natClearPortForwardingRule(NatContext *context, uint_t index);

/*@
#if defined(_OS_PORT_NONE_H) && (NAT_TRACE_LEVEL < 4)
   requires context == \null || \valid_read(context);
   requires context != \null ==> \initialized(&context->netContext);
   requires context != \null ==> \valid(context->netContext);
   requires context != \null ==> \initialized(&context->running);
   requires context != \null && !context->running ==> \valid(&context->running);
   terminates \true;
   exits \false;
   behavior absent:
      assumes context == \null;
      assigns \result \from indirect:context;
      ensures \result == ERROR_INVALID_PARAMETER;
   behavior starting:
      assumes context != \null && !context->running;
      assigns context->running \from indirect:context,indirect:context->running;
      assigns \result \from indirect:context,indirect:context->running;
      ensures \result == NO_ERROR;
      ensures context->running == TRUE;
      ensures \initialized(&context->running);
   behavior already:
      assumes context != \null && context->running;
      assigns \result \from indirect:context,indirect:context->running;
      ensures \result == ERROR_ALREADY_RUNNING;
      ensures context->running == \old(context->running);
   complete behaviors;
   disjoint behaviors;
#endif
*/
error_t natStart(NatContext *context);
/*@
#if defined(_OS_PORT_NONE_H) && (NAT_TRACE_LEVEL < 4)
   requires context == \null || \valid_read(context);
   requires context != \null ==> \initialized(&context->netContext);
   requires context != \null ==> \valid(context->netContext);
   requires context != \null ==> \initialized(&context->running);
   requires context != \null && context->running ==> \valid(&context->running);
   requires context != \null && context->running ==> \initialized(&context->numSessions);
   requires context != \null && context->running && context->numSessions > 0 ==> \initialized(&context->sessions);
   requires context != \null && context->running && context->numSessions > 0 ==> \valid(context->sessions + (0 .. context->numSessions-1));
   requires context != \null && context->running && context->numSessions > 0 ==>
      \separated(&context->netContext, &context->running, &context->numSessions, &context->sessions,
         &context->sessions[0 .. context->numSessions-1].protocol);
   terminates \true;
   exits \false;
   behavior absent:
      assumes context == \null;
      assigns \result \from indirect:context;
      ensures \result == ERROR_INVALID_PARAMETER;
   behavior stopped:
      assumes context != \null && !context->running;
      assigns \result \from indirect:context;
      ensures \result == NO_ERROR;
      ensures context->running == FALSE;
   behavior stopping:
      assumes context != \null && context->running;
      assigns context->running \from indirect:context,indirect:context->running;
      assigns context->sessions[0 .. context->numSessions-1].protocol \from indirect:context,indirect:context->running,indirect:context->numSessions,indirect:context->sessions;
      assigns \result \from indirect:context;
      ensures \result == NO_ERROR;
      ensures context->running == FALSE;
      ensures \initialized(&context->running);
      ensures \forall integer j; 0 <= j < \old(context->numSessions) ==> \old(context->sessions)[j].protocol == IPV4_PROTOCOL_NONE;
      ensures \forall integer j; 0 <= j < \old(context->numSessions) ==> \initialized(&\old(context->sessions)[j].protocol);
   complete behaviors;
   disjoint behaviors;
#endif
*/
error_t natStop(NatContext *context);

/* The natDeinit contract is on its definition in nat.c: NetContext is
 * incomplete here because core/net.h includes this header before defining it.
 * The proof runner generates the matching callee interface after complete types.
 */
void natDeinit(NatContext *context);

//C++ guard
#ifdef __cplusplus
}
#endif

#endif
