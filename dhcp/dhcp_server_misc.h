/**
 * @file dhcp_server_misc.h
 * @brief Helper functions for DHCP server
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

#ifndef _DHCP_SERVER_MISC_H
#define _DHCP_SERVER_MISC_H

//Dependencies
#include "core/net.h"
#include "dhcp/dhcp_server.h"

//C++ guard
#ifdef __cplusplus
extern "C" {
#endif

//DHCP server related functions
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void dhcpServerTick(DhcpServerContext *context);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void dhcpServerProcessMessage(NetInterface *interface,
   const IpPseudoHeader *pseudoHeader, const UdpHeader *udpHeader,
   const NetBuffer *buffer, size_t offset, const NetRxAncillary *ancillary,
   void *param);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void dhcpServerParseDiscover(DhcpServerContext *context,
   const DhcpMessage *message, size_t length);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void dhcpServerParseRequest(DhcpServerContext *context,
   const DhcpMessage *message, size_t length);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void dhcpServerParseDecline(DhcpServerContext *context,
   const DhcpMessage *message, size_t length);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \false;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void dhcpServerParseRelease(DhcpServerContext *context,
   const DhcpMessage *message, size_t length);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void dhcpServerParseInform(DhcpServerContext *context,
   const DhcpMessage *message, size_t length);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t dhcpServerSendReply(DhcpServerContext *context, uint8_t type,
   Ipv4Addr yourIpAddr, const DhcpMessage *request, size_t requestLen);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
DhcpServerBinding *dhcpServerCreateBinding(DhcpServerContext *context);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \false;
   assigns \nothing;
*/
DhcpServerBinding *dhcpServerFindBindingByMacAddr(DhcpServerContext *context,
   const MacAddr *macAddr);

/*@
   requires \valid_read(context);
   requires \forall integer k;0<=k<DHCP_SERVER_MAX_CLIENTS ==> \initialized(&context->clientBinding[k].state);
   requires \forall integer k;0<=k<DHCP_SERVER_MAX_CLIENTS && context->clientBinding[k].state != DHCP_SERVER_BINDING_STATE_NONE ==> \initialized(&context->clientBinding[k].ipAddr);
   terminates \true;
   exits \false;
   assigns \result \from context, indirect:context, indirect:ipAddr, indirect:context->clientBinding[0 .. DHCP_SERVER_MAX_CLIENTS-1].state, indirect:context->clientBinding[0 .. DHCP_SERVER_MAX_CLIENTS-1].ipAddr;
   ensures (\result == \null) <==> (\forall integer k;0<=k<DHCP_SERVER_MAX_CLIENTS ==> !(context->clientBinding[k].state != DHCP_SERVER_BINDING_STATE_NONE && context->clientBinding[k].ipAddr == ipAddr));
   ensures \result != \null ==> (\exists integer k;0<=k<DHCP_SERVER_MAX_CLIENTS && \result == &context->clientBinding[k] && context->clientBinding[k].state != DHCP_SERVER_BINDING_STATE_NONE && context->clientBinding[k].ipAddr == ipAddr && (\forall integer j;0<=j<k ==> context->clientBinding[j].state == DHCP_SERVER_BINDING_STATE_NONE || context->clientBinding[j].ipAddr != ipAddr));
   ensures \result == \null || \valid_read(\result);
   ensures \result != \null ==> \initialized(&\result->state) && \initialized(&\result->ipAddr);
*/
DhcpServerBinding *dhcpServerFindBindingByIpAddr(DhcpServerContext *context,
   Ipv4Addr ipAddr);

/*@
   predicate dhcpInitialAddressAvailable{L}(DhcpServerContext *context) =
      (uint32_t)NTOHL(context->nextIpAddr)>=(uint32_t)NTOHL(context->ipAddrRangeMin) &&
      (uint32_t)NTOHL(context->nextIpAddr)<=(uint32_t)NTOHL(context->ipAddrRangeMax) &&
      (\forall integer k;0<=k<DHCP_SERVER_MAX_CLIENTS ==> context->clientBinding[k].state==DHCP_SERVER_BINDING_STATE_NONE || context->clientBinding[k].ipAddr!=context->nextIpAddr) &&
      (\forall integer k;0<=k<IPV4_ADDR_LIST_SIZE ==> context->interface->ipv4Context.addrList[k].state==IPV4_ADDR_STATE_INVALID || context->interface->ipv4Context.addrList[k].addr!=context->nextIpAddr);
*/

/*@
   requires \valid(context);
   requires \valid(ipAddr);
   requires \separated(&context->nextIpAddr, &context->interface->ipv4Context.addrList[0 .. IPV4_ADDR_LIST_SIZE-1].state, &context->interface->ipv4Context.addrList[0 .. IPV4_ADDR_LIST_SIZE-1].addr);
   requires \initialized(&context->nextIpAddr) && \initialized(&context->ipAddrRangeMin) && \initialized(&context->ipAddrRangeMax);
   requires \initialized(&context->interface) && \valid_read(context->interface);
   requires \forall integer k;0<=k<DHCP_SERVER_MAX_CLIENTS ==> \initialized(&context->clientBinding[k].state);
   requires \forall integer k;0<=k<DHCP_SERVER_MAX_CLIENTS && context->clientBinding[k].state!=DHCP_SERVER_BINDING_STATE_NONE ==> \initialized(&context->clientBinding[k].ipAddr);
   requires \forall integer k;0<=k<IPV4_ADDR_LIST_SIZE ==> \initialized(&context->interface->ipv4Context.addrList[k].state);
   requires \forall integer k;0<=k<IPV4_ADDR_LIST_SIZE && context->interface->ipv4Context.addrList[k].state!=IPV4_ADDR_STATE_INVALID ==> \initialized(&context->interface->ipv4Context.addrList[k].addr);
   terminates \true;
   exits \false;
   assigns \result,context->nextIpAddr,*ipAddr \from *ipAddr,context->nextIpAddr,context->ipAddrRangeMin,context->ipAddrRangeMax,context->clientBinding[0 .. DHCP_SERVER_MAX_CLIENTS-1].state,context->clientBinding[0 .. DHCP_SERVER_MAX_CLIENTS-1].ipAddr,context->interface->ipv4Context.addrList[0 .. IPV4_ADDR_LIST_SIZE-1].state,context->interface->ipv4Context.addrList[0 .. IPV4_ADDR_LIST_SIZE-1].addr,indirect:context,indirect:ipAddr,indirect:context->interface,indirect:context->nextIpAddr,indirect:context->ipAddrRangeMin,indirect:context->ipAddrRangeMax,indirect:context->clientBinding[0 .. DHCP_SERVER_MAX_CLIENTS-1].state,indirect:context->clientBinding[0 .. DHCP_SERVER_MAX_CLIENTS-1].ipAddr,indirect:context->interface->ipv4Context.addrList[0 .. IPV4_ADDR_LIST_SIZE-1].state,indirect:context->interface->ipv4Context.addrList[0 .. IPV4_ADDR_LIST_SIZE-1].addr;
   ensures \result==NO_ERROR || \result==ERROR_NO_ADDRESS;
   ensures dhcpInitialAddressAvailable{Pre}(context) ==> \result==NO_ERROR && *ipAddr==\old(context->nextIpAddr) && context->nextIpAddr==\old(context->nextIpAddr);
   ensures \result==NO_ERROR ==> *ipAddr==context->nextIpAddr;
   ensures \initialized(&context->nextIpAddr);
   ensures \result==NO_ERROR ==> \initialized(ipAddr);
   ensures \result==NO_ERROR ==> (uint32_t)NTOHL(*ipAddr)>=(uint32_t)NTOHL(\old(context->ipAddrRangeMin)) && (uint32_t)NTOHL(*ipAddr)<=(uint32_t)NTOHL(\old(context->ipAddrRangeMax));
   ensures \result==NO_ERROR ==> (\forall integer k;0<=k<DHCP_SERVER_MAX_CLIENTS ==> \old(context->clientBinding[k].state)==DHCP_SERVER_BINDING_STATE_NONE || \old(context->clientBinding[k].ipAddr)!=*ipAddr);
   ensures \result==NO_ERROR ==> (\forall integer k;0<=k<IPV4_ADDR_LIST_SIZE ==> \old(context->interface->ipv4Context.addrList[k].state)==IPV4_ADDR_STATE_INVALID || \old(context->interface->ipv4Context.addrList[k].addr)!=*ipAddr);
*/
error_t dhcpServerGetNextIpAddr(DhcpServerContext *context, Ipv4Addr *ipAddr);
/*@
   requires \valid_read(context);
   requires \initialized(&context->interface);
   requires context->interface==\null || \object_pointer(context->interface);
   requires \initialized(&context->ipAddrRangeMin);
   requires ((uint32_t) NTOHL(ipAddr))>=((uint32_t) NTOHL(context->ipAddrRangeMin)) ==> \initialized(&context->ipAddrRangeMax);
   requires ((uint32_t) NTOHL(ipAddr))>=((uint32_t) NTOHL(context->ipAddrRangeMin)) && ((uint32_t) NTOHL(ipAddr))<=((uint32_t) NTOHL(context->ipAddrRangeMax)) ==> \valid_read(context->interface);
   requires ((uint32_t) NTOHL(ipAddr))>=((uint32_t) NTOHL(context->ipAddrRangeMin)) && ((uint32_t) NTOHL(ipAddr))<=((uint32_t) NTOHL(context->ipAddrRangeMax)) ==> (\forall integer k;0<=k<IPV4_ADDR_LIST_SIZE ==> \initialized(&context->interface->ipv4Context.addrList[k].state));
   requires ((uint32_t) NTOHL(ipAddr))>=((uint32_t) NTOHL(context->ipAddrRangeMin)) && ((uint32_t) NTOHL(ipAddr))<=((uint32_t) NTOHL(context->ipAddrRangeMax)) ==> (\forall integer k;0<=k<IPV4_ADDR_LIST_SIZE && context->interface->ipv4Context.addrList[k].state!=IPV4_ADDR_STATE_INVALID ==> \initialized(&context->interface->ipv4Context.addrList[k].addr));
   terminates \true;
   exits \false;
   ensures \result==FALSE || \result==TRUE;
   behavior below:
      assumes ((uint32_t) NTOHL(ipAddr))<((uint32_t) NTOHL(context->ipAddrRangeMin));
      assigns \result \from indirect:context,indirect:ipAddr,indirect:context->ipAddrRangeMin;
      ensures \result==FALSE;
   behavior above:
      assumes ((uint32_t) NTOHL(ipAddr))>=((uint32_t) NTOHL(context->ipAddrRangeMin)) && ((uint32_t) NTOHL(ipAddr))>((uint32_t) NTOHL(context->ipAddrRangeMax));
      assigns \result \from indirect:context,indirect:ipAddr,indirect:context->ipAddrRangeMin,indirect:context->ipAddrRangeMax;
      ensures \result==FALSE;
   behavior inside:
      assumes ((uint32_t) NTOHL(ipAddr))>=((uint32_t) NTOHL(context->ipAddrRangeMin)) && ((uint32_t) NTOHL(ipAddr))<=((uint32_t) NTOHL(context->ipAddrRangeMax));
      assigns \result \from indirect:context,indirect:ipAddr,indirect:context->ipAddrRangeMin,indirect:context->ipAddrRangeMax,indirect:context->interface,indirect:context->interface->ipv4Context.addrList[0 .. IPV4_ADDR_LIST_SIZE-1].state,indirect:context->interface->ipv4Context.addrList[0 .. IPV4_ADDR_LIST_SIZE-1].addr;
      ensures (\result==TRUE) <==> (\forall integer k;0<=k<IPV4_ADDR_LIST_SIZE ==> context->interface->ipv4Context.addrList[k].state==IPV4_ADDR_STATE_INVALID || context->interface->ipv4Context.addrList[k].addr!=ipAddr);
   complete behaviors;
   disjoint behaviors;
*/
bool_t dhcpServerIsIpAddrInPool(DhcpServerContext *context, Ipv4Addr ipAddr);

//C++ guard
#ifdef __cplusplus
}
#endif

#endif
