/**
 * @file ipv6_misc.h
 * @brief Helper functions for IPv6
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

#ifndef _IPV6_MISC_H
#define _IPV6_MISC_H

//Dependencies
#include "core/net.h"
#include "ipv6/ipv6.h"

//C++ guard
#ifdef __cplusplus
extern "C" {
#endif

//IPv6 related functions
#if !defined(IPV6_CHANGE_ADDR_STATE_HOOK)
/*@
   requires \valid_read(entry);
   requires \initialized(&entry->state);
   requires newState != entry->state ==> \valid(&entry->state);
   terminates \true;
   exits \false;
   assigns (&entry->state)[0 .. (newState != entry->state ? 0 : -1)] \from newState,indirect:entry,indirect:entry->state;
   ensures entry->state == newState;
   ensures \initialized(&entry->state);
*/
#endif
void ipv6ChangeAddrState(Ipv6AddrEntry *entry, Ipv6AddrState newState);
Ipv6AddrState ipv6GetAddrState(NetInterface *interface, const Ipv6Addr *addr);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t ipv6SetAddr(NetInterface *interface, uint_t index,
   const Ipv6Addr *addr, Ipv6AddrState state, systime_t validLifetime,
   systime_t preferredLifetime, bool_t permanent);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void ipv6AddAddr(NetInterface *interface, const Ipv6Addr *addr,
   uint32_t validLifetime, uint32_t preferredLifetime);

void ipv6RemoveAddr(NetInterface *interface, const Ipv6Addr *addr);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void ipv6AddPrefix(NetInterface *interface, const Ipv6Addr *prefix,
   uint_t length, bool_t onLinkFlag, bool_t autonomousFlag,
   uint32_t validLifetime, uint32_t preferredLifetime);

/* Detailed contract: ipv6/ipv6_misc.c. The proof runner imports it after
 * the public structure definitions are complete (--contract-interfaces). */
void ipv6RemovePrefix(NetInterface *interface, const Ipv6Addr *prefix,
   uint_t length);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void ipv6AddDefaultRouter(NetInterface *interface, const Ipv6Addr *addr,
   uint16_t lifetime, uint8_t preference);

/* Detailed field/frame contract: ipv6/ipv6_misc.c. The proof runner imports
 * it after the public structures are complete (--contract-interfaces). */
/*@ terminates \true; exits \false; */
void ipv6RemoveDefaultRouter(NetInterface *interface, const Ipv6Addr *addr);

void ipv6FlushAddrList(NetInterface *interface);
/* Detailed contract: ipv6/ipv6_misc.c. The proof runner imports it after
 * the public structure definitions are complete (--contract-interfaces). */
void ipv6FlushPrefixList(NetInterface *interface);
/* Detailed contract: ipv6/ipv6_misc.c. The proof runner imports it after
 * the public structure definitions are complete (--contract-interfaces). */
void ipv6FlushDefaultRouterList(NetInterface *interface);
void ipv6FlushDnsServerList(NetInterface *interface);

error_t ipv6CheckSourceAddr(NetInterface *interface, const Ipv6Addr *ipAddr);
error_t ipv6CheckDestAddr(NetInterface *interface, const Ipv6Addr *ipAddr);

error_t ipv6SelectSourceAddr(NetContext *context, NetInterface **interface,
   const Ipv6Addr *destAddr, Ipv6Addr *srcAddr);

/* Detailed contract: ipv6/ipv6_misc.c. The proof runner imports it after
 * the public structure definitions are complete (--contract-interfaces). */
bool_t ipv6IsOnLink(NetInterface *interface, const Ipv6Addr *ipAddr);
bool_t ipv6IsAnycastAddr(NetInterface *interface, const Ipv6Addr *ipAddr);
bool_t ipv6IsTentativeAddr(NetInterface *interface, const Ipv6Addr *ipAddr);
bool_t ipv6IsLocalHostAddr(NetContext *context, const Ipv6Addr *ipAddr);

/*@
   requires 0 < length <= 128 ==> \valid_read(ipAddr1) && \valid_read(ipAddr2);
   requires 0 < length <= 128 ==>
      \initialized(ipAddr1->b + (0 .. (length+7)/8-1)) &&
      \initialized(ipAddr2->b + (0 .. (length+7)/8-1));
   terminates \true;
   exits \false;
   assigns \nothing;
   ensures \result == FALSE || \result == TRUE;
   ensures length == 0 ==> \result == TRUE;
   ensures length > 128 ==> \result == FALSE;
*/
bool_t ipv6CompPrefix(const Ipv6Addr *ipAddr1, const Ipv6Addr *ipAddr2,
   size_t length);

uint_t ipv6GetAddrScope(const Ipv6Addr *ipAddr);
/*@
   requires \valid_read(&ipAddr->b[1]);
   requires \initialized(&ipAddr->b[1]);
   terminates \true;
   exits \false;
   assigns \result \from ipAddr->b[1], indirect: ipAddr, indirect: ipAddr->b[1];
   ensures \result == ((ipAddr->b[1] & 15) == 15 ? IPV6_ADDR_SCOPE_GLOBAL : (ipAddr->b[1] & 15));
   ensures 0 <= \result <= IPV6_ADDR_SCOPE_GLOBAL;
*/
uint_t ipv6GetMulticastAddrScope(const Ipv6Addr *ipAddr);

/*@
   requires \valid_read(ipAddr1);
   requires \valid_read(ipAddr2);
   requires \forall integer k; 0 <= k < 16 && (\forall integer j; 0 <= j < k ==> ipAddr1->b[j] == ipAddr2->b[j]) ==> \initialized(&ipAddr1->b[k]) && \initialized(&ipAddr2->b[k]);
   terminates \true;
   exits \false;
   assigns \result \from indirect:ipAddr1,indirect:ipAddr2,indirect:ipAddr1->b[0 .. 15],indirect:ipAddr2->b[0 .. 15];
   ensures 0 <= \result <= 128;
   ensures equal_prefix: \forall integer k; 0 <= k < \result ==> (ipAddr1->b[k/8] & (1 << (7-k%8))) == (ipAddr2->b[k/8] & (1 << (7-k%8)));
   ensures first_difference: \result < 128 ==> (ipAddr1->b[\result/8] & (1 << (7-\result%8))) != (ipAddr2->b[\result/8] & (1 << (7-\result%8)));
*/
uint_t ipv6GetCommonPrefixLength(const Ipv6Addr *ipAddr1,
   const Ipv6Addr *ipAddr2);

/* Detailed contract: ipv6/ipv6_misc.c. The proof runner imports it after
 * the public structure definitions are complete (--contract-interfaces). */
error_t ipv6ComputeSolicitedNodeAddr(const Ipv6Addr *ipAddr,
   Ipv6Addr *solicitedNodeAddr);

void ipv6GenerateLinkLocalAddr(const Eui64 *interfaceId, Ipv6Addr *ipAddr);

/* Detailed contract: ipv6/ipv6_misc.c; imported after complete types. */
void ipv6UpdateInStats(NetInterface *interface, const Ipv6Addr *destIpAddr,
   size_t length);

/* Detailed contract: ipv6/ipv6_misc.c; imported after complete types. */
void ipv6UpdateOutStats(NetInterface *interface, const Ipv6Addr *destIpAddr,
   size_t length);

//C++ guard
#ifdef __cplusplus
}
#endif

#endif
