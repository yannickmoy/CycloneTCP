/**
 * @file mld_node_misc.h
 * @brief Helper functions for MLD node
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

#ifndef _MLD_NODE_MISC_H
#define _MLD_NODE_MISC_H

//Dependencies
#include "core/net.h"
#include "mld/mld_node.h"

//C++ guard
#ifdef __cplusplus
extern "C" {
#endif

//MLD node related functions
/*@
#if !defined(MLD_TRACE_LEVEL)
   requires \valid(context);
   requires \forall integer k; 0 <= k < IPV6_MULTICAST_FILTER_SIZE ==> \initialized(&context->groups[k].state);
   requires \forall integer k; 0 <= k < IPV6_MULTICAST_FILTER_SIZE && context->groups[k].state != MLD_NODE_GROUP_STATE_NON_LISTENER ==> \initialized(&context->groups[k].filterMode);
   requires \forall integer k; 0 <= k < IPV6_MULTICAST_FILTER_SIZE && context->groups[k].state != MLD_NODE_GROUP_STATE_NON_LISTENER && context->groups[k].filterMode == IP_FILTER_MODE_INCLUDE ==> \initialized(&context->groups[k].filter.numSources);
   terminates \true;
   exits \false;
   assigns context->compatibilityMode \from compatibilityMode, indirect: context;
   assigns context->generalQueryTimer.running, context->stateChangeReportTimer.running \from indirect: context;
   assigns context->groups[0 .. IPV6_MULTICAST_FILTER_SIZE-1].state \from context->groups[0 .. IPV6_MULTICAST_FILTER_SIZE-1].state, indirect: context, indirect: context->groups[0 .. IPV6_MULTICAST_FILTER_SIZE-1].state, indirect: context->groups[0 .. IPV6_MULTICAST_FILTER_SIZE-1].filterMode, indirect: context->groups[0 .. IPV6_MULTICAST_FILTER_SIZE-1].filter.numSources;
   assigns context->groups[0 .. IPV6_MULTICAST_FILTER_SIZE-1].retransmitCount \from context->groups[0 .. IPV6_MULTICAST_FILTER_SIZE-1].retransmitCount, indirect: context, indirect: context->groups[0 .. IPV6_MULTICAST_FILTER_SIZE-1].state, indirect: context->groups[0 .. IPV6_MULTICAST_FILTER_SIZE-1].filterMode, indirect: context->groups[0 .. IPV6_MULTICAST_FILTER_SIZE-1].filter.numSources;
   assigns context->groups[0 .. IPV6_MULTICAST_FILTER_SIZE-1].timer.running \from context->groups[0 .. IPV6_MULTICAST_FILTER_SIZE-1].timer.running, indirect: context, indirect: context->groups[0 .. IPV6_MULTICAST_FILTER_SIZE-1].state, indirect: context->groups[0 .. IPV6_MULTICAST_FILTER_SIZE-1].filterMode, indirect: context->groups[0 .. IPV6_MULTICAST_FILTER_SIZE-1].filter.numSources;
#if (IPV6_MAX_MULTICAST_SOURCES > 0)
   assigns context->groups[0 .. IPV6_MULTICAST_FILTER_SIZE-1].allow.numSources \from context->groups[0 .. IPV6_MULTICAST_FILTER_SIZE-1].allow.numSources, indirect: context, indirect: context->groups[0 .. IPV6_MULTICAST_FILTER_SIZE-1].state, indirect: context->groups[0 .. IPV6_MULTICAST_FILTER_SIZE-1].filterMode, indirect: context->groups[0 .. IPV6_MULTICAST_FILTER_SIZE-1].filter.numSources;
   assigns context->groups[0 .. IPV6_MULTICAST_FILTER_SIZE-1].block.numSources \from context->groups[0 .. IPV6_MULTICAST_FILTER_SIZE-1].block.numSources, indirect: context, indirect: context->groups[0 .. IPV6_MULTICAST_FILTER_SIZE-1].state, indirect: context->groups[0 .. IPV6_MULTICAST_FILTER_SIZE-1].filterMode, indirect: context->groups[0 .. IPV6_MULTICAST_FILTER_SIZE-1].filter.numSources;
   assigns context->groups[0 .. IPV6_MULTICAST_FILTER_SIZE-1].queriedSources.numSources \from context->groups[0 .. IPV6_MULTICAST_FILTER_SIZE-1].queriedSources.numSources, indirect: context, indirect: context->groups[0 .. IPV6_MULTICAST_FILTER_SIZE-1].state, indirect: context->groups[0 .. IPV6_MULTICAST_FILTER_SIZE-1].filterMode, indirect: context->groups[0 .. IPV6_MULTICAST_FILTER_SIZE-1].filter.numSources;
#endif
   ensures context->compatibilityMode == compatibilityMode;
   ensures \initialized(&context->compatibilityMode);
   ensures context->generalQueryTimer.running == FALSE;
   ensures \initialized(&context->generalQueryTimer.running);
   ensures context->stateChangeReportTimer.running == FALSE;
   ensures \initialized(&context->stateChangeReportTimer.running);
   ensures \forall integer k; 0 <= k < IPV6_MULTICAST_FILTER_SIZE ==> context->groups[k].state == (\at(context->groups[k].state != MLD_NODE_GROUP_STATE_NON_LISTENER,Pre) && !(\old(context->groups[k].filterMode) == IP_FILTER_MODE_INCLUDE && \old(context->groups[k].filter.numSources) == 0) ? MLD_NODE_GROUP_STATE_IDLE_LISTENER : MLD_NODE_GROUP_STATE_NON_LISTENER);
   ensures \forall integer k; 0 <= k < IPV6_MULTICAST_FILTER_SIZE ==> \initialized(&context->groups[k].state);
   ensures \forall integer k; 0 <= k < IPV6_MULTICAST_FILTER_SIZE && \at(context->groups[k].state != MLD_NODE_GROUP_STATE_NON_LISTENER,Pre) ==> context->groups[k].retransmitCount == 0;
   ensures \forall integer k; 0 <= k < IPV6_MULTICAST_FILTER_SIZE && \at(context->groups[k].state != MLD_NODE_GROUP_STATE_NON_LISTENER,Pre) ==> \initialized(&context->groups[k].retransmitCount);
   ensures \forall integer k; 0 <= k < IPV6_MULTICAST_FILTER_SIZE && \at(context->groups[k].state != MLD_NODE_GROUP_STATE_NON_LISTENER,Pre) ==> context->groups[k].timer.running == FALSE;
   ensures \forall integer k; 0 <= k < IPV6_MULTICAST_FILTER_SIZE && \at(context->groups[k].state != MLD_NODE_GROUP_STATE_NON_LISTENER,Pre) ==> \initialized(&context->groups[k].timer.running);
#if (IPV6_MAX_MULTICAST_SOURCES > 0)
   ensures \forall integer k; 0 <= k < IPV6_MULTICAST_FILTER_SIZE && \at(context->groups[k].state != MLD_NODE_GROUP_STATE_NON_LISTENER,Pre) ==> context->groups[k].allow.numSources == 0;
   ensures \forall integer k; 0 <= k < IPV6_MULTICAST_FILTER_SIZE && \at(context->groups[k].state != MLD_NODE_GROUP_STATE_NON_LISTENER,Pre) ==> \initialized(&context->groups[k].allow.numSources);
   ensures \forall integer k; 0 <= k < IPV6_MULTICAST_FILTER_SIZE && \at(context->groups[k].state != MLD_NODE_GROUP_STATE_NON_LISTENER,Pre) ==> context->groups[k].block.numSources == 0;
   ensures \forall integer k; 0 <= k < IPV6_MULTICAST_FILTER_SIZE && \at(context->groups[k].state != MLD_NODE_GROUP_STATE_NON_LISTENER,Pre) ==> \initialized(&context->groups[k].block.numSources);
   ensures \forall integer k; 0 <= k < IPV6_MULTICAST_FILTER_SIZE && \at(context->groups[k].state != MLD_NODE_GROUP_STATE_NON_LISTENER,Pre) ==> context->groups[k].queriedSources.numSources == 0;
   ensures \forall integer k; 0 <= k < IPV6_MULTICAST_FILTER_SIZE && \at(context->groups[k].state != MLD_NODE_GROUP_STATE_NON_LISTENER,Pre) ==> \initialized(&context->groups[k].queriedSources.numSources);
#endif
#else
   terminates \false;
   exits \true;
   // Explicit logging configurations remain unreviewed.
#endif
*/
void mldNodeChangeCompatibilityMode(MldNodeContext *context,
   MldVersion compatibilityMode);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void mldNodeSendUnsolicitedReport(MldNodeContext *context,
   const Ipv6Addr *groupAddr);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void mldNodeSendListenerReport(MldNodeContext *context,
   const Ipv6Addr *groupAddr);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void mldNodeSendListenerDone(MldNodeContext *context,
   const Ipv6Addr *groupAddr);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void mldNodeSendCurrentStateReport(MldNodeContext *context,
   const Ipv6Addr *groupAddr);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void mldNodeSendStateChangeReport(MldNodeContext *context,
   const Ipv6Addr *groupAddr);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void mldNodeFlushReportRecords(MldNodeContext *context, NetBuffer *buffer,
   size_t offset, size_t *length);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void mldNodeProcessMessage(MldNodeContext *context,
   const Ipv6PseudoHeader *pseudoHeader, const MldMessage *message,
   size_t length);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void mldNodeProcessListenerQuery(MldNodeContext *context,
   const Ipv6PseudoHeader *pseudoHeader, const MldMessage *message,
   size_t length);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void mldNodeProcessListenerQueryV2(MldNodeContext *context,
   const Ipv6PseudoHeader *pseudoHeader, const MldListenerQueryV2 *message,
   size_t length);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \false;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void mldNodeProcessListenerReport(MldNodeContext *context,
   const Ipv6PseudoHeader *pseudoHeader, const MldMessage *message,
   size_t length);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \false;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void mldNodeMergeReports(MldNodeGroup *group,
   IpFilterMode newFilterMode, const Ipv6SrcAddrList *newFilter);

/*@
   requires \valid_read(context);
   requires \forall integer k; 0 <= k < IPV6_MULTICAST_FILTER_SIZE ==> \initialized(&context->groups[k].state);
   requires \forall integer k; 0 <= k < IPV6_MULTICAST_FILTER_SIZE && context->groups[k].state != MLD_NODE_GROUP_STATE_NON_LISTENER ==> \initialized(&context->groups[k].retransmitCount);
#if (IPV6_MAX_MULTICAST_SOURCES > 0)
   requires \forall integer k; 0 <= k < IPV6_MULTICAST_FILTER_SIZE && context->groups[k].state != MLD_NODE_GROUP_STATE_NON_LISTENER && context->groups[k].retransmitCount == 0 ==> \initialized(&context->groups[k].allow.numSources);
   requires \forall integer k; 0 <= k < IPV6_MULTICAST_FILTER_SIZE && context->groups[k].state != MLD_NODE_GROUP_STATE_NON_LISTENER && context->groups[k].retransmitCount == 0 && context->groups[k].allow.numSources == 0 ==> \initialized(&context->groups[k].block.numSources);
#endif
   terminates \true;
   exits \false;
#if (IPV6_MAX_MULTICAST_SOURCES > 0)
   assigns \result \from indirect: context, indirect: context->groups[0 .. IPV6_MULTICAST_FILTER_SIZE-1].state, indirect: context->groups[0 .. IPV6_MULTICAST_FILTER_SIZE-1].retransmitCount, indirect: context->groups[0 .. IPV6_MULTICAST_FILTER_SIZE-1].allow.numSources, indirect: context->groups[0 .. IPV6_MULTICAST_FILTER_SIZE-1].block.numSources;
   ensures \result == ((\exists integer k; 0 <= k < IPV6_MULTICAST_FILTER_SIZE && context->groups[k].state != MLD_NODE_GROUP_STATE_NON_LISTENER && (context->groups[k].retransmitCount > 0 || context->groups[k].allow.numSources > 0 || context->groups[k].block.numSources > 0)) ? TRUE : FALSE);
#else
   assigns \result \from indirect: context, indirect: context->groups[0 .. IPV6_MULTICAST_FILTER_SIZE-1].state, indirect: context->groups[0 .. IPV6_MULTICAST_FILTER_SIZE-1].retransmitCount;
   ensures \result == ((\exists integer k; 0 <= k < IPV6_MULTICAST_FILTER_SIZE && context->groups[k].state != MLD_NODE_GROUP_STATE_NON_LISTENER && context->groups[k].retransmitCount > 0) ? TRUE : FALSE);
#endif
*/
bool_t mldNodeGetRetransmitStatus(MldNodeContext *context);
/*@
   requires \valid_read(group);
   requires \initialized(&group->retransmitCount);
#if (IPV6_MAX_MULTICAST_SOURCES > 0)
   requires group->retransmitCount == 0 ==> \initialized(&group->allow.numSources);
   requires group->retransmitCount == 0 && group->allow.numSources == 0 ==>
      \initialized(&group->block.numSources);
#endif
   terminates \true;
   exits \false;
#if (IPV6_MAX_MULTICAST_SOURCES > 0)
   assigns \result \from indirect: group, indirect: group->retransmitCount,
      indirect: group->allow.numSources, indirect: group->block.numSources;
   ensures \result == (group->retransmitCount > 0 || group->allow.numSources > 0 ||
      group->block.numSources > 0 ? TRUE : FALSE);
#else
   assigns \result \from indirect: group, indirect: group->retransmitCount;
   ensures \result == (group->retransmitCount > 0 ? TRUE : FALSE);
#endif
*/
bool_t mldNodeGetGroupRetransmitStatus(MldNodeGroup *group);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \false;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void mldNodeDecGroupRetransmitCounters(MldNodeGroup *group);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
MldNodeGroup *mldNodeCreateGroup(MldNodeContext *context,
   const Ipv6Addr *groupAddr);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \false;
   assigns \nothing;
*/
MldNodeGroup *mldNodeFindGroup(MldNodeContext *context,
   const Ipv6Addr *groupAddr);

/*@
   requires \valid_read(group);
   requires \initialized(&group->state);
   requires group->state != MLD_NODE_GROUP_STATE_NON_LISTENER ==> \valid_read(multicastAddr);
   requires group->state != MLD_NODE_GROUP_STATE_NON_LISTENER ==> \initialized((char *)multicastAddr + (0 .. 15));
   requires group->state != MLD_NODE_GROUP_STATE_NON_LISTENER &&
      memcmp{Here,Here}((char *)multicastAddr,(char *)&IPV6_UNSPECIFIED_ADDR,16) != 0 ==>
      \initialized((char *)&group->addr + (0 .. 15));
   terminates \true;
   exits \false;
   ensures \result == FALSE || \result == TRUE;
   behavior inactive:
      assumes group->state == MLD_NODE_GROUP_STATE_NON_LISTENER;
      assigns \result \from indirect:group,indirect:group->state;
      ensures \result == FALSE;
   behavior wildcard:
      assumes group->state != MLD_NODE_GROUP_STATE_NON_LISTENER;
      assumes memcmp{Here,Here}((char *)multicastAddr,(char *)&IPV6_UNSPECIFIED_ADDR,16) == 0;
      assigns \result \from indirect:group,indirect:group->state,indirect:multicastAddr,
         indirect:((char *)multicastAddr)[0 .. 15],indirect:((char *)&IPV6_UNSPECIFIED_ADDR)[0 .. 15];
      ensures \result == TRUE;
   behavior compare:
      assumes group->state != MLD_NODE_GROUP_STATE_NON_LISTENER;
      assumes memcmp{Here,Here}((char *)multicastAddr,(char *)&IPV6_UNSPECIFIED_ADDR,16) != 0;
      assigns \result \from indirect:group,indirect:group->state,indirect:multicastAddr,
         indirect:((char *)multicastAddr)[0 .. 15],indirect:((char *)&group->addr)[0 .. 15],
         indirect:((char *)&IPV6_UNSPECIFIED_ADDR)[0 .. 15];
      ensures (\result == TRUE) <==>
         (memcmp{Here,Here}((char *)multicastAddr,(char *)&group->addr,16) == 0);
   complete behaviors;
   disjoint behaviors;
*/
bool_t mldNodeMatchGroup(MldNodeGroup *group, const Ipv6Addr *multicastAddr);
/*@
// The current proof profile leaves MLD_TRACE_LEVEL undefined (debug arguments are omitted).
// Explicit trace-level configurations remain unreviewed here; this guard also
// avoids dependence on whether debug.h was included before this declaration.
#if !defined(MLD_TRACE_LEVEL)
   requires \valid(group);
   terminates \true;
   exits \false;
   assigns group->state \from indirect: group;
   ensures group->state == MLD_NODE_GROUP_STATE_NON_LISTENER;
   ensures \initialized(&group->state);
#else
   terminates \false;
   exits \true;
   // Logging effects remain unresolved; no bounded assigns guarantee.
#endif
*/
void mldNodeDeleteGroup(MldNodeGroup *group);
/*@
#if !defined(MLD_TRACE_LEVEL)
   requires \valid(context);
   requires \forall integer k; 0 <= k < IPV6_MULTICAST_FILTER_SIZE ==> \initialized(&context->groups[k].state);
   requires \forall integer k; 0 <= k < IPV6_MULTICAST_FILTER_SIZE && context->groups[k].state != MLD_NODE_GROUP_STATE_NON_LISTENER ==> \initialized(&context->groups[k].retransmitCount);
#if (IPV6_MAX_MULTICAST_SOURCES > 0)
   requires \forall integer k; 0 <= k < IPV6_MULTICAST_FILTER_SIZE && context->groups[k].state != MLD_NODE_GROUP_STATE_NON_LISTENER && context->groups[k].retransmitCount == 0 ==> \initialized(&context->groups[k].allow.numSources);
   requires \forall integer k; 0 <= k < IPV6_MULTICAST_FILTER_SIZE && context->groups[k].state != MLD_NODE_GROUP_STATE_NON_LISTENER && context->groups[k].retransmitCount == 0 && context->groups[k].allow.numSources == 0 ==> \initialized(&context->groups[k].block.numSources);
#endif
#if (IPV6_MAX_MULTICAST_SOURCES > 0)
   requires \forall integer k; 0 <= k < IPV6_MULTICAST_FILTER_SIZE && context->groups[k].state != MLD_NODE_GROUP_STATE_NON_LISTENER && context->groups[k].retransmitCount == 0 && context->groups[k].allow.numSources == 0 && context->groups[k].block.numSources == 0 ==> \initialized(&context->groups[k].filterMode);
   requires \forall integer k; 0 <= k < IPV6_MULTICAST_FILTER_SIZE && context->groups[k].state != MLD_NODE_GROUP_STATE_NON_LISTENER && context->groups[k].retransmitCount == 0 && context->groups[k].allow.numSources == 0 && context->groups[k].block.numSources == 0 && context->groups[k].filterMode == IP_FILTER_MODE_INCLUDE ==> \initialized(&context->groups[k].filter.numSources);
#else
   requires \forall integer k; 0 <= k < IPV6_MULTICAST_FILTER_SIZE && context->groups[k].state != MLD_NODE_GROUP_STATE_NON_LISTENER && context->groups[k].retransmitCount == 0 ==> \initialized(&context->groups[k].filterMode);
   requires \forall integer k; 0 <= k < IPV6_MULTICAST_FILTER_SIZE && context->groups[k].state != MLD_NODE_GROUP_STATE_NON_LISTENER && context->groups[k].retransmitCount == 0 && context->groups[k].filterMode == IP_FILTER_MODE_INCLUDE ==> \initialized(&context->groups[k].filter.numSources);
#endif
   terminates \true;
   exits \false;
#if (IPV6_MAX_MULTICAST_SOURCES > 0)
   assigns context->groups[0 .. IPV6_MULTICAST_FILTER_SIZE-1].state \from context->groups[0 .. IPV6_MULTICAST_FILTER_SIZE-1].state, indirect: context, indirect: context->groups[0 .. IPV6_MULTICAST_FILTER_SIZE-1].state, indirect: context->groups[0 .. IPV6_MULTICAST_FILTER_SIZE-1].retransmitCount, indirect: context->groups[0 .. IPV6_MULTICAST_FILTER_SIZE-1].filterMode, indirect: context->groups[0 .. IPV6_MULTICAST_FILTER_SIZE-1].filter.numSources, indirect: context->groups[0 .. IPV6_MULTICAST_FILTER_SIZE-1].allow.numSources, indirect: context->groups[0 .. IPV6_MULTICAST_FILTER_SIZE-1].block.numSources;
   ensures \forall integer k; 0 <= k < IPV6_MULTICAST_FILTER_SIZE ==> context->groups[k].state == (\at(context->groups[k].state != MLD_NODE_GROUP_STATE_NON_LISTENER && context->groups[k].retransmitCount == 0 && context->groups[k].allow.numSources == 0 && context->groups[k].block.numSources == 0 && context->groups[k].filterMode == IP_FILTER_MODE_INCLUDE && context->groups[k].filter.numSources == 0,Pre) ? MLD_NODE_GROUP_STATE_NON_LISTENER : \old(context->groups[k].state));
#else
   assigns context->groups[0 .. IPV6_MULTICAST_FILTER_SIZE-1].state \from context->groups[0 .. IPV6_MULTICAST_FILTER_SIZE-1].state, indirect: context, indirect: context->groups[0 .. IPV6_MULTICAST_FILTER_SIZE-1].state, indirect: context->groups[0 .. IPV6_MULTICAST_FILTER_SIZE-1].retransmitCount, indirect: context->groups[0 .. IPV6_MULTICAST_FILTER_SIZE-1].filterMode, indirect: context->groups[0 .. IPV6_MULTICAST_FILTER_SIZE-1].filter.numSources;
   ensures \forall integer k; 0 <= k < IPV6_MULTICAST_FILTER_SIZE ==> context->groups[k].state == (\at(context->groups[k].state != MLD_NODE_GROUP_STATE_NON_LISTENER && context->groups[k].retransmitCount == 0 && context->groups[k].filterMode == IP_FILTER_MODE_INCLUDE && context->groups[k].filter.numSources == 0,Pre) ? MLD_NODE_GROUP_STATE_NON_LISTENER : \old(context->groups[k].state));
#endif
   ensures \forall integer k; 0 <= k < IPV6_MULTICAST_FILTER_SIZE ==> \initialized(&context->groups[k].state);
#else
   terminates \false;
   exits \true;
   // Explicit logging configurations remain unreviewed.
#endif
*/
void mldNodeFlushUnusedGroups(MldNodeContext *context);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \false;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t mldNodeAddSrcAddr(MldNodeSrcAddrList *list, const Ipv6Addr *srcAddr);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \false;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void mldNodeRemoveSrcAddr(MldNodeSrcAddrList *list, const Ipv6Addr *srcAddr);

/*@
#if (IPV6_MAX_MULTICAST_SOURCES > 0)
   requires \valid_read(list);
   requires \initialized(&list->numSources);
   requires list->numSources <= IPV6_MAX_MULTICAST_SOURCES;
   requires \forall integer k; 0 <= k < list->numSources ==>
      \initialized(list->sources[k].addr.b + (0 .. 15));
   requires list->numSources > 0 ==> \valid_read(srcAddr);
   requires list->numSources > 0 ==> \initialized(srcAddr->b + (0 .. 15));
   terminates \true;
   exits \false;
   behavior empty:
      assumes list->numSources == 0;
      assigns \result \from indirect: list, indirect: list->numSources;
      ensures \result == -1;
   behavior scan:
      assumes list->numSources > 0;
      assigns \result \from list->numSources, list->sources[0 .. list->numSources-1].addr,
         *srcAddr, indirect: list, indirect: list->numSources, indirect: srcAddr,
         indirect: list->sources[0 .. list->numSources-1].addr, indirect: *srcAddr;
      ensures -1 <= \result < list->numSources;
      ensures \result == -1 <==>
         (\forall integer k; 0 <= k < list->numSources ==>
            (memcmp{Here,Here}((char *)&list->sources[k].addr, (char *)srcAddr, 16) != 0));
      ensures \result >= 0 ==>
         (\forall integer t; 0 <= t < 16 ==> ((char *)&list->sources[\result].addr)[t] == ((char *)srcAddr)[t]) &&
         (\forall integer k; 0 <= k < \result ==>
            (memcmp{Here,Here}((char *)&list->sources[k].addr, (char *)srcAddr, 16) != 0));
   complete behaviors;
   disjoint behaviors;
#else
   terminates \true;
   exits \false;
   assigns \nothing;
   ensures \result == -1;
#endif
*/
int_t mldNodeFindSrcAddr(const MldNodeSrcAddrList *list,
   const Ipv6Addr *srcAddr);

//C++ guard
#ifdef __cplusplus
}
#endif

#endif
