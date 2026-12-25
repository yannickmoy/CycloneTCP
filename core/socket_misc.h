/**
 * @file socket_misc.h
 * @brief Helper functions for sockets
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

#ifndef _SOCKET_MISC_H
#define _SOCKET_MISC_H

//Dependencies
#include "core/net.h"
#include "core/socket.h"

//C++ guard
#ifdef __cplusplus
extern "C" {
#endif

//Socket related functions
//Body-reviewed write frames, enabled by default. Some contracts remain partial.
//See proof/frama-c/codebase/SOCKET_GENERATED_SPECS.md for proof status and scope.
/*@
   //Allocation may close a connection, signal events and free nested buffers.
   //No bounded frame or termination/exit guarantee is specified yet.
   terminates \false;
   exits \true;
*/
Socket *socketAllocate(NetContext *context, uint_t type, uint_t protocol);

/*@
   requires socket == \null || \valid(socket);
   requires socket != \null ==> \initialized(&socket->netContext) && \valid(socket->netContext);
#if defined(_OS_PORT_NONE_H)
   terminates \true;
   exits \false;
   assigns socket->eventMask, socket->userEvent, socket->eventFlags,
      socket->event, *event;
#else
   //An RTOS may change scheduler/event state beyond these C objects.
   terminates \false;
   exits \true;
#endif
*/
void socketRegisterEvents(Socket *socket, OsEvent *event, uint_t eventMask);
/*@
   requires socket == \null || \valid(socket);
   requires socket != \null ==> \initialized(&socket->netContext) && \valid(socket->netContext);
#if defined(_OS_PORT_NONE_H)
   terminates \true;
   exits \false;
   assigns socket->userEvent;
#else
   terminates \false;
   exits \true;
#endif
*/
void socketUnregisterEvents(Socket *socket);
/*@
   requires socket == \null || \valid(socket);
   requires socket != \null ==> \initialized(&socket->netContext) && \valid(socket->netContext);
   requires socket != \null ==> \initialized(&socket->eventFlags);
#if defined(_OS_PORT_NONE_H)
   terminates \true;
   exits \false;
   assigns \nothing;
#else
   terminates \false;
   exits \true;
#endif
*/
uint_t socketGetEvents(Socket *socket);

/*@
#if (SOCKET_MAX_MULTICAST_GROUPS > 0)
   requires \valid_read(socket);
   requires \valid_read(destAddr) && \initialized(destAddr);
   requires \forall integer k; 0 <= k < SOCKET_MAX_MULTICAST_GROUPS ==>
      \initialized(&socket->multicastGroups[k].addr);
#if (SOCKET_MAX_MULTICAST_SOURCES > 0)
   requires \valid_read(srcAddr) && \initialized(srcAddr);
   requires \forall integer k; 0 <= k < SOCKET_MAX_MULTICAST_GROUPS ==>
      \initialized(&socket->multicastGroups[k].filterMode) &&
      \initialized(&socket->multicastGroups[k].numSources) &&
      socket->multicastGroups[k].numSources <= SOCKET_MAX_MULTICAST_SOURCES;
   requires \forall integer k; 0 <= k < SOCKET_MAX_MULTICAST_GROUPS ==>
      \initialized(socket->multicastGroups[k].sources +
         (0 .. socket->multicastGroups[k].numSources - 1));
#endif
#endif
   terminates \true;
   exits \false;
   assigns \nothing;
*/
bool_t socketMulticastFilter(Socket *socket, const IpAddr *destAddr,
   const IpAddr *srcAddr);

/*@
#if (SOCKET_MAX_MULTICAST_GROUPS > 0)
   requires \valid(socket);
   requires \forall integer k; 0 <= k < SOCKET_MAX_MULTICAST_GROUPS ==>
      \initialized(&socket->multicastGroups[k].addr.length);
   requires (\exists integer k; 0 <= k < SOCKET_MAX_MULTICAST_GROUPS && socket->multicastGroups[k].addr.length == 0) ==>
      \valid_read(groupAddr) && \initialized(groupAddr);
   requires \forall integer k; 0 <= k < SOCKET_MAX_MULTICAST_GROUPS && socket->multicastGroups[k].addr.length == 0 &&
      (\forall integer j; 0 <= j < k ==> socket->multicastGroups[j].addr.length != 0) ==>
      (groupAddr == &socket->multicastGroups[k].addr || \separated(groupAddr, &socket->multicastGroups[k].addr));
#endif
   terminates \true;
   exits \false;
#if (SOCKET_MAX_MULTICAST_GROUPS > 0)
   ensures (\result == \null) <==> (\forall integer k; 0 <= k < SOCKET_MAX_MULTICAST_GROUPS ==> \old(socket->multicastGroups[k].addr.length) != 0);
   ensures \result != \null ==> (\exists integer k; 0 <= k < SOCKET_MAX_MULTICAST_GROUPS && \result == &socket->multicastGroups[k] &&
      \old(socket->multicastGroups[k].addr.length) == 0 && (\forall integer j; 0 <= j < k ==> \old(socket->multicastGroups[j].addr.length) != 0));
   ensures \result != \null ==> \result->addr == \old(*groupAddr);
   ensures \result != \null ==> \initialized(&\result->addr);
#if (SOCKET_MAX_MULTICAST_SOURCES > 0)
   ensures \result != \null ==> \result->filterMode == IP_FILTER_MODE_EXCLUDE && \result->numSources == 0;
   ensures \result != \null ==> \initialized(&\result->filterMode) && \initialized(&\result->numSources);
#endif
   behavior full:
      assumes \forall integer k; 0 <= k < SOCKET_MAX_MULTICAST_GROUPS ==> socket->multicastGroups[k].addr.length != 0;
      assigns \result \from indirect:socket, indirect:socket->multicastGroups[0 .. SOCKET_MAX_MULTICAST_GROUPS-1].addr.length;
   behavior available:
      assumes \exists integer k; 0 <= k < SOCKET_MAX_MULTICAST_GROUPS && socket->multicastGroups[k].addr.length == 0;
      assigns \result \from socket, socket->multicastGroups[0 .. SOCKET_MAX_MULTICAST_GROUPS-1].addr.length,
         indirect:socket, indirect:socket->multicastGroups[0 .. SOCKET_MAX_MULTICAST_GROUPS-1].addr.length;
      assigns socket->multicastGroups[0 .. SOCKET_MAX_MULTICAST_GROUPS-1].addr
         \from *groupAddr, socket->multicastGroups[0 .. SOCKET_MAX_MULTICAST_GROUPS-1].addr,
         indirect:groupAddr, indirect:socket, indirect:socket->multicastGroups[0 .. SOCKET_MAX_MULTICAST_GROUPS-1].addr.length;
#if (SOCKET_MAX_MULTICAST_SOURCES > 0)
      assigns socket->multicastGroups[0 .. SOCKET_MAX_MULTICAST_GROUPS-1].filterMode
         \from socket->multicastGroups[0 .. SOCKET_MAX_MULTICAST_GROUPS-1].filterMode,
         indirect:socket, indirect:socket->multicastGroups[0 .. SOCKET_MAX_MULTICAST_GROUPS-1].addr.length;
      assigns socket->multicastGroups[0 .. SOCKET_MAX_MULTICAST_GROUPS-1].numSources
         \from socket->multicastGroups[0 .. SOCKET_MAX_MULTICAST_GROUPS-1].numSources,
         indirect:socket, indirect:socket->multicastGroups[0 .. SOCKET_MAX_MULTICAST_GROUPS-1].addr.length;
#endif
   complete behaviors;
   disjoint behaviors;
#else
   assigns \result \from \nothing;
   ensures \result == \null;
#endif
*/
SocketMulticastGroup *socketCreateMulticastGroupEntry(Socket *socket,
   const IpAddr *groupAddr);

/*@
#if (SOCKET_MAX_MULTICAST_GROUPS > 0)
   requires \valid_read(socket);
   requires \valid_read(groupAddr) && \initialized(groupAddr);
   requires \forall integer k; 0 <= k < SOCKET_MAX_MULTICAST_GROUPS ==>
      \initialized(&socket->multicastGroups[k].addr);
#endif
   terminates \true;
   exits \false;
   assigns \nothing;
*/
SocketMulticastGroup *socketFindMulticastGroupEntry(Socket *socket,
   const IpAddr *groupAddr);

/*@
   requires \valid(&group->addr);
   terminates \true;
   exits \false;
   assigns group->addr \from IP_ADDR_UNSPECIFIED, indirect:group;
   ensures group->addr == IP_ADDR_UNSPECIFIED;
   ensures group->addr.length == 0;
   ensures \initialized(&group->addr);
*/
void socketDeleteMulticastGroupEntry(SocketMulticastGroup *group);

/*@
#if (SOCKET_MAX_MULTICAST_SOURCES > 0)
   requires \valid(group);
   requires \valid_read(srcAddr) && \initialized(srcAddr);
   requires \initialized(&group->numSources);
   requires group->numSources <= SOCKET_MAX_MULTICAST_SOURCES;
   requires group->numSources <= ((uint_t) -1) / 2;
   requires \initialized(group->sources + (0 .. group->numSources - 1));
#endif
   terminates \true;
   exits \false;
#if (SOCKET_MAX_MULTICAST_SOURCES > 0)
   assigns group->numSources, group->sources[0 .. SOCKET_MAX_MULTICAST_SOURCES - 1];
#else
   assigns \nothing;
#endif
*/
error_t socketAddMulticastSrcAddr(SocketMulticastGroup *group,
   const IpAddr *srcAddr);

/*@
#if (SOCKET_MAX_MULTICAST_SOURCES > 0)
   requires \valid(group);
   requires \valid_read(srcAddr) && \initialized(srcAddr);
   requires \initialized(&group->numSources);
   requires group->numSources <= SOCKET_MAX_MULTICAST_SOURCES;
   requires \initialized(group->sources + (0 .. group->numSources - 1));
#endif
   terminates \true;
   exits \false;
#if (SOCKET_MAX_MULTICAST_SOURCES > 0)
   assigns group->numSources, group->sources[0 .. SOCKET_MAX_MULTICAST_SOURCES - 1];
#else
   assigns \nothing;
#endif
*/
void socketRemoveMulticastSrcAddr(SocketMulticastGroup *group,
   const IpAddr *srcAddr);

/*@
#if (SOCKET_MAX_MULTICAST_SOURCES > 0)
   requires \valid_read(group);
   requires \valid_read(srcAddr) && \initialized(srcAddr);
   requires \initialized(&group->numSources);
   requires group->numSources <= SOCKET_MAX_MULTICAST_SOURCES;
   //The loop counter is int_t; uint_t is its corresponding unsigned type.
   requires group->numSources <= ((uint_t) -1) / 2;
   requires \initialized(group->sources + (0 .. group->numSources - 1));
#endif
   terminates \true;
   exits \false;
   assigns \nothing;
*/
int_t socketFindMulticastSrcAddr(SocketMulticastGroup *group,
   const IpAddr *srcAddr);

//C++ guard
#ifdef __cplusplus
}
#endif

#endif
