/**
 * @file ipv6_multicast.h
 * @brief IPv6 multicast filtering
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

#ifndef _IPV6_MULTICAST_H
#define _IPV6_MULTICAST_H

//Dependencies
#include "core/net.h"
#include "ipv6/ipv6.h"

//C++ guard
#ifdef __cplusplus
extern "C" {
#endif

//IPv6 multicast related functions
error_t ipv6MulticastFilter(NetInterface *interface, const Ipv6Addr *destAddr,
   const Ipv6Addr *srcAddr);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t ipv6JoinMulticastGroup(NetInterface *interface,
   const Ipv6Addr *groupAddr);

error_t ipv6LeaveMulticastGroup(NetInterface *interface,
   const Ipv6Addr *groupAddr);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void ipv6UpdateMulticastFilter(NetInterface *interface,
   const Ipv6Addr *groupAddr);

void ipv6DeriveInterfaceState(Ipv6FilterEntry *entry,
   SocketMulticastGroup *group);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t ipv6AcceptMulticastAddr(NetInterface *interface,
   const Ipv6Addr *groupAddr);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void ipv6DropMulticastAddr(NetInterface *interface,
   const Ipv6Addr *groupAddr);

/* Detailed contract: ipv6/ipv6_multicast.c. The proof runner imports it after
 * the public structure definitions are complete (--contract-interfaces). */
/*@
   requires \valid_read(&ipAddr->b[0]);
   requires \initialized(&ipAddr->b[0]);
   requires ipv6IsMulticastAddr(ipAddr) ==> \valid(macAddr);
   requires ipv6IsMulticastAddr(ipAddr) ==> \valid_read(ipAddr->b + (12 .. 15));
   requires ipv6IsMulticastAddr(ipAddr) ==> \initialized(ipAddr->b + (12 .. 15));
   terminates \true;
   exits \false;
   behavior invalid_address:
      assumes !ipv6IsMulticastAddr(ipAddr);
      assigns \result \from indirect: ipAddr, indirect: ipAddr->b[0];
      ensures \result == ERROR_INVALID_ADDRESS;
   behavior mapped:
      assumes ipv6IsMulticastAddr(ipAddr);
      assigns \result \from indirect: ipAddr, indirect: ipAddr->b[0];
      assigns macAddr->b[0 .. 5] \from ipAddr->b[12 .. 15], indirect: ipAddr,
         indirect: macAddr, indirect: ipAddr->b[0];
      ensures \result == NO_ERROR;
      ensures \initialized(macAddr->b + (0 .. 5));
      ensures macAddr->b[0] == 0x33 && macAddr->b[1] == 0x33;
      ensures \separated(macAddr->b + (0 .. 4), ipAddr->b + (12 .. 15)) ==>
         (\forall integer k; 0 <= k < 4 ==> macAddr->b[k+2] == \old(ipAddr->b[k+12]));
   complete behaviors;
   disjoint behaviors;
*/
error_t ipv6MapMulticastAddrToMac(const Ipv6Addr *ipAddr, MacAddr *macAddr);

/* Detailed contract: ipv6/ipv6_multicast.c. The proof runner imports it after
 * the public structure definitions are complete (--contract-interfaces). */
Ipv6FilterEntry *ipv6CreateMulticastFilterEntry(NetInterface *interface,
   const Ipv6Addr *multicastAddr);

Ipv6FilterEntry *ipv6FindMulticastFilterEntry(NetInterface *interface,
   const Ipv6Addr *multicastAddr);

/* Detailed contract: ipv6/ipv6_multicast.c. The proof runner imports it after
 * the public structure definitions are complete (--contract-interfaces). */
/*@
   requires \valid(entry);
   terminates \true;
   exits \false;
   assigns entry->addr \from IPV6_UNSPECIFIED_ADDR, indirect:entry;
   ensures \initialized(entry->addr.b + (0 .. 15));
   ensures \forall integer k; 0 <= k < 16 ==> entry->addr.b[k] == 0;
*/
void ipv6DeleteMulticastFilterEntry(Ipv6FilterEntry *entry);

/* Detailed contract: ipv6/ipv6_multicast.c. The proof runner imports it after
 * the public structure definitions are complete (--contract-interfaces). */
error_t ipv6AddSrcAddr(Ipv6SrcAddrList *list, const Ipv6Addr *srcAddr);
/* Detailed contract: ipv6/ipv6_multicast.c. The proof runner imports it after
 * the public structure definitions are complete (--contract-interfaces). */
void ipv6RemoveSrcAddr(Ipv6SrcAddrList *list, const Ipv6Addr *srcAddr);
int_t ipv6FindSrcAddr(const Ipv6SrcAddrList *list, const Ipv6Addr *srcAddr);

bool_t ipv6CompareSrcAddrLists(const Ipv6SrcAddrList *list1,
   const Ipv6SrcAddrList *list2);

//C++ guard
#ifdef __cplusplus
}
#endif

#endif
