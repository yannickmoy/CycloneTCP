/**
 * @file nat_misc.h
 * @brief Helper functions for NAT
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

#ifndef _NAT_MISC_H
#define _NAT_MISC_H

//Dependencies
#include "core/net.h"
#include "nat/nat.h"

/*@
   predicate proofNatInboundRuleMatch{L}(NatPortForwardingRule *rule, NatIpPacket *packet) =
      rule->protocol == packet->protocol && packet->destPort >= rule->publicPortMin && packet->destPort <= rule->publicPortMax;
   predicate proofNatOutboundRuleMatch{L}(NatPortForwardingRule *rule, NatIpPacket *packet) =
      rule->privateInterface == packet->interface && rule->protocol == packet->protocol && rule->privateIpAddr == packet->srcIpAddr &&
      packet->srcPort >= rule->privatePortMin && packet->srcPort <= rule->privatePortMax;
*/

/*@
   predicate proofNatInboundSessionMatch{L}(NatSession *session, NatIpPacket *packet) =
      session->protocol == packet->protocol && session->remoteIpAddr == packet->srcIpAddr && session->publicIpAddr == packet->destIpAddr &&
      (((session->protocol == IPV4_PROTOCOL_TCP || session->protocol == IPV4_PROTOCOL_UDP) && session->remotePort == packet->srcPort && session->publicPort == packet->destPort) ||
       (session->protocol == IPV4_PROTOCOL_ICMP && session->publicIcmpQueryId == packet->icmpQueryId && (packet->icmpType == 0 || packet->icmpType == 14 || packet->icmpType == 18)));
   predicate proofNatOutboundSessionMatch{L}(NatSession *session, NatIpPacket *packet) =
      session->privateInterface == packet->interface && session->protocol == packet->protocol && session->privateIpAddr == packet->srcIpAddr && session->remoteIpAddr == packet->destIpAddr &&
      (((session->protocol == IPV4_PROTOCOL_TCP || session->protocol == IPV4_PROTOCOL_UDP) && session->privatePort == packet->srcPort && session->remotePort == packet->destPort) ||
       (session->protocol == IPV4_PROTOCOL_ICMP && session->privateIcmpQueryId == packet->icmpQueryId && (packet->icmpType == 8 || packet->icmpType == 13 || packet->icmpType == 17)));
*/

//C++ guard
#ifdef __cplusplus
extern "C" {
#endif

//NAT related functions
/*@
#if defined(_OS_PORT_NONE_H)
   requires context != \null ==> \valid_read(context);
   requires context != \null ==> \initialized(&context->numSessions);
   requires context != \null ==> \initialized(&systemTicks);
   requires context != \null && context->numSessions > 0 ==> \initialized(&context->sessions);
   requires context != \null && context->numSessions > 0 ==> \valid_read(context->sessions + (0 .. context->numSessions-1));
   requires context != \null ==> (\forall integer j; 0 <= j < context->numSessions ==> \initialized(&context->sessions[j].protocol));
   requires context != \null ==> (\forall integer j; 0 <= j < context->numSessions && context->sessions[j].protocol != 0 ==> \initialized(&context->sessions[j].timestamp));
   requires context != \null ==> (\forall integer j; 0 <= j < context->numSessions && context->sessions[j].protocol != 0 ==> \valid(&context->sessions[j].protocol));
   requires context != \null && context->numSessions > 0 ==> \separated(&context->numSessions, &context->sessions, &context->sessions[0 .. context->numSessions-1].protocol);
   terminates \true;
   exits \false;
   behavior absent:
      assumes context == \null;
      assigns \nothing;
   behavior present:
      assumes context != \null;
      assigns context->sessions[0 .. context->numSessions-1].protocol \from context->sessions[0 .. context->numSessions-1].protocol,indirect:context->sessions[0 .. context->numSessions-1].protocol,indirect:context->sessions[0 .. context->numSessions-1].timestamp,indirect:context->sessions,indirect:context->numSessions,indirect:context,indirect:systemTicks;
      ensures \forall integer j; 0 <= j < \old(context->numSessions) ==> \old(context->sessions)[j].protocol == \old(context->sessions[j].protocol) || \old(context->sessions)[j].protocol == IPV4_PROTOCOL_NONE;
      ensures \forall integer j; 0 <= j < \old(context->numSessions) ==> \initialized(&\old(context->sessions)[j].protocol);
   complete behaviors;
   disjoint behaviors;
#endif
*/
void natTick(NatContext *context);

/*@
   requires context != \null ==> \valid_read(context);
   requires context != \null ==> \initialized(&context->running);
   requires context != \null && context->running != 0 ==> \initialized(&context->publicInterface);
   requires context != \null && context->running != 0 ==> context->publicInterface == \null || \object_pointer(context->publicInterface);
   terminates \true;
   exits \false;
   behavior absent:
      assumes context == \null;
      assigns \result \from indirect:context;
      ensures \result == FALSE;
   behavior inactive:
      assumes context != \null && context->running == 0;
      assigns \result \from indirect:context,indirect:context->running;
      ensures \result == FALSE;
   behavior active:
      assumes context != \null && context->running != 0;
      assigns \result \from indirect:context,indirect:context->running,indirect:interface,indirect:context->publicInterface;
      ensures \result == (context->publicInterface == interface ? TRUE : FALSE);
   complete behaviors;
   disjoint behaviors;
*/
bool_t natIsPublicInterface(NatContext *context, NetInterface *interface);
/*@
   requires context != \null ==> \valid_read(context);
   requires context != \null ==> \initialized(&context->running);
   requires context != \null && context->running != 0 ==> \initialized(&context->numPrivateInterfaces);
   requires context != \null && context->running != 0 ==> (context->numPrivateInterfaces <= NAT_MAX_PRIVATE_INTERFACES || (\exists integer k; 0 <= k < NAT_MAX_PRIVATE_INTERFACES && context->privateInterfaces[k] == interface));
   requires context != \null && context->running != 0 ==> (\forall integer k; 0 <= k < context->numPrivateInterfaces && k < NAT_MAX_PRIVATE_INTERFACES && (\forall integer j; 0 <= j < k ==> context->privateInterfaces[j] != interface) ==> \initialized(&context->privateInterfaces[k]));
   requires context != \null && context->running != 0 ==> (\forall integer k; 0 <= k < context->numPrivateInterfaces && k < NAT_MAX_PRIVATE_INTERFACES && (\forall integer j; 0 <= j < k ==> context->privateInterfaces[j] != interface) ==> context->privateInterfaces[k] == \null || \object_pointer(context->privateInterfaces[k]));
   terminates \true;
   exits \false;
   behavior absent:
      assumes context == \null;
      assigns \result \from indirect:context;
      ensures \result == FALSE;
   behavior inactive:
      assumes context != \null && context->running == 0;
      assigns \result \from indirect:context,indirect:context->running;
      ensures \result == FALSE;
   behavior active:
      assumes context != \null && context->running != 0;
      assigns \result \from indirect:context,indirect:context->running,indirect:interface,indirect:context->numPrivateInterfaces,
         indirect:context->privateInterfaces[0 .. (context->numPrivateInterfaces < NAT_MAX_PRIVATE_INTERFACES ? context->numPrivateInterfaces : NAT_MAX_PRIVATE_INTERFACES)-1];
      ensures \result == ((\exists integer k; 0 <= k < context->numPrivateInterfaces && k < NAT_MAX_PRIVATE_INTERFACES && context->privateInterfaces[k] == interface) ? TRUE : FALSE);
   complete behaviors;
   disjoint behaviors;
*/
bool_t natIsPrivateInterface(NatContext *context, NetInterface *interface);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t natProcessPacket(NatContext *context, NetInterface *inInterface,
   const Ipv4PseudoHeader *inPseudoHeader, const NetBuffer *inBuffer,
   size_t inOffset, NetRxAncillary *ancillary);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t natTranslateInboundPacket(NatContext *context, NatIpPacket *packet);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t natTranslateOutboundPacket(NatContext *context, NatIpPacket *packet);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t natForwardPacket(NatContext *context, const NatIpPacket *packet);

/*@
   requires \valid_read(context);
   requires \valid_read(packet);
   requires \initialized(&context->publicInterface);
   requires \initialized(&context->numPortForwardingRules);
   requires \initialized(&packet->interface);
   requires context->publicInterface == \null || \object_pointer(context->publicInterface);
   requires packet->interface == \null || \object_pointer(packet->interface);
   requires context->numPortForwardingRules > 0 ==> \initialized(&context->portForwardingRules);
   requires packet->interface == context->publicInterface && context->numPortForwardingRules > 0 ==> \initialized(&packet->protocol);
   requires packet->interface == context->publicInterface ==> (\forall integer j; (0 <= j < context->numPortForwardingRules && (\forall integer k; 0 <= k < j ==> !proofNatInboundRuleMatch(context->portForwardingRules+k, packet))) ==> \valid_read(context->portForwardingRules+j));
   requires packet->interface != context->publicInterface ==> (\forall integer j; (0 <= j < context->numPortForwardingRules && (\forall integer k; 0 <= k < j ==> !proofNatOutboundRuleMatch(context->portForwardingRules+k, packet))) ==> \valid_read(context->portForwardingRules+j));
   requires packet->interface == context->publicInterface ==> (\forall integer j; (0 <= j < context->numPortForwardingRules && (\forall integer k; 0 <= k < j ==> !proofNatInboundRuleMatch(context->portForwardingRules+k, packet))) ==> \initialized(&context->portForwardingRules[j].protocol));
   requires packet->interface == context->publicInterface ==> (\forall integer j; (0 <= j < context->numPortForwardingRules && (\forall integer k; 0 <= k < j ==> !proofNatInboundRuleMatch(context->portForwardingRules+k, packet))) && context->portForwardingRules[j].protocol == packet->protocol ==> \initialized(&packet->destPort) && \initialized(&context->portForwardingRules[j].publicPortMin));
   requires packet->interface == context->publicInterface ==> (\forall integer j; (0 <= j < context->numPortForwardingRules && (\forall integer k; 0 <= k < j ==> !proofNatInboundRuleMatch(context->portForwardingRules+k, packet))) && context->portForwardingRules[j].protocol == packet->protocol && packet->destPort >= context->portForwardingRules[j].publicPortMin ==> \initialized(&context->portForwardingRules[j].publicPortMax));
   requires packet->interface != context->publicInterface ==> (\forall integer j; (0 <= j < context->numPortForwardingRules && (\forall integer k; 0 <= k < j ==> !proofNatOutboundRuleMatch(context->portForwardingRules+k, packet))) ==> \initialized(&context->portForwardingRules[j].privateInterface));
   requires packet->interface != context->publicInterface ==> (\forall integer j; (0 <= j < context->numPortForwardingRules && (\forall integer k; 0 <= k < j ==> !proofNatOutboundRuleMatch(context->portForwardingRules+k, packet))) ==> context->portForwardingRules[j].privateInterface == \null || \object_pointer(context->portForwardingRules[j].privateInterface));
   requires packet->interface != context->publicInterface ==> (\forall integer j; (0 <= j < context->numPortForwardingRules && (\forall integer k; 0 <= k < j ==> !proofNatOutboundRuleMatch(context->portForwardingRules+k, packet))) && context->portForwardingRules[j].privateInterface == packet->interface ==> \initialized(&context->portForwardingRules[j].protocol) && \initialized(&packet->protocol));
   requires packet->interface != context->publicInterface ==> (\forall integer j; (0 <= j < context->numPortForwardingRules && (\forall integer k; 0 <= k < j ==> !proofNatOutboundRuleMatch(context->portForwardingRules+k, packet))) && context->portForwardingRules[j].privateInterface == packet->interface && context->portForwardingRules[j].protocol == packet->protocol ==> \initialized(&context->portForwardingRules[j].privateIpAddr) && \initialized(&packet->srcIpAddr));
   requires packet->interface != context->publicInterface ==> (\forall integer j; (0 <= j < context->numPortForwardingRules && (\forall integer k; 0 <= k < j ==> !proofNatOutboundRuleMatch(context->portForwardingRules+k, packet))) && context->portForwardingRules[j].privateInterface == packet->interface && context->portForwardingRules[j].protocol == packet->protocol && context->portForwardingRules[j].privateIpAddr == packet->srcIpAddr ==> \initialized(&context->portForwardingRules[j].privatePortMin) && \initialized(&packet->srcPort));
   requires packet->interface != context->publicInterface ==> (\forall integer j; (0 <= j < context->numPortForwardingRules && (\forall integer k; 0 <= k < j ==> !proofNatOutboundRuleMatch(context->portForwardingRules+k, packet))) && context->portForwardingRules[j].privateInterface == packet->interface && context->portForwardingRules[j].protocol == packet->protocol && context->portForwardingRules[j].privateIpAddr == packet->srcIpAddr && packet->srcPort >= context->portForwardingRules[j].privatePortMin ==> \initialized(&context->portForwardingRules[j].privatePortMax));
   terminates \true;
   exits \false;
   assigns \result \from context->portForwardingRules,indirect:context->portForwardingRules,indirect:context,indirect:packet,indirect:context->publicInterface,indirect:context->numPortForwardingRules,indirect:packet->interface,indirect:packet->protocol,indirect:packet->destPort,indirect:packet->srcPort,indirect:packet->srcIpAddr,indirect:context->portForwardingRules[0 .. context->numPortForwardingRules-1].protocol,indirect:context->portForwardingRules[0 .. context->numPortForwardingRules-1].publicPortMin,indirect:context->portForwardingRules[0 .. context->numPortForwardingRules-1].publicPortMax,indirect:context->portForwardingRules[0 .. context->numPortForwardingRules-1].privateInterface,indirect:context->portForwardingRules[0 .. context->numPortForwardingRules-1].privateIpAddr,indirect:context->portForwardingRules[0 .. context->numPortForwardingRules-1].privatePortMin,indirect:context->portForwardingRules[0 .. context->numPortForwardingRules-1].privatePortMax;
   ensures packet->interface == context->publicInterface && \result == \null ==> (\forall integer j; 0 <= j < context->numPortForwardingRules ==> !proofNatInboundRuleMatch(context->portForwardingRules+j, packet));
   ensures packet->interface == context->publicInterface && \result != \null ==> (\exists integer j; 0 <= j < context->numPortForwardingRules && \result == context->portForwardingRules+j && proofNatInboundRuleMatch(context->portForwardingRules+j, packet) && (\forall integer k; 0 <= k < j ==> !proofNatInboundRuleMatch(context->portForwardingRules+k, packet)));
   ensures packet->interface != context->publicInterface && \result == \null ==> (\forall integer j; 0 <= j < context->numPortForwardingRules ==> !proofNatOutboundRuleMatch(context->portForwardingRules+j, packet));
   ensures packet->interface != context->publicInterface && \result != \null ==> (\exists integer j; 0 <= j < context->numPortForwardingRules && \result == context->portForwardingRules+j && proofNatOutboundRuleMatch(context->portForwardingRules+j, packet) && (\forall integer k; 0 <= k < j ==> !proofNatOutboundRuleMatch(context->portForwardingRules+k, packet)));
   ensures \result != \null ==> \valid_read(\result);
*/
NatPortForwardingRule *natMatchPortForwardingRule(NatContext *context,
   const NatIpPacket *packet);

/*@
   requires \valid_read(context);
   requires \valid_read(packet);
   requires \initialized(&context->publicInterface);
   requires \initialized(&context->numSessions);
   requires \initialized(&packet->interface);
   requires context->publicInterface == \null || \object_pointer(context->publicInterface);
   requires packet->interface == \null || \object_pointer(packet->interface);
   requires context->numSessions > 0 ==> \initialized(&context->sessions);
   requires packet->interface == context->publicInterface && context->numSessions > 0 ==> \initialized(&packet->protocol);
   requires packet->interface == context->publicInterface ==> (\forall integer j; (0 <= j < context->numSessions && (\forall integer k; 0 <= k < j ==> !proofNatInboundSessionMatch(context->sessions+k, packet))) ==> \valid_read(context->sessions+j));
   requires packet->interface == context->publicInterface ==> (\forall integer j; (0 <= j < context->numSessions && (\forall integer k; 0 <= k < j ==> !proofNatInboundSessionMatch(context->sessions+k, packet))) ==> \initialized(&context->sessions[j].protocol));
   requires packet->interface == context->publicInterface ==> (\forall integer j; (0 <= j < context->numSessions && (\forall integer k; 0 <= k < j ==> !proofNatInboundSessionMatch(context->sessions+k, packet))) && context->sessions[j].protocol == packet->protocol ==> \initialized(&context->sessions[j].remoteIpAddr) && \initialized(&packet->srcIpAddr));
   requires packet->interface == context->publicInterface ==> (\forall integer j; (0 <= j < context->numSessions && (\forall integer k; 0 <= k < j ==> !proofNatInboundSessionMatch(context->sessions+k, packet))) && context->sessions[j].protocol == packet->protocol && context->sessions[j].remoteIpAddr == packet->srcIpAddr ==> \initialized(&context->sessions[j].publicIpAddr) && \initialized(&packet->destIpAddr));
   requires packet->interface == context->publicInterface ==> (\forall integer j; (0 <= j < context->numSessions && (\forall integer k; 0 <= k < j ==> !proofNatInboundSessionMatch(context->sessions+k, packet))) && context->sessions[j].protocol == packet->protocol && context->sessions[j].remoteIpAddr == packet->srcIpAddr && context->sessions[j].publicIpAddr == packet->destIpAddr && (context->sessions[j].protocol == IPV4_PROTOCOL_TCP || context->sessions[j].protocol == IPV4_PROTOCOL_UDP) ==> \initialized(&context->sessions[j].remotePort) && \initialized(&packet->srcPort));
   requires packet->interface == context->publicInterface ==> (\forall integer j; (0 <= j < context->numSessions && (\forall integer k; 0 <= k < j ==> !proofNatInboundSessionMatch(context->sessions+k, packet))) && context->sessions[j].protocol == packet->protocol && context->sessions[j].remoteIpAddr == packet->srcIpAddr && context->sessions[j].publicIpAddr == packet->destIpAddr && (context->sessions[j].protocol == IPV4_PROTOCOL_TCP || context->sessions[j].protocol == IPV4_PROTOCOL_UDP) && context->sessions[j].remotePort == packet->srcPort ==> \initialized(&context->sessions[j].publicPort) && \initialized(&packet->destPort));
   requires packet->interface == context->publicInterface ==> (\forall integer j; (0 <= j < context->numSessions && (\forall integer k; 0 <= k < j ==> !proofNatInboundSessionMatch(context->sessions+k, packet))) && context->sessions[j].protocol == packet->protocol && context->sessions[j].remoteIpAddr == packet->srcIpAddr && context->sessions[j].publicIpAddr == packet->destIpAddr && context->sessions[j].protocol == IPV4_PROTOCOL_ICMP ==> \initialized(&context->sessions[j].publicIcmpQueryId) && \initialized(&packet->icmpQueryId));
   requires packet->interface == context->publicInterface ==> (\forall integer j; (0 <= j < context->numSessions && (\forall integer k; 0 <= k < j ==> !proofNatInboundSessionMatch(context->sessions+k, packet))) && context->sessions[j].protocol == packet->protocol && context->sessions[j].remoteIpAddr == packet->srcIpAddr && context->sessions[j].publicIpAddr == packet->destIpAddr && context->sessions[j].protocol == IPV4_PROTOCOL_ICMP && context->sessions[j].publicIcmpQueryId == packet->icmpQueryId ==> \initialized(&packet->icmpType));
   requires packet->interface != context->publicInterface ==> (\forall integer j; (0 <= j < context->numSessions && (\forall integer k; 0 <= k < j ==> !proofNatOutboundSessionMatch(context->sessions+k, packet))) ==> \valid_read(context->sessions+j));
   requires packet->interface != context->publicInterface ==> (\forall integer j; (0 <= j < context->numSessions && (\forall integer k; 0 <= k < j ==> !proofNatOutboundSessionMatch(context->sessions+k, packet))) ==> \initialized(&context->sessions[j].privateInterface));
   requires packet->interface != context->publicInterface ==> (\forall integer j; (0 <= j < context->numSessions && (\forall integer k; 0 <= k < j ==> !proofNatOutboundSessionMatch(context->sessions+k, packet))) ==> context->sessions[j].privateInterface == \null || \object_pointer(context->sessions[j].privateInterface));
   requires packet->interface != context->publicInterface ==> (\forall integer j; (0 <= j < context->numSessions && (\forall integer k; 0 <= k < j ==> !proofNatOutboundSessionMatch(context->sessions+k, packet))) && context->sessions[j].privateInterface == packet->interface ==> \initialized(&context->sessions[j].protocol) && \initialized(&packet->protocol));
   requires packet->interface != context->publicInterface ==> (\forall integer j; (0 <= j < context->numSessions && (\forall integer k; 0 <= k < j ==> !proofNatOutboundSessionMatch(context->sessions+k, packet))) && context->sessions[j].privateInterface == packet->interface && context->sessions[j].protocol == packet->protocol ==> \initialized(&context->sessions[j].privateIpAddr) && \initialized(&packet->srcIpAddr));
   requires packet->interface != context->publicInterface ==> (\forall integer j; (0 <= j < context->numSessions && (\forall integer k; 0 <= k < j ==> !proofNatOutboundSessionMatch(context->sessions+k, packet))) && context->sessions[j].privateInterface == packet->interface && context->sessions[j].protocol == packet->protocol && context->sessions[j].privateIpAddr == packet->srcIpAddr ==> \initialized(&context->sessions[j].remoteIpAddr) && \initialized(&packet->destIpAddr));
   requires packet->interface != context->publicInterface ==> (\forall integer j; (0 <= j < context->numSessions && (\forall integer k; 0 <= k < j ==> !proofNatOutboundSessionMatch(context->sessions+k, packet))) && context->sessions[j].privateInterface == packet->interface && context->sessions[j].protocol == packet->protocol && context->sessions[j].privateIpAddr == packet->srcIpAddr && context->sessions[j].remoteIpAddr == packet->destIpAddr && (context->sessions[j].protocol == IPV4_PROTOCOL_TCP || context->sessions[j].protocol == IPV4_PROTOCOL_UDP) ==> \initialized(&context->sessions[j].privatePort) && \initialized(&packet->srcPort));
   requires packet->interface != context->publicInterface ==> (\forall integer j; (0 <= j < context->numSessions && (\forall integer k; 0 <= k < j ==> !proofNatOutboundSessionMatch(context->sessions+k, packet))) && context->sessions[j].privateInterface == packet->interface && context->sessions[j].protocol == packet->protocol && context->sessions[j].privateIpAddr == packet->srcIpAddr && context->sessions[j].remoteIpAddr == packet->destIpAddr && (context->sessions[j].protocol == IPV4_PROTOCOL_TCP || context->sessions[j].protocol == IPV4_PROTOCOL_UDP) && context->sessions[j].privatePort == packet->srcPort ==> \initialized(&context->sessions[j].remotePort) && \initialized(&packet->destPort));
   requires packet->interface != context->publicInterface ==> (\forall integer j; (0 <= j < context->numSessions && (\forall integer k; 0 <= k < j ==> !proofNatOutboundSessionMatch(context->sessions+k, packet))) && context->sessions[j].privateInterface == packet->interface && context->sessions[j].protocol == packet->protocol && context->sessions[j].privateIpAddr == packet->srcIpAddr && context->sessions[j].remoteIpAddr == packet->destIpAddr && context->sessions[j].protocol == IPV4_PROTOCOL_ICMP ==> \initialized(&context->sessions[j].privateIcmpQueryId) && \initialized(&packet->icmpQueryId));
   requires packet->interface != context->publicInterface ==> (\forall integer j; (0 <= j < context->numSessions && (\forall integer k; 0 <= k < j ==> !proofNatOutboundSessionMatch(context->sessions+k, packet))) && context->sessions[j].privateInterface == packet->interface && context->sessions[j].protocol == packet->protocol && context->sessions[j].privateIpAddr == packet->srcIpAddr && context->sessions[j].remoteIpAddr == packet->destIpAddr && context->sessions[j].protocol == IPV4_PROTOCOL_ICMP && context->sessions[j].privateIcmpQueryId == packet->icmpQueryId ==> \initialized(&packet->icmpType));
   terminates \true;
   exits \false;
   assigns \result \from context->sessions,indirect:context->sessions,indirect:context,indirect:packet,indirect:context->publicInterface,indirect:context->numSessions,indirect:packet->interface,indirect:packet->protocol,indirect:packet->srcIpAddr,indirect:packet->destIpAddr,indirect:packet->srcPort,indirect:packet->destPort,indirect:packet->icmpQueryId,indirect:packet->icmpType,indirect:context->sessions[0 .. context->numSessions-1].protocol,indirect:context->sessions[0 .. context->numSessions-1].remoteIpAddr,indirect:context->sessions[0 .. context->numSessions-1].publicIpAddr,indirect:context->sessions[0 .. context->numSessions-1].privateIpAddr,indirect:context->sessions[0 .. context->numSessions-1].privateInterface,indirect:context->sessions[0 .. context->numSessions-1].remotePort,indirect:context->sessions[0 .. context->numSessions-1].publicPort,indirect:context->sessions[0 .. context->numSessions-1].privatePort,indirect:context->sessions[0 .. context->numSessions-1].publicIcmpQueryId,indirect:context->sessions[0 .. context->numSessions-1].privateIcmpQueryId;
   ensures packet->interface == context->publicInterface && \result == \null ==> (\forall integer j; 0 <= j < context->numSessions ==> !proofNatInboundSessionMatch(context->sessions+j, packet));
   ensures packet->interface == context->publicInterface && \result != \null ==> (\exists integer j; 0 <= j < context->numSessions && \result == context->sessions+j && proofNatInboundSessionMatch(context->sessions+j, packet) && (\forall integer k; 0 <= k < j ==> !proofNatInboundSessionMatch(context->sessions+k, packet)));
   ensures packet->interface != context->publicInterface && \result == \null ==> (\forall integer j; 0 <= j < context->numSessions ==> !proofNatOutboundSessionMatch(context->sessions+j, packet));
   ensures packet->interface != context->publicInterface && \result != \null ==> (\exists integer j; 0 <= j < context->numSessions && \result == context->sessions+j && proofNatOutboundSessionMatch(context->sessions+j, packet) && (\forall integer k; 0 <= k < j ==> !proofNatOutboundSessionMatch(context->sessions+k, packet)));
   ensures \result != \null ==> \valid_read(\result);
*/
NatSession *natMatchSession(NatContext *context, const NatIpPacket *packet);

/*@
#if defined(_OS_PORT_NONE_H)
   requires \valid_read(context);
   requires \initialized(&context->numSessions);
   requires context->numSessions > 0 ==> \initialized(&context->sessions);
   requires \forall integer j; 0 <= j < context->numSessions && (\forall integer k; 0 <= k < j ==> context->sessions[k].protocol != IPV4_PROTOCOL_NONE) ==> \valid_read(context->sessions+j);
   requires \forall integer j; 0 <= j < context->numSessions && (\forall integer k; 0 <= k < j ==> context->sessions[k].protocol != IPV4_PROTOCOL_NONE) ==> \initialized(&context->sessions[j].protocol);
   requires (\forall integer j; 0 <= j < context->numSessions ==> context->sessions[j].protocol != IPV4_PROTOCOL_NONE) ==> \initialized(&systemTicks);
   requires context->numSessions > 1 && (\forall integer j; 0 <= j < context->numSessions ==> context->sessions[j].protocol != IPV4_PROTOCOL_NONE) ==> (\forall integer j; 0 <= j < context->numSessions ==> \initialized(&context->sessions[j].timestamp));
   terminates \true;
   exits \false;
   assigns \result \from context->sessions,indirect:context->sessions,indirect:context,indirect:context->numSessions,indirect:context->sessions[0 .. context->numSessions-1].protocol,indirect:context->sessions[0 .. context->numSessions-1].timestamp,indirect:systemTicks;
   ensures (\result == \null) <==> context->numSessions == 0;
   ensures context->numSessions > 0 ==> (\exists integer j; 0 <= j < context->numSessions && \result == context->sessions+j);
   ensures \forall integer j; 0 <= j < context->numSessions && context->sessions[j].protocol == IPV4_PROTOCOL_NONE && (\forall integer k; 0 <= k < j ==> context->sessions[k].protocol != IPV4_PROTOCOL_NONE) ==> \result == context->sessions+j;
   ensures \result != \null ==> \valid_read(\result);
   ensures \result != \null ==> \initialized(&\result->protocol);
#endif
*/
NatSession *natCreateSession(NatContext *context);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
uint16_t natAllocatePort(NatContext *context);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
uint16_t natAllocateIcmpQueryId(NatContext *context);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t natParseTransportHeader(NatIpPacket *packet);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t natTranslateTransportHeader(const NatIpPacket *packet,
   const Ipv4PseudoHeader *pseudoHeader, const NetBuffer *buffer,
   size_t offset);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void natDumpPacket(const NatIpPacket *packet);

//C++ guard
#ifdef __cplusplus
}
#endif

#endif
