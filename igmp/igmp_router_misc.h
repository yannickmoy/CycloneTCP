/**
 * @file igmp_router_misc.h
 * @brief Helper functions fore IGMP router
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

#ifndef _IGMP_ROUTER_MISC_H
#define _IGMP_ROUTER_MISC_H

//Dependencies
#include "core/net.h"
#include "igmp/igmp_router.h"

//C++ guard
#ifdef __cplusplus
extern "C" {
#endif

//IGMP router related functions
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t igmpRouterSendGeneralQuery(IgmpRouterContext *context);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t igmpRouterSendGroupSpecificQuery(IgmpRouterContext *context,
   Ipv4Addr groupAddr);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t igmpRouterSendMembershipQuery(IgmpRouterContext *context,
   Ipv4Addr destAddr, Ipv4Addr groupAddr, systime_t maxRespTime);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void igmpRouterProcessMessage(IgmpRouterContext *context,
   const Ipv4PseudoHeader *pseudoHeader, const IgmpMessage *message,
   size_t length);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void igmpRouterProcessMembershipQuery(IgmpRouterContext *context,
   const Ipv4PseudoHeader *pseudoHeader, const IgmpMessage *message,
   size_t length);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void igmpRouterProcessMembershipReport(IgmpRouterContext *context,
   const Ipv4PseudoHeader *pseudoHeader, const IgmpMessage *message,
   size_t length);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void igmpRouterProcessLeaveGroup(IgmpRouterContext *context,
   const Ipv4PseudoHeader *pseudoHeader, const IgmpMessage *message,
   size_t length);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
IgmpRouterGroup *igmpRouterCreateGroup(IgmpRouterContext *context,
   Ipv4Addr groupAddr);

/*@
   requires \valid_read(context);
   requires \initialized(&context->numGroups);
   requires context->numGroups > 0 ==> \initialized(&context->groups);
   requires context->numGroups > 0 ==> \valid_read(context->groups + (0 .. context->numGroups-1));
   requires \forall integer k; 0 <= k < context->numGroups ==> \initialized(&context->groups[k].state);
   requires \forall integer k; 0 <= k < context->numGroups && context->groups[k].state != IGMP_ROUTER_GROUP_STATE_NO_MEMBERS_PRESENT ==> \initialized(&context->groups[k].addr);
   terminates \true;
   exits \false;
   behavior empty:
      assumes context->numGroups == 0;
      assigns \result \from indirect: context, indirect: context->numGroups;
      ensures \result == \null;
   behavior scan:
      assumes context->numGroups > 0;
      assigns \result \from context, groupAddr, context->groups, context->numGroups, context->groups[0 .. context->numGroups-1].state, context->groups[0 .. context->numGroups-1].addr,
         indirect: context, indirect: groupAddr, indirect: context->groups, indirect: context->numGroups, indirect: context->groups[0 .. context->numGroups-1].state, indirect: context->groups[0 .. context->numGroups-1].addr;
      ensures \result == \null <==> (\forall integer k; 0 <= k < context->numGroups ==> !(context->groups[k].state != IGMP_ROUTER_GROUP_STATE_NO_MEMBERS_PRESENT && context->groups[k].addr == groupAddr));
      ensures \result != \null ==> \valid_read(\result);
      ensures \result != \null ==> \initialized(&\result->state);
      ensures \result != \null ==> \initialized(&\result->addr);
      ensures \result != \null ==> (\exists integer k; 0 <= k < context->numGroups && \result == &context->groups[k] &&
         (context->groups[k].state != IGMP_ROUTER_GROUP_STATE_NO_MEMBERS_PRESENT && context->groups[k].addr == groupAddr) && (\forall integer j; 0 <= j < k ==> !(context->groups[j].state != IGMP_ROUTER_GROUP_STATE_NO_MEMBERS_PRESENT && context->groups[j].addr == groupAddr)));
   complete behaviors;
   disjoint behaviors;
*/
IgmpRouterGroup *igmpRouterFindGroup(IgmpRouterContext *context,
   Ipv4Addr groupAddr);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void igmpRouterDeleteGroup(IgmpRouterContext *context, IgmpRouterGroup *group);

//C++ guard
#ifdef __cplusplus
}
#endif

#endif
