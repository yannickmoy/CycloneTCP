/**
 * @file dhcp_client_misc.h
 * @brief Helper functions for DHCP client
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

#ifndef _DHCP_CLIENT_MISC_H
#define _DHCP_CLIENT_MISC_H

//Dependencies
#include "core/net.h"
#include "dhcp/dhcp_client.h"

//C++ guard
#ifdef __cplusplus
extern "C" {
#endif

//DHCP client related functions
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void dhcpClientTick(DhcpClientContext *context);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void dhcpClientLinkChangeEvent(DhcpClientContext *context);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t dhcpClientSendDiscover(DhcpClientContext *context);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t dhcpClientSendRequest(DhcpClientContext *context);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t dhcpClientSendDecline(DhcpClientContext *context);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t dhcpClientSendRelease(DhcpClientContext *context);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void dhcpClientProcessMessage(NetInterface *interface,
   const IpPseudoHeader *pseudoHeader, const UdpHeader *udpHeader,
   const NetBuffer *buffer, size_t offset, const NetRxAncillary *ancillary,
   void *param);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void dhcpClientParseOffer(DhcpClientContext *context,
   const DhcpMessage *message, size_t length);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void dhcpClientParseAck(DhcpClientContext *context,
   const DhcpMessage *message, size_t length);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void dhcpClientParseNak(DhcpClientContext *context,
   const DhcpMessage *message, size_t length);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void dhcpClientCheckTimeout(DhcpClientContext *context);

/*@
#if defined(_OS_PORT_NONE_H)
   requires \valid_read(context);
   requires \initialized(&context->configStartTime);
   requires \initialized(&systemTicks);
   terminates \true;
   exits \false;
   assigns \result \from context->configStartTime,systemTicks,indirect:context->configStartTime,indirect:systemTicks,indirect:context;
#endif
*/
uint16_t dhcpClientComputeElapsedTime(DhcpClientContext *context);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void dhcpClientChangeState(DhcpClientContext *context,
   DhcpState newState, systime_t delay);

/*@
   requires \valid_read(context);
   requires \initialized(&context->interface);
   requires \initialized(&context->ipAddrIndex);
   requires \initialized(&context->manualDnsConfig);
   requires \valid(context->interface);
   requires context->ipAddrIndex < IPV4_ADDR_LIST_SIZE;
   terminates \true;
   exits \false;
   assigns context->interface->ipv4Context.addrList[context->ipAddrIndex].addr, context->interface->ipv4Context.addrList[context->ipAddrIndex].state, context->interface->ipv4Context.addrList[context->ipAddrIndex].subnetMask, context->interface->ipv4Context.addrList[context->ipAddrIndex].defaultGateway \from indirect:context, indirect:context->interface, indirect:context->ipAddrIndex;
   assigns context->interface->ipv4Context.dnsServerList[0 .. IPV4_DNS_SERVER_LIST_SIZE-1] \from context->interface->ipv4Context.dnsServerList[0 .. IPV4_DNS_SERVER_LIST_SIZE-1], indirect:context, indirect:context->interface, indirect:context->manualDnsConfig;
   ensures \old(context->interface)->ipv4Context.addrList[\old(context->ipAddrIndex)].addr == IPV4_UNSPECIFIED_ADDR;
   ensures \initialized(&\old(context->interface)->ipv4Context.addrList[\old(context->ipAddrIndex)].addr);
   ensures \old(context->interface)->ipv4Context.addrList[\old(context->ipAddrIndex)].state == IPV4_ADDR_STATE_INVALID;
   ensures \initialized(&\old(context->interface)->ipv4Context.addrList[\old(context->ipAddrIndex)].state);
   ensures \old(context->interface)->ipv4Context.addrList[\old(context->ipAddrIndex)].subnetMask == IPV4_UNSPECIFIED_ADDR;
   ensures \initialized(&\old(context->interface)->ipv4Context.addrList[\old(context->ipAddrIndex)].subnetMask);
   ensures \old(context->interface)->ipv4Context.addrList[\old(context->ipAddrIndex)].defaultGateway == IPV4_UNSPECIFIED_ADDR;
   ensures \initialized(&\old(context->interface)->ipv4Context.addrList[\old(context->ipAddrIndex)].defaultGateway);
   ensures \old(context->manualDnsConfig) != 0 ==> (\forall integer k; 0 <= k < IPV4_DNS_SERVER_LIST_SIZE ==> (\initialized(\old(context->interface)->ipv4Context.dnsServerList+k) <==> \initialized{Pre}(\at(context->interface,Pre)->ipv4Context.dnsServerList+k)));
   ensures \old(context->manualDnsConfig) != 0 ==> (\forall integer k; 0 <= k < IPV4_DNS_SERVER_LIST_SIZE && \initialized{Pre}(\at(context->interface,Pre)->ipv4Context.dnsServerList+k) ==> \old(context->interface)->ipv4Context.dnsServerList[k] == \old(context->interface->ipv4Context.dnsServerList[k]));
   behavior manual_dns:
      assumes context->manualDnsConfig != 0;
      assigns context->interface->ipv4Context.addrList[context->ipAddrIndex].addr, context->interface->ipv4Context.addrList[context->ipAddrIndex].state, context->interface->ipv4Context.addrList[context->ipAddrIndex].subnetMask, context->interface->ipv4Context.addrList[context->ipAddrIndex].defaultGateway \from indirect:context, indirect:context->interface, indirect:context->ipAddrIndex;
   behavior automatic_dns:
      assumes context->manualDnsConfig == 0;
      assigns context->interface->ipv4Context.addrList[context->ipAddrIndex].addr, context->interface->ipv4Context.addrList[context->ipAddrIndex].state, context->interface->ipv4Context.addrList[context->ipAddrIndex].subnetMask, context->interface->ipv4Context.addrList[context->ipAddrIndex].defaultGateway, context->interface->ipv4Context.dnsServerList[0 .. IPV4_DNS_SERVER_LIST_SIZE-1] \from context->interface->ipv4Context.dnsServerList[0 .. IPV4_DNS_SERVER_LIST_SIZE-1], indirect:context, indirect:context->interface, indirect:context->ipAddrIndex, indirect:context->manualDnsConfig;
      ensures \forall integer k; 0 <= k < IPV4_DNS_SERVER_LIST_SIZE ==> context->interface->ipv4Context.dnsServerList[k] == IPV4_UNSPECIFIED_ADDR;
      ensures \initialized(context->interface->ipv4Context.dnsServerList + (0 .. IPV4_DNS_SERVER_LIST_SIZE-1));
   complete behaviors;
   disjoint behaviors;
*/
void dhcpClientResetConfig(DhcpClientContext *context);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void dhcpClientDumpConfig(DhcpClientContext *context);

//C++ guard
#ifdef __cplusplus
}
#endif

#endif
