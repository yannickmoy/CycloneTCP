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
 requires \initialized(&header->fragmentOffset);
 requires (((uint16_t) NTOHS(header->fragmentOffset) & 16383)==0) ==> \valid_read(&header->destAddr);
 requires (((uint16_t) NTOHS(header->fragmentOffset) & 16383)==0) ==> \initialized(&header->destAddr);
 requires (((uint16_t) NTOHS(header->fragmentOffset) & 16383)==0) && ((header->destAddr & IPV4_MULTICAST_MASK)==IPV4_MULTICAST_PREFIX) ==> \valid_read(&header->protocol);
 requires (((uint16_t) NTOHS(header->fragmentOffset) & 16383)==0) && ((header->destAddr & IPV4_MULTICAST_MASK)==IPV4_MULTICAST_PREFIX) ==> \initialized(&header->protocol);
 terminates \true;
 exits \false;
 ensures \result==(((((uint16_t) NTOHS(header->fragmentOffset) & 16383)==0) && ((header->destAddr & IPV4_MULTICAST_MASK)==IPV4_MULTICAST_PREFIX) && header->protocol==IPV4_PROTOCOL_IGMP)?TRUE:FALSE);
 behavior fragmented:
  assumes !(((uint16_t) NTOHS(header->fragmentOffset) & 16383)==0);
  assigns \result \from indirect:header,indirect:header->fragmentOffset;
 behavior unicast:
  assumes (((uint16_t) NTOHS(header->fragmentOffset) & 16383)==0) && !((header->destAddr & IPV4_MULTICAST_MASK)==IPV4_MULTICAST_PREFIX);
  assigns \result \from indirect:header,indirect:header->fragmentOffset,indirect:header->destAddr;
 behavior protocol:
  assumes (((uint16_t) NTOHS(header->fragmentOffset) & 16383)==0) && ((header->destAddr & IPV4_MULTICAST_MASK)==IPV4_MULTICAST_PREFIX);
  assigns \result \from header->protocol,indirect:header,indirect:header->fragmentOffset,indirect:header->destAddr,indirect:header->protocol;
 complete behaviors;
 disjoint behaviors;
*/
bool_t ipv4TrapIgmpPacket(Ipv4Header *header);

void ipv4UpdateInStats(NetInterface *interface, Ipv4Addr destIpAddr,
   size_t length);

void ipv4UpdateOutStats(NetInterface *interface, Ipv4Addr destIpAddr,
   size_t length);

/*@
#if (IPV4_STATS_SUPPORT == ENABLED)
 requires (error==ERROR_INVALID_HEADER || error==ERROR_INVALID_ADDRESS || error==ERROR_PROTOCOL_UNREACHABLE || error==ERROR_INVALID_LENGTH) ==> \valid_read(&interface->netContext);
 requires (error==ERROR_INVALID_HEADER || error==ERROR_INVALID_ADDRESS || error==ERROR_PROTOCOL_UNREACHABLE || error==ERROR_INVALID_LENGTH) ==> \initialized(&interface->netContext);
 requires (error==ERROR_INVALID_HEADER || error==ERROR_INVALID_ADDRESS || error==ERROR_PROTOCOL_UNREACHABLE || error==ERROR_INVALID_LENGTH) ==> \object_pointer(interface->netContext);
 requires error==ERROR_INVALID_HEADER ==> \valid(&interface->ipv4IfStats.inHdrErrors) && \valid(&interface->netContext->ipv4SystemStats.inHdrErrors);
 requires error==ERROR_INVALID_HEADER ==> \initialized(&interface->ipv4IfStats.inHdrErrors) && \initialized(&interface->netContext->ipv4SystemStats.inHdrErrors);
 requires error==ERROR_INVALID_ADDRESS ==> \valid(&interface->ipv4IfStats.inAddrErrors) && \valid(&interface->netContext->ipv4SystemStats.inAddrErrors);
 requires error==ERROR_INVALID_ADDRESS ==> \initialized(&interface->ipv4IfStats.inAddrErrors) && \initialized(&interface->netContext->ipv4SystemStats.inAddrErrors);
 requires error==ERROR_PROTOCOL_UNREACHABLE ==> \valid(&interface->ipv4IfStats.inUnknownProtos) && \valid(&interface->netContext->ipv4SystemStats.inUnknownProtos);
 requires error==ERROR_PROTOCOL_UNREACHABLE ==> \initialized(&interface->ipv4IfStats.inUnknownProtos) && \initialized(&interface->netContext->ipv4SystemStats.inUnknownProtos);
 requires error==ERROR_INVALID_LENGTH ==> \valid(&interface->ipv4IfStats.inTruncatedPkts) && \valid(&interface->netContext->ipv4SystemStats.inTruncatedPkts);
 requires error==ERROR_INVALID_LENGTH ==> \initialized(&interface->ipv4IfStats.inTruncatedPkts) && \initialized(&interface->netContext->ipv4SystemStats.inTruncatedPkts);
 requires error==ERROR_INVALID_HEADER ==> (\separated(interface,interface->netContext) || &interface->ipv4IfStats.inHdrErrors==&interface->netContext->ipv4SystemStats.inHdrErrors);
 requires error==ERROR_INVALID_ADDRESS ==> (\separated(interface,interface->netContext) || &interface->ipv4IfStats.inAddrErrors==&interface->netContext->ipv4SystemStats.inAddrErrors);
 requires error==ERROR_PROTOCOL_UNREACHABLE ==> (\separated(interface,interface->netContext) || &interface->ipv4IfStats.inUnknownProtos==&interface->netContext->ipv4SystemStats.inUnknownProtos);
 requires error==ERROR_INVALID_LENGTH ==> (\separated(interface,interface->netContext) || &interface->ipv4IfStats.inTruncatedPkts==&interface->netContext->ipv4SystemStats.inTruncatedPkts);
 terminates \true;
 exits \false;
 behavior ignored:
  assumes !(error==ERROR_INVALID_HEADER || error==ERROR_INVALID_ADDRESS || error==ERROR_PROTOCOL_UNREACHABLE || error==ERROR_INVALID_LENGTH);
  assigns \nothing;
 behavior header:
  assumes error==ERROR_INVALID_HEADER;
  assigns interface->ipv4IfStats.inHdrErrors,interface->netContext->ipv4SystemStats.inHdrErrors \from interface->ipv4IfStats.inHdrErrors,interface->netContext->ipv4SystemStats.inHdrErrors,indirect:interface,indirect:interface->netContext,indirect:error;
  ensures interface->ipv4IfStats.inHdrErrors==(uint32_t)(\old(interface->ipv4IfStats.inHdrErrors)+1+((&interface->ipv4IfStats.inHdrErrors==\old(&interface->netContext->ipv4SystemStats.inHdrErrors))?1:0));
  ensures \old(interface->netContext)->ipv4SystemStats.inHdrErrors==(uint32_t)(\old(interface->netContext->ipv4SystemStats.inHdrErrors)+1+((&interface->ipv4IfStats.inHdrErrors==\old(&interface->netContext->ipv4SystemStats.inHdrErrors))?1:0));
  ensures \initialized(&interface->ipv4IfStats.inHdrErrors) && \initialized(&\old(interface->netContext)->ipv4SystemStats.inHdrErrors);
 behavior address:
  assumes error==ERROR_INVALID_ADDRESS;
  assigns interface->ipv4IfStats.inAddrErrors,interface->netContext->ipv4SystemStats.inAddrErrors \from interface->ipv4IfStats.inAddrErrors,interface->netContext->ipv4SystemStats.inAddrErrors,indirect:interface,indirect:interface->netContext,indirect:error;
  ensures interface->ipv4IfStats.inAddrErrors==(uint32_t)(\old(interface->ipv4IfStats.inAddrErrors)+1+((&interface->ipv4IfStats.inAddrErrors==\old(&interface->netContext->ipv4SystemStats.inAddrErrors))?1:0));
  ensures \old(interface->netContext)->ipv4SystemStats.inAddrErrors==(uint32_t)(\old(interface->netContext->ipv4SystemStats.inAddrErrors)+1+((&interface->ipv4IfStats.inAddrErrors==\old(&interface->netContext->ipv4SystemStats.inAddrErrors))?1:0));
  ensures \initialized(&interface->ipv4IfStats.inAddrErrors) && \initialized(&\old(interface->netContext)->ipv4SystemStats.inAddrErrors);
 behavior protocol:
  assumes error==ERROR_PROTOCOL_UNREACHABLE;
  assigns interface->ipv4IfStats.inUnknownProtos,interface->netContext->ipv4SystemStats.inUnknownProtos \from interface->ipv4IfStats.inUnknownProtos,interface->netContext->ipv4SystemStats.inUnknownProtos,indirect:interface,indirect:interface->netContext,indirect:error;
  ensures interface->ipv4IfStats.inUnknownProtos==(uint32_t)(\old(interface->ipv4IfStats.inUnknownProtos)+1+((&interface->ipv4IfStats.inUnknownProtos==\old(&interface->netContext->ipv4SystemStats.inUnknownProtos))?1:0));
  ensures \old(interface->netContext)->ipv4SystemStats.inUnknownProtos==(uint32_t)(\old(interface->netContext->ipv4SystemStats.inUnknownProtos)+1+((&interface->ipv4IfStats.inUnknownProtos==\old(&interface->netContext->ipv4SystemStats.inUnknownProtos))?1:0));
  ensures \initialized(&interface->ipv4IfStats.inUnknownProtos) && \initialized(&\old(interface->netContext)->ipv4SystemStats.inUnknownProtos);
 behavior length:
  assumes error==ERROR_INVALID_LENGTH;
  assigns interface->ipv4IfStats.inTruncatedPkts,interface->netContext->ipv4SystemStats.inTruncatedPkts \from interface->ipv4IfStats.inTruncatedPkts,interface->netContext->ipv4SystemStats.inTruncatedPkts,indirect:interface,indirect:interface->netContext,indirect:error;
  ensures interface->ipv4IfStats.inTruncatedPkts==(uint32_t)(\old(interface->ipv4IfStats.inTruncatedPkts)+1+((&interface->ipv4IfStats.inTruncatedPkts==\old(&interface->netContext->ipv4SystemStats.inTruncatedPkts))?1:0));
  ensures \old(interface->netContext)->ipv4SystemStats.inTruncatedPkts==(uint32_t)(\old(interface->netContext->ipv4SystemStats.inTruncatedPkts)+1+((&interface->ipv4IfStats.inTruncatedPkts==\old(&interface->netContext->ipv4SystemStats.inTruncatedPkts))?1:0));
  ensures \initialized(&interface->ipv4IfStats.inTruncatedPkts) && \initialized(&\old(interface->netContext)->ipv4SystemStats.inTruncatedPkts);
 complete behaviors;
 disjoint behaviors;
#else
 terminates \false;
 exits \true;
 //Disabled statistics profile is outside this reviewed proof.
#endif
*/
void ipv4UpdateErrorStats(NetInterface *interface, error_t error);

//C++ guard
#ifdef __cplusplus
}
#endif

#endif
