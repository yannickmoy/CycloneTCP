/**
 * @file igmp_snooping_misc.h
 * @brief Helper functions for IGMP snooping switch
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

#ifndef _IGMP_SNOOPING_MISC_H
#define _IGMP_SNOOPING_MISC_H

//Dependencies
#include "core/net.h"
#include "igmp/igmp_snooping.h"

//C++ guard
#ifdef __cplusplus
extern "C" {
#endif

//IGMP snooping related functions
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void igmpSnoopingProcessMessage(IgmpSnoopingContext *context,
   const Ipv4PseudoHeader *pseudoHeader, const IgmpMessage *message,
   size_t length, const NetRxAncillary *ancillary);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void igmpSnoopingProcessMembershipQuery(IgmpSnoopingContext *context,
   const Ipv4PseudoHeader *pseudoHeader, const IgmpMessage *message,
   size_t length, const NetRxAncillary *ancillary);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void igmpSnoopingProcessMembershipReport(IgmpSnoopingContext *context,
   const Ipv4PseudoHeader *pseudoHeader, const IgmpMessage *message,
   size_t length, const NetRxAncillary *ancillary);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void igmpSnoopingProcessMembershipReportV3(IgmpSnoopingContext *context,
   const Ipv4PseudoHeader *pseudoHeader, const IgmpMembershipReportV3 *message,
   size_t length, const NetRxAncillary *ancillary);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void igmpSnoopingProcessLeaveGroup(IgmpSnoopingContext *context,
   const Ipv4PseudoHeader *pseudoHeader, const IgmpMessage *message,
   size_t length, const NetRxAncillary *ancillary);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void igmpSnoopingProcessUnknownMessage(IgmpSnoopingContext *context,
   const Ipv4PseudoHeader *pseudoHeader, const IgmpMessage *message,
   size_t length, const NetRxAncillary *ancillary);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t igmpSnoopingForwardMessage(IgmpSnoopingContext *context,
   uint32_t forwardPorts, const MacAddr *destMacAddr,
   const Ipv4PseudoHeader *pseudoHeader, const IgmpMessage *message,
   size_t length);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
IgmpSnoopingGroup *igmpSnoopingCreateGroup(IgmpSnoopingContext *context,
   Ipv4Addr groupAddr, uint8_t port);

/*@
   requires \valid_read(context);
   requires \initialized(&context->numGroups);
   requires context->numGroups > 0 ==> \initialized(&context->groups);
   requires context->numGroups > 0 ==> \valid_read(context->groups + (0 .. context->numGroups-1));
   requires \forall integer k; 0 <= k < context->numGroups ==> \initialized(&context->groups[k].state);
   requires \forall integer k; 0 <= k < context->numGroups && context->groups[k].state != IGMP_SNOOPING_GROUP_STATE_NO_MEMBERS_PRESENT ==> \initialized(&context->groups[k].addr);
   requires \forall integer k; 0 <= k < context->numGroups && context->groups[k].state != IGMP_SNOOPING_GROUP_STATE_NO_MEMBERS_PRESENT && context->groups[k].addr == groupAddr ==> \initialized(&context->groups[k].port);
   terminates \true;
   exits \false;
   behavior empty:
      assumes context->numGroups == 0;
      assigns \result \from indirect: context, indirect: context->numGroups;
      ensures \result == \null;
   behavior scan:
      assumes context->numGroups > 0;
      assigns \result \from context, groupAddr, port, context->groups, context->numGroups, context->groups[0 .. context->numGroups-1].state, context->groups[0 .. context->numGroups-1].addr, context->groups[0 .. context->numGroups-1].port,
         indirect: context, indirect: groupAddr, indirect: port, indirect: context->groups, indirect: context->numGroups, indirect: context->groups[0 .. context->numGroups-1].state, indirect: context->groups[0 .. context->numGroups-1].addr, indirect: context->groups[0 .. context->numGroups-1].port;
      ensures \result == \null <==> (\forall integer k; 0 <= k < context->numGroups ==> !(context->groups[k].state != IGMP_SNOOPING_GROUP_STATE_NO_MEMBERS_PRESENT && context->groups[k].addr == groupAddr && context->groups[k].port == port));
      ensures \result != \null ==> \valid_read(\result);
      ensures \result != \null ==> \initialized(&\result->state);
      ensures \result != \null ==> \initialized(&\result->addr);
      ensures \result != \null ==> \initialized(&\result->port);
      ensures \result != \null ==> (\exists integer k; 0 <= k < context->numGroups && \result == &context->groups[k] &&
         (context->groups[k].state != IGMP_SNOOPING_GROUP_STATE_NO_MEMBERS_PRESENT && context->groups[k].addr == groupAddr && context->groups[k].port == port) && (\forall integer j; 0 <= j < k ==> !(context->groups[j].state != IGMP_SNOOPING_GROUP_STATE_NO_MEMBERS_PRESENT && context->groups[j].addr == groupAddr && context->groups[j].port == port)));
   complete behaviors;
   disjoint behaviors;
*/
IgmpSnoopingGroup *igmpSnoopingFindGroup(IgmpSnoopingContext *context,
   Ipv4Addr groupAddr, uint8_t port);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void igmpSnoopingDeleteGroup(IgmpSnoopingContext *context,
   IgmpSnoopingGroup *group);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void igmpSnoopingEnableMonitoring(IgmpSnoopingContext *context, bool_t enable);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void igmpSnoopingUpdateStaticFdbEntry(IgmpSnoopingContext *context,
   Ipv4Addr groupAddr);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void igmpSnoopingSetUnknownMcastFwdPorts(IgmpSnoopingContext *context,
   bool_t enable, uint32_t forwardPorts);

/*@
   requires \valid_read(context);
   requires \initialized(&context->numPorts);
   terminates \true;
   exits \false;
   assigns \result \from context->numPorts, port, indirect: context,
      indirect: context->numPorts, indirect: port;
   behavior small_keep:
      assumes context->numPorts < 32;
      assumes port < 1 || port > 32 || port > context->numPorts;
      ensures \result == (uint32_t) ((uint32_t) (1U << context->numPorts) - 1U);
   behavior large_keep:
      assumes context->numPorts >= 32;
      assumes port < 1 || port > 32 || port > context->numPorts;
      ensures \result == 0xFFFFFFFFU;
   behavior small_exclude:
      assumes context->numPorts < 32;
      assumes 1 <= port <= 32 && port <= context->numPorts;
      ensures \result == ((uint32_t) ((uint32_t) (1U << context->numPorts) - 1U) &
         (uint32_t) ~(1U << (port-1)));
   behavior large_exclude:
      assumes context->numPorts >= 32;
      assumes 1 <= port <= 32 && port <= context->numPorts;
      ensures \result == (0xFFFFFFFFU & (uint32_t) ~(1U << (port-1)));
   complete behaviors;
   disjoint behaviors;
*/
uint32_t igmpSnoopingGetFloodPorts(IgmpSnoopingContext *context, uint_t port);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \false;
   assigns \nothing;
*/
uint32_t igmpSnoopingGetRouterPorts(IgmpSnoopingContext *context);

//C++ guard
#ifdef __cplusplus
}
#endif

#endif
