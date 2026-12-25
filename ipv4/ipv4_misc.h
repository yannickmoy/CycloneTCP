/**
 * @file ipv4_misc.h
 * @brief Helper functions for IPv4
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

#ifndef _IPV4_MISC_H
#define _IPV4_MISC_H

//Dependencies
#include "core/net.h"
#include "ipv4/ipv4.h"

//C++ guard
#ifdef __cplusplus
extern "C" {
#endif

//IPv4 related functions
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \false;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t ipv4AddRouterAlertOption(NetBuffer *buffer, size_t *offset);

error_t ipv4CheckSourceAddr(NetInterface *interface, Ipv4Addr ipAddr);
error_t ipv4CheckDestAddr(NetInterface *interface, Ipv4Addr ipAddr);

error_t ipv4SelectSourceAddr(NetContext *context, NetInterface **interface,
   Ipv4Addr destAddr, Ipv4Addr *srcAddr);

error_t ipv4SelectDefaultGateway(NetInterface *interface, Ipv4Addr srcAddr,
   Ipv4Addr *defaultGatewayAddr);

/* Detailed contract: ipv4/ipv4_misc.c. The proof runner imports it after
 * the public structure definitions are complete (--contract-interfaces). */
bool_t ipv4IsHostAddrValid(NetInterface *interface);
/* Detailed contract: ipv4/ipv4_misc.c. The proof runner imports it after
 * the public structure definitions are complete (--contract-interfaces). */
bool_t ipv4IsOnLink(NetInterface *interface, Ipv4Addr ipAddr);
/* Detailed contract: ipv4/ipv4_misc.c. The proof runner imports it after
 * the public structure definitions are complete (--contract-interfaces). */
bool_t ipv4IsBroadcastAddr(NetInterface *interface, Ipv4Addr ipAddr);
/* Detailed contract: ipv4/ipv4_misc.c. The proof runner imports it after
 * the public structure definitions are complete (--contract-interfaces). */
bool_t ipv4IsTentativeAddr(NetInterface *interface, Ipv4Addr ipAddr);
/* Detailed contract: ipv4/ipv4_misc.c. The proof runner imports it after
 * the public structure definitions are complete (--contract-interfaces). */
bool_t ipv4IsLocalHostAddr(NetContext *context, Ipv4Addr ipAddr);

/*@
   terminates \true;
   exits \false;
   behavior zero:
      assumes length == 0;
      assigns \result \from indirect:length;
      ensures \result == TRUE;
   behavior partial:
      assumes 0 < length < 32;
      assigns \result \from ipAddr1,ipAddr2,length,indirect:length;
      ensures \let n = (0 < length < 32) ? length : 1;
         \result == (((ipAddr1 & (uint32_t)HTONL((uint32_t)((1 << n)-1) << (32-n))) == (ipAddr2 & (uint32_t)HTONL((uint32_t)((1 << n)-1) << (32-n)))) ? TRUE : FALSE);
   behavior full:
      assumes length == 32;
      assigns \result \from ipAddr1,ipAddr2,indirect:length;
      ensures prefix_full_exact: \result == ((ipAddr1 == ipAddr2) ? TRUE : FALSE);
   behavior oversized:
      assumes length > 32;
      assigns \result \from indirect:length;
      ensures \result == FALSE;
   complete behaviors;
   disjoint behaviors;
*/
bool_t ipv4CompPrefix(Ipv4Addr ipAddr1, Ipv4Addr ipAddr2, size_t length);

/* Detailed contract: ipv4/ipv4_misc.c. The proof runner imports it after
 * the public structure definitions are complete (--contract-interfaces). */
uint_t ipv4GetAddrScope(Ipv4Addr ipAddr);
/*@
   terminates \true;
   exits \false;
   assigns \result \from indirect:mask;
   ensures 0 <= \result <= 32;
   ensures \forall integer k; 0 <= k < \result ==> ((uint32_t)NTOHL(\old(mask)) & (1 << (31-k))) != 0;
   ensures \result < 32 ==> ((uint32_t)NTOHL(\old(mask)) & (1 << (31-\result))) == 0;
*/
uint_t ipv4GetPrefixLength(Ipv4Addr mask);

/* Detailed contract: ipv4/ipv4_misc.c. Imported after complete interface
 * definitions by --contract-interfaces. */
error_t ipv4GetBroadcastAddr(NetInterface *interface, Ipv4Addr *addr);

/*@
   requires \valid_read(&header->fragmentOffset);
   requires \valid_read(&header->destAddr);
   requires \valid_read(&header->protocol);
   requires \initialized(&header->fragmentOffset);
   requires \initialized(&header->destAddr);
   requires \initialized(&header->protocol);
   terminates \true;
   exits \false;
   assigns \result \from header->fragmentOffset, header->destAddr,
      header->protocol, indirect:header;
*/
bool_t ipv4TrapIgmpPacket(Ipv4Header *header);

void ipv4UpdateInStats(NetInterface *interface, Ipv4Addr destIpAddr,
   size_t length);

void ipv4UpdateOutStats(NetInterface *interface, Ipv4Addr destIpAddr,
   size_t length);

void ipv4UpdateErrorStats(NetInterface *interface, error_t error);

//C++ guard
#ifdef __cplusplus
}
#endif

#endif
