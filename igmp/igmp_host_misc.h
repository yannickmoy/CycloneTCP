/**
 * @file igmp_host_misc.h
 * @brief Helper functions for IGMP host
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

#ifndef _IGMP_HOST_MISC_H
#define _IGMP_HOST_MISC_H

//Dependencies
#include "core/net.h"
#include "igmp/igmp_host.h"

//C++ guard
#ifdef __cplusplus
extern "C" {
#endif

//IGMP host related functions
/*@
#if !defined(IGMP_TRACE_LEVEL)
   requires \valid(context);
   requires \forall integer k; 0 <= k < IPV4_MULTICAST_FILTER_SIZE ==> \initialized(&context->groups[k].state);
   requires \forall integer k; 0 <= k < IPV4_MULTICAST_FILTER_SIZE && context->groups[k].state != IGMP_HOST_GROUP_STATE_NON_MEMBER ==> \initialized(&context->groups[k].filterMode);
   requires \forall integer k; 0 <= k < IPV4_MULTICAST_FILTER_SIZE && context->groups[k].state != IGMP_HOST_GROUP_STATE_NON_MEMBER && context->groups[k].filterMode == IP_FILTER_MODE_INCLUDE ==> \initialized(&context->groups[k].filter.numSources);
   terminates \true;
   exits \false;
   assigns context->compatibilityMode \from compatibilityMode, indirect: context;
   assigns context->generalQueryTimer.running, context->stateChangeReportTimer.running \from indirect: context;
   assigns context->groups[0 .. IPV4_MULTICAST_FILTER_SIZE-1].state \from context->groups[0 .. IPV4_MULTICAST_FILTER_SIZE-1].state, indirect: context, indirect: context->groups[0 .. IPV4_MULTICAST_FILTER_SIZE-1].state, indirect: context->groups[0 .. IPV4_MULTICAST_FILTER_SIZE-1].filterMode, indirect: context->groups[0 .. IPV4_MULTICAST_FILTER_SIZE-1].filter.numSources;
   assigns context->groups[0 .. IPV4_MULTICAST_FILTER_SIZE-1].retransmitCount \from context->groups[0 .. IPV4_MULTICAST_FILTER_SIZE-1].retransmitCount, indirect: context, indirect: context->groups[0 .. IPV4_MULTICAST_FILTER_SIZE-1].state, indirect: context->groups[0 .. IPV4_MULTICAST_FILTER_SIZE-1].filterMode, indirect: context->groups[0 .. IPV4_MULTICAST_FILTER_SIZE-1].filter.numSources;
   assigns context->groups[0 .. IPV4_MULTICAST_FILTER_SIZE-1].timer.running \from context->groups[0 .. IPV4_MULTICAST_FILTER_SIZE-1].timer.running, indirect: context, indirect: context->groups[0 .. IPV4_MULTICAST_FILTER_SIZE-1].state, indirect: context->groups[0 .. IPV4_MULTICAST_FILTER_SIZE-1].filterMode, indirect: context->groups[0 .. IPV4_MULTICAST_FILTER_SIZE-1].filter.numSources;
#if (IPV4_MAX_MULTICAST_SOURCES > 0)
   assigns context->groups[0 .. IPV4_MULTICAST_FILTER_SIZE-1].allow.numSources \from context->groups[0 .. IPV4_MULTICAST_FILTER_SIZE-1].allow.numSources, indirect: context, indirect: context->groups[0 .. IPV4_MULTICAST_FILTER_SIZE-1].state, indirect: context->groups[0 .. IPV4_MULTICAST_FILTER_SIZE-1].filterMode, indirect: context->groups[0 .. IPV4_MULTICAST_FILTER_SIZE-1].filter.numSources;
   assigns context->groups[0 .. IPV4_MULTICAST_FILTER_SIZE-1].block.numSources \from context->groups[0 .. IPV4_MULTICAST_FILTER_SIZE-1].block.numSources, indirect: context, indirect: context->groups[0 .. IPV4_MULTICAST_FILTER_SIZE-1].state, indirect: context->groups[0 .. IPV4_MULTICAST_FILTER_SIZE-1].filterMode, indirect: context->groups[0 .. IPV4_MULTICAST_FILTER_SIZE-1].filter.numSources;
   assigns context->groups[0 .. IPV4_MULTICAST_FILTER_SIZE-1].queriedSources.numSources \from context->groups[0 .. IPV4_MULTICAST_FILTER_SIZE-1].queriedSources.numSources, indirect: context, indirect: context->groups[0 .. IPV4_MULTICAST_FILTER_SIZE-1].state, indirect: context->groups[0 .. IPV4_MULTICAST_FILTER_SIZE-1].filterMode, indirect: context->groups[0 .. IPV4_MULTICAST_FILTER_SIZE-1].filter.numSources;
#endif
   ensures context->compatibilityMode == compatibilityMode;
   ensures \initialized(&context->compatibilityMode);
   ensures context->generalQueryTimer.running == FALSE;
   ensures \initialized(&context->generalQueryTimer.running);
   ensures context->stateChangeReportTimer.running == FALSE;
   ensures \initialized(&context->stateChangeReportTimer.running);
   ensures \forall integer k; 0 <= k < IPV4_MULTICAST_FILTER_SIZE ==> context->groups[k].state == (\at(context->groups[k].state != IGMP_HOST_GROUP_STATE_NON_MEMBER,Pre) && !(\old(context->groups[k].filterMode) == IP_FILTER_MODE_INCLUDE && \old(context->groups[k].filter.numSources) == 0) ? IGMP_HOST_GROUP_STATE_IDLE_MEMBER : IGMP_HOST_GROUP_STATE_NON_MEMBER);
   ensures \forall integer k; 0 <= k < IPV4_MULTICAST_FILTER_SIZE ==> \initialized(&context->groups[k].state);
   ensures \forall integer k; 0 <= k < IPV4_MULTICAST_FILTER_SIZE && \at(context->groups[k].state != IGMP_HOST_GROUP_STATE_NON_MEMBER,Pre) ==> context->groups[k].retransmitCount == 0;
   ensures \forall integer k; 0 <= k < IPV4_MULTICAST_FILTER_SIZE && \at(context->groups[k].state != IGMP_HOST_GROUP_STATE_NON_MEMBER,Pre) ==> \initialized(&context->groups[k].retransmitCount);
   ensures \forall integer k; 0 <= k < IPV4_MULTICAST_FILTER_SIZE && \at(context->groups[k].state != IGMP_HOST_GROUP_STATE_NON_MEMBER,Pre) ==> context->groups[k].timer.running == FALSE;
   ensures \forall integer k; 0 <= k < IPV4_MULTICAST_FILTER_SIZE && \at(context->groups[k].state != IGMP_HOST_GROUP_STATE_NON_MEMBER,Pre) ==> \initialized(&context->groups[k].timer.running);
#if (IPV4_MAX_MULTICAST_SOURCES > 0)
   ensures \forall integer k; 0 <= k < IPV4_MULTICAST_FILTER_SIZE && \at(context->groups[k].state != IGMP_HOST_GROUP_STATE_NON_MEMBER,Pre) ==> context->groups[k].allow.numSources == 0;
   ensures \forall integer k; 0 <= k < IPV4_MULTICAST_FILTER_SIZE && \at(context->groups[k].state != IGMP_HOST_GROUP_STATE_NON_MEMBER,Pre) ==> \initialized(&context->groups[k].allow.numSources);
   ensures \forall integer k; 0 <= k < IPV4_MULTICAST_FILTER_SIZE && \at(context->groups[k].state != IGMP_HOST_GROUP_STATE_NON_MEMBER,Pre) ==> context->groups[k].block.numSources == 0;
   ensures \forall integer k; 0 <= k < IPV4_MULTICAST_FILTER_SIZE && \at(context->groups[k].state != IGMP_HOST_GROUP_STATE_NON_MEMBER,Pre) ==> \initialized(&context->groups[k].block.numSources);
   ensures \forall integer k; 0 <= k < IPV4_MULTICAST_FILTER_SIZE && \at(context->groups[k].state != IGMP_HOST_GROUP_STATE_NON_MEMBER,Pre) ==> context->groups[k].queriedSources.numSources == 0;
   ensures \forall integer k; 0 <= k < IPV4_MULTICAST_FILTER_SIZE && \at(context->groups[k].state != IGMP_HOST_GROUP_STATE_NON_MEMBER,Pre) ==> \initialized(&context->groups[k].queriedSources.numSources);
#endif
#else
   terminates \false;
   exits \true;
   // Explicit logging configurations remain unreviewed.
#endif
*/
void igmpHostChangeCompatibilityMode(IgmpHostContext *context,
   IgmpVersion compatibilityMode);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void igmpHostSendMembershipReport(IgmpHostContext *context, Ipv4Addr groupAddr);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void igmpHostSendLeaveGroup(IgmpHostContext *context, Ipv4Addr groupAddr);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void igmpHostSendCurrentStateReport(IgmpHostContext *context,
   Ipv4Addr groupAddr);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void igmpHostSendStateChangeReport(IgmpHostContext *context);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void igmpHostFlushReportRecords(IgmpHostContext *context, NetBuffer *buffer,
   size_t offset, size_t *length);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void igmpHostProcessMessage(IgmpHostContext *context,
   const Ipv4PseudoHeader *pseudoHeader, const IgmpMessage *message,
   size_t length);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void igmpHostProcessMembershipQuery(IgmpHostContext *context,
   const Ipv4PseudoHeader *pseudoHeader, const IgmpMessage *message,
   size_t length);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void igmpHostProcessMembershipQueryV3(IgmpHostContext *context,
   const Ipv4PseudoHeader *pseudoHeader, const IgmpMembershipQueryV3 *message,
   size_t length);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \false;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void igmpHostProcessMembershipReport(IgmpHostContext *context,
   const Ipv4PseudoHeader *pseudoHeader, const IgmpMessage *message,
   size_t length);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \false;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void igmpHostMergeReports(IgmpHostGroup *group,
   IpFilterMode newFilterMode, const Ipv4SrcAddrList *newFilter);

/*@
   requires \valid_read(context);
   requires \forall integer k; 0 <= k < IPV4_MULTICAST_FILTER_SIZE ==> \initialized(&context->groups[k].state);
   requires \forall integer k; 0 <= k < IPV4_MULTICAST_FILTER_SIZE && context->groups[k].state != IGMP_HOST_GROUP_STATE_NON_MEMBER ==> \initialized(&context->groups[k].retransmitCount);
#if (IPV4_MAX_MULTICAST_SOURCES > 0)
   requires \forall integer k; 0 <= k < IPV4_MULTICAST_FILTER_SIZE && context->groups[k].state != IGMP_HOST_GROUP_STATE_NON_MEMBER && context->groups[k].retransmitCount == 0 ==> \initialized(&context->groups[k].allow.numSources);
   requires \forall integer k; 0 <= k < IPV4_MULTICAST_FILTER_SIZE && context->groups[k].state != IGMP_HOST_GROUP_STATE_NON_MEMBER && context->groups[k].retransmitCount == 0 && context->groups[k].allow.numSources == 0 ==> \initialized(&context->groups[k].block.numSources);
#endif
   terminates \true;
   exits \false;
#if (IPV4_MAX_MULTICAST_SOURCES > 0)
   assigns \result \from indirect: context, indirect: context->groups[0 .. IPV4_MULTICAST_FILTER_SIZE-1].state, indirect: context->groups[0 .. IPV4_MULTICAST_FILTER_SIZE-1].retransmitCount, indirect: context->groups[0 .. IPV4_MULTICAST_FILTER_SIZE-1].allow.numSources, indirect: context->groups[0 .. IPV4_MULTICAST_FILTER_SIZE-1].block.numSources;
   ensures \result == ((\exists integer k; 0 <= k < IPV4_MULTICAST_FILTER_SIZE && context->groups[k].state != IGMP_HOST_GROUP_STATE_NON_MEMBER && (context->groups[k].retransmitCount > 0 || context->groups[k].allow.numSources > 0 || context->groups[k].block.numSources > 0)) ? TRUE : FALSE);
#else
   assigns \result \from indirect: context, indirect: context->groups[0 .. IPV4_MULTICAST_FILTER_SIZE-1].state, indirect: context->groups[0 .. IPV4_MULTICAST_FILTER_SIZE-1].retransmitCount;
   ensures \result == ((\exists integer k; 0 <= k < IPV4_MULTICAST_FILTER_SIZE && context->groups[k].state != IGMP_HOST_GROUP_STATE_NON_MEMBER && context->groups[k].retransmitCount > 0) ? TRUE : FALSE);
#endif
*/
bool_t igmpHostGetRetransmitStatus(IgmpHostContext *context);
/*@
   requires \valid_read(group);
   requires \initialized(&group->retransmitCount);
#if (IPV4_MAX_MULTICAST_SOURCES > 0)
   requires group->retransmitCount == 0 ==> \initialized(&group->allow.numSources);
   requires group->retransmitCount == 0 && group->allow.numSources == 0 ==>
      \initialized(&group->block.numSources);
#endif
   terminates \true;
   exits \false;
#if (IPV4_MAX_MULTICAST_SOURCES > 0)
   assigns \result \from indirect: group, indirect: group->retransmitCount,
      indirect: group->allow.numSources, indirect: group->block.numSources;
   ensures \result == (group->retransmitCount > 0 || group->allow.numSources > 0 ||
      group->block.numSources > 0 ? TRUE : FALSE);
#else
   assigns \result \from indirect: group, indirect: group->retransmitCount;
   ensures \result == (group->retransmitCount > 0 ? TRUE : FALSE);
#endif
*/
bool_t igmpHostGetGroupRetransmitStatus(IgmpHostGroup *group);
/*@
   requires \valid(group);
   requires \initialized(&group->retransmitCount);
#if (IPV4_MAX_MULTICAST_SOURCES > 0)
   requires group->retransmitCount == 0 ==> \initialized(&group->allow.numSources);
   requires group->retransmitCount == 0 ==> group->allow.numSources <= IPV4_MAX_MULTICAST_SOURCES;
   requires group->retransmitCount == 0 ==> (\forall integer k; 0 <= k < group->allow.numSources ==> \initialized(&group->allow.sources[k]));
   requires group->retransmitCount == 0 ==> \initialized(&group->block.numSources);
   requires group->retransmitCount == 0 ==> group->block.numSources <= IPV4_MAX_MULTICAST_SOURCES;
   requires group->retransmitCount == 0 ==> (\forall integer k; 0 <= k < group->block.numSources ==> \initialized(&group->block.sources[k]));
#endif
   terminates \true;
   exits \false;
   behavior countdown:
      assumes group->retransmitCount > 0;
      assigns group->retransmitCount \from group->retransmitCount, indirect: group, indirect: group->retransmitCount;
      ensures group->retransmitCount == \old(group->retransmitCount)-1;
      ensures \initialized(&group->retransmitCount);
   behavior sources:
      assumes group->retransmitCount == 0;
#if (IPV4_MAX_MULTICAST_SOURCES > 0)
      assigns group->allow.numSources \from group->allow.numSources, group->allow.sources[0 .. group->allow.numSources-1], indirect: group, indirect: group->retransmitCount, indirect: group->allow.numSources, indirect: group->allow.sources[0 .. group->allow.numSources-1];
      assigns group->allow.sources[0 .. group->allow.numSources-1] \from group->allow.numSources, group->allow.sources[0 .. group->allow.numSources-1], indirect: group, indirect: group->retransmitCount, indirect: group->allow.numSources, indirect: group->allow.sources[0 .. group->allow.numSources-1];
      ensures group->allow.numSources <= \old(group->allow.numSources);
      ensures \initialized(&group->allow.numSources);
      ensures \forall integer k; 0 <= k < group->allow.numSources ==> \initialized(&group->allow.sources[k]);
      assigns group->block.numSources \from group->block.numSources, group->block.sources[0 .. group->block.numSources-1], indirect: group, indirect: group->retransmitCount, indirect: group->block.numSources, indirect: group->block.sources[0 .. group->block.numSources-1];
      assigns group->block.sources[0 .. group->block.numSources-1] \from group->block.numSources, group->block.sources[0 .. group->block.numSources-1], indirect: group, indirect: group->retransmitCount, indirect: group->block.numSources, indirect: group->block.sources[0 .. group->block.numSources-1];
      ensures group->block.numSources <= \old(group->block.numSources);
      ensures \initialized(&group->block.numSources);
      ensures \forall integer k; 0 <= k < group->block.numSources ==> \initialized(&group->block.sources[k]);
#else
      assigns \nothing;
#endif
   complete behaviors;
   disjoint behaviors;
*/
void igmpHostDecGroupRetransmitCounters(IgmpHostGroup *group);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
IgmpHostGroup *igmpHostCreateGroup(IgmpHostContext *context,
   Ipv4Addr groupAddr);

/*@
   requires \valid_read(context);
   requires \forall integer k; 0 <= k < IPV4_MULTICAST_FILTER_SIZE ==> \initialized(&context->groups[k].state);
   requires \forall integer k; 0 <= k < IPV4_MULTICAST_FILTER_SIZE && context->groups[k].state != IGMP_HOST_GROUP_STATE_NON_MEMBER ==> \initialized(&context->groups[k].addr);
   terminates \true;
   exits \false;
      assigns \result \from context, groupAddr, context->groups[0 .. IPV4_MULTICAST_FILTER_SIZE-1].state, context->groups[0 .. IPV4_MULTICAST_FILTER_SIZE-1].addr,
         indirect: context, indirect: groupAddr, indirect: context->groups[0 .. IPV4_MULTICAST_FILTER_SIZE-1].state, indirect: context->groups[0 .. IPV4_MULTICAST_FILTER_SIZE-1].addr;
      ensures \result == \null <==> (\forall integer k; 0 <= k < IPV4_MULTICAST_FILTER_SIZE ==> !(context->groups[k].state != IGMP_HOST_GROUP_STATE_NON_MEMBER && context->groups[k].addr == groupAddr));
      ensures \result != \null ==> \valid_read(\result);
      ensures \result != \null ==> \initialized(&\result->state);
      ensures \result != \null ==> \initialized(&\result->addr);
      ensures \result != \null ==> (\exists integer k; 0 <= k < IPV4_MULTICAST_FILTER_SIZE && \result == &context->groups[k] &&
         (context->groups[k].state != IGMP_HOST_GROUP_STATE_NON_MEMBER && context->groups[k].addr == groupAddr) && (\forall integer j; 0 <= j < k ==> !(context->groups[j].state != IGMP_HOST_GROUP_STATE_NON_MEMBER && context->groups[j].addr == groupAddr)));
*/
IgmpHostGroup *igmpHostFindGroup(IgmpHostContext *context, Ipv4Addr groupAddr);
/*@
   requires \valid_read(group);
   requires \initialized(&group->state);
   requires group->state != IGMP_HOST_GROUP_STATE_NON_MEMBER && multicastAddr != IPV4_UNSPECIFIED_ADDR ==>
      \initialized(&group->addr);
   terminates \true;
   exits \false;
   assigns \result \from indirect: group, indirect: group->state,
      indirect: group->addr, indirect: multicastAddr;
   ensures \result ==
      (group->state != IGMP_HOST_GROUP_STATE_NON_MEMBER &&
       (multicastAddr == IPV4_UNSPECIFIED_ADDR || multicastAddr == group->addr) ? TRUE : FALSE);
*/
bool_t igmpHostMatchGroup(IgmpHostGroup *group, Ipv4Addr multicastAddr);
/*@
// The current proof profile leaves IGMP_TRACE_LEVEL undefined (debug arguments are omitted).
// Explicit trace-level configurations remain unreviewed here; this guard also
// avoids dependence on whether debug.h was included before this declaration.
#if !defined(IGMP_TRACE_LEVEL)
   requires \valid(group);
   terminates \true;
   exits \false;
   assigns group->state \from indirect: group;
   ensures group->state == IGMP_HOST_GROUP_STATE_NON_MEMBER;
   ensures \initialized(&group->state);
#else
   terminates \false;
   exits \true;
   // Logging effects remain unresolved; no bounded assigns guarantee.
#endif
*/
void igmpHostDeleteGroup(IgmpHostGroup *group);
/*@
#if !defined(IGMP_TRACE_LEVEL)
   requires \valid(context);
   requires \forall integer k; 0 <= k < IPV4_MULTICAST_FILTER_SIZE ==> \initialized(&context->groups[k].state);
   requires \forall integer k; 0 <= k < IPV4_MULTICAST_FILTER_SIZE && context->groups[k].state != IGMP_HOST_GROUP_STATE_NON_MEMBER ==> \initialized(&context->groups[k].retransmitCount);
#if (IPV4_MAX_MULTICAST_SOURCES > 0)
   requires \forall integer k; 0 <= k < IPV4_MULTICAST_FILTER_SIZE && context->groups[k].state != IGMP_HOST_GROUP_STATE_NON_MEMBER && context->groups[k].retransmitCount == 0 ==> \initialized(&context->groups[k].allow.numSources);
   requires \forall integer k; 0 <= k < IPV4_MULTICAST_FILTER_SIZE && context->groups[k].state != IGMP_HOST_GROUP_STATE_NON_MEMBER && context->groups[k].retransmitCount == 0 && context->groups[k].allow.numSources == 0 ==> \initialized(&context->groups[k].block.numSources);
#endif
#if (IPV4_MAX_MULTICAST_SOURCES > 0)
   requires \forall integer k; 0 <= k < IPV4_MULTICAST_FILTER_SIZE && context->groups[k].state != IGMP_HOST_GROUP_STATE_NON_MEMBER && context->groups[k].retransmitCount == 0 && context->groups[k].allow.numSources == 0 && context->groups[k].block.numSources == 0 ==> \initialized(&context->groups[k].filterMode);
   requires \forall integer k; 0 <= k < IPV4_MULTICAST_FILTER_SIZE && context->groups[k].state != IGMP_HOST_GROUP_STATE_NON_MEMBER && context->groups[k].retransmitCount == 0 && context->groups[k].allow.numSources == 0 && context->groups[k].block.numSources == 0 && context->groups[k].filterMode == IP_FILTER_MODE_INCLUDE ==> \initialized(&context->groups[k].filter.numSources);
#else
   requires \forall integer k; 0 <= k < IPV4_MULTICAST_FILTER_SIZE && context->groups[k].state != IGMP_HOST_GROUP_STATE_NON_MEMBER && context->groups[k].retransmitCount == 0 ==> \initialized(&context->groups[k].filterMode);
   requires \forall integer k; 0 <= k < IPV4_MULTICAST_FILTER_SIZE && context->groups[k].state != IGMP_HOST_GROUP_STATE_NON_MEMBER && context->groups[k].retransmitCount == 0 && context->groups[k].filterMode == IP_FILTER_MODE_INCLUDE ==> \initialized(&context->groups[k].filter.numSources);
#endif
   terminates \true;
   exits \false;
#if (IPV4_MAX_MULTICAST_SOURCES > 0)
   assigns context->groups[0 .. IPV4_MULTICAST_FILTER_SIZE-1].state \from context->groups[0 .. IPV4_MULTICAST_FILTER_SIZE-1].state, indirect: context, indirect: context->groups[0 .. IPV4_MULTICAST_FILTER_SIZE-1].state, indirect: context->groups[0 .. IPV4_MULTICAST_FILTER_SIZE-1].retransmitCount, indirect: context->groups[0 .. IPV4_MULTICAST_FILTER_SIZE-1].filterMode, indirect: context->groups[0 .. IPV4_MULTICAST_FILTER_SIZE-1].filter.numSources, indirect: context->groups[0 .. IPV4_MULTICAST_FILTER_SIZE-1].allow.numSources, indirect: context->groups[0 .. IPV4_MULTICAST_FILTER_SIZE-1].block.numSources;
   ensures \forall integer k; 0 <= k < IPV4_MULTICAST_FILTER_SIZE ==> context->groups[k].state == (\at(context->groups[k].state != IGMP_HOST_GROUP_STATE_NON_MEMBER && context->groups[k].retransmitCount == 0 && context->groups[k].allow.numSources == 0 && context->groups[k].block.numSources == 0 && context->groups[k].filterMode == IP_FILTER_MODE_INCLUDE && context->groups[k].filter.numSources == 0,Pre) ? IGMP_HOST_GROUP_STATE_NON_MEMBER : \old(context->groups[k].state));
#else
   assigns context->groups[0 .. IPV4_MULTICAST_FILTER_SIZE-1].state \from context->groups[0 .. IPV4_MULTICAST_FILTER_SIZE-1].state, indirect: context, indirect: context->groups[0 .. IPV4_MULTICAST_FILTER_SIZE-1].state, indirect: context->groups[0 .. IPV4_MULTICAST_FILTER_SIZE-1].retransmitCount, indirect: context->groups[0 .. IPV4_MULTICAST_FILTER_SIZE-1].filterMode, indirect: context->groups[0 .. IPV4_MULTICAST_FILTER_SIZE-1].filter.numSources;
   ensures \forall integer k; 0 <= k < IPV4_MULTICAST_FILTER_SIZE ==> context->groups[k].state == (\at(context->groups[k].state != IGMP_HOST_GROUP_STATE_NON_MEMBER && context->groups[k].retransmitCount == 0 && context->groups[k].filterMode == IP_FILTER_MODE_INCLUDE && context->groups[k].filter.numSources == 0,Pre) ? IGMP_HOST_GROUP_STATE_NON_MEMBER : \old(context->groups[k].state));
#endif
   ensures \forall integer k; 0 <= k < IPV4_MULTICAST_FILTER_SIZE ==> \initialized(&context->groups[k].state);
#else
   terminates \false;
   exits \true;
   // Explicit logging configurations remain unreviewed.
#endif
*/
void igmpHostFlushUnusedGroups(IgmpHostContext *context);

/*@
#if (IPV4_MAX_MULTICAST_SOURCES > 0)
   requires \valid(list);
   requires \initialized(&list->numSources);
   requires list->numSources <= IPV4_MAX_MULTICAST_SOURCES;
   requires \forall integer k; 0 <= k < list->numSources ==> \initialized(&list->sources[k].addr);
   terminates \true;
   exits \false;
   behavior duplicate:
      assumes \exists integer k; 0 <= k < list->numSources && list->sources[k].addr == srcAddr;
      assigns \result \from indirect: list, indirect: list->numSources,
         indirect: list->sources[0 .. list->numSources-1].addr, indirect: srcAddr;
      ensures \result == NO_ERROR;
   behavior full:
      assumes \forall integer k; 0 <= k < list->numSources ==> list->sources[k].addr != srcAddr;
      assumes list->numSources == IPV4_MAX_MULTICAST_SOURCES;
      assigns \result \from indirect: list, indirect: list->numSources,
         indirect: list->sources[0 .. list->numSources-1].addr, indirect: srcAddr;
      ensures \result == ERROR_OUT_OF_RESOURCES;
   behavior append:
      assumes \forall integer k; 0 <= k < list->numSources ==> list->sources[k].addr != srcAddr;
      assumes list->numSources < IPV4_MAX_MULTICAST_SOURCES;
      assigns list->numSources \from list->numSources, indirect: list, indirect: list->numSources,
         indirect: list->sources[0 .. list->numSources-1].addr, indirect: srcAddr;
      assigns list->sources[list->numSources].addr \from srcAddr, indirect: list, indirect: list->numSources,
         indirect: list->sources[0 .. list->numSources-1].addr, indirect: srcAddr;
      assigns list->sources[list->numSources].retransmitCount \from indirect: list, indirect: list->numSources,
         indirect: list->sources[0 .. list->numSources-1].addr, indirect: srcAddr;
      assigns \result \from indirect: list, indirect: list->numSources,
         indirect: list->sources[0 .. list->numSources-1].addr, indirect: srcAddr;
      ensures \result == NO_ERROR;
      ensures list->numSources == \old(list->numSources)+1;
      ensures list->sources[\old(list->numSources)].addr == srcAddr;
      ensures list->sources[\old(list->numSources)].retransmitCount == IGMP_ROBUSTNESS_VARIABLE;
      ensures \initialized(&list->sources[\old(list->numSources)].addr);
      ensures \initialized(&list->sources[\old(list->numSources)].retransmitCount);
      ensures \forall integer k; 0 <= k < \old(list->numSources) ==>
         list->sources[k].addr == \old(list->sources[k].addr);
   complete behaviors;
   disjoint behaviors;
#else
   terminates \true;
   exits \false;
   assigns \nothing;
   ensures \result == ERROR_NOT_IMPLEMENTED;
#endif
*/
error_t igmpHostAddSrcAddr(IgmpHostSrcAddrList *list, Ipv4Addr srcAddr);
/*@
#if (IPV4_MAX_MULTICAST_SOURCES > 0)
   requires \valid(list);
   requires \initialized(&list->numSources);
   requires list->numSources <= IPV4_MAX_MULTICAST_SOURCES;
   requires \forall integer k; 0 <= k < list->numSources ==> \initialized(&list->sources[k]);
   terminates \true;
   exits \false;
   behavior absent:
      assumes \forall integer k; 0 <= k < list->numSources ==> list->sources[k].addr != srcAddr;
      assigns \nothing;
   behavior remove:
      assumes \exists integer k; 0 <= k < list->numSources && list->sources[k].addr == srcAddr;
      assigns list->numSources \from list->numSources, indirect: list, indirect: list->numSources,
         indirect: list->sources[0 .. list->numSources-1], indirect: srcAddr;
      assigns list->sources[0 .. list->numSources-1] \from list->sources[0 .. list->numSources-1],
         indirect: list, indirect: list->numSources, indirect: list->sources[0 .. list->numSources-1], indirect: srcAddr;
      ensures list->numSources == \old(list->numSources)-1;
      ensures \initialized(&list->numSources);
      ensures \forall integer k; 0 <= k < list->numSources ==> \initialized(&list->sources[k]);
      ensures \exists integer p; 0 <= p < \old(list->numSources) &&
         \old(list->sources[p].addr) == srcAddr &&
         (\forall integer k; 0 <= k < p ==> \old(list->sources[k].addr) != srcAddr && list->sources[k] == \old(list->sources[k])) &&
         (\forall integer k; p <= k < list->numSources ==> list->sources[k] == \old(list->sources[k+1]));
      ensures list->sources[\old(list->numSources)-1] == \old(list->sources[list->numSources-1]);
   complete behaviors;
   disjoint behaviors;
#else
   terminates \true;
   exits \false;
   assigns \nothing;
#endif
*/
void igmpHostRemoveSrcAddr(IgmpHostSrcAddrList *list, Ipv4Addr srcAddr);
/*@
#if (IPV4_MAX_MULTICAST_SOURCES > 0)
   requires \valid_read(list);
   requires \initialized(&list->numSources);
   requires list->numSources <= IPV4_MAX_MULTICAST_SOURCES;
   requires \forall integer k; 0 <= k < list->numSources ==> \initialized(&list->sources[k].addr);
   terminates \true;
   exits \false;
   assigns \result \from list->numSources, list->sources[0 .. list->numSources-1].addr, srcAddr,
      indirect: list, indirect: list->numSources,
      indirect: list->sources[0 .. list->numSources-1].addr, indirect: srcAddr;
   ensures -1 <= \result < list->numSources;
   ensures \result == -1 <==>
      (\forall integer k; 0 <= k < list->numSources ==> list->sources[k].addr != srcAddr);
   ensures \result >= 0 ==> list->sources[\result].addr == srcAddr &&
      (\forall integer k; 0 <= k < \result ==> list->sources[k].addr != srcAddr);
#else
   terminates \true;
   exits \false;
   assigns \nothing;
   ensures \result == -1;
#endif
*/
int_t igmpHostFindSrcAddr(const IgmpHostSrcAddrList *list, Ipv4Addr srcAddr);

//C++ guard
#ifdef __cplusplus
}
#endif

#endif
