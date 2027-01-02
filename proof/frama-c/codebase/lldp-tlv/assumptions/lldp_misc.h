/**
 * @file lldp_misc.h
 * @brief Helper functions for LLDP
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

#ifndef _LLDP_MISC_H
#define _LLDP_MISC_H

//Dependencies
#include "core/net.h"
#include "lldp/lldp.h"

/*@
   predicate proofLldpChassisEqual{L}(LldpMsapId *a,LldpMsapId *b) =
      a->chassisIdLen == b->chassisIdLen &&
      memcmp{L,L}((char *)a->chassisId,(char *)b->chassisId,a->chassisIdLen) == 0;
*/

//C++ guard
#ifdef __cplusplus
extern "C" {
#endif

//LLDP multicast address (refer to IEEE Std 802.1AB-2005, section 8.1)
extern const MacAddr LLDP_MULTICAST_ADDR;

//LLDP agent related functions
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void lldpTick(LldpAgentContext *context);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void lldpProcessFrame(LldpAgentContext *context);

/*@
   //ASSUMED: body outside the reserved files
   requires \valid(port) && \initialized(&port->context) && \valid(port->context) && \separated(port,port->context);
   requires \initialized(&(*lldpdu).length) && (*lldpdu).length<=sizeof((*lldpdu).data) && \initialized((*lldpdu).data+(0..(*lldpdu).length-1));
   requires \initialized(&port->statsTLVsUnrecognizedTotal) && \initialized(&port->statsTLVsDiscardedTotal) && \initialized(&port->statsFramesInErrorsTotal) && \initialized(&port->statsFramesDiscardedTotal);
   terminates \true;
   exits \false;
   assigns lldpdu->pos, port->context->rxTTL, port->context->badFrame, port->statsTLVsUnrecognizedTotal, port->statsTLVsDiscardedTotal, port->statsFramesInErrorsTotal, port->statsFramesDiscardedTotal \from *lldpdu, *port;
   assigns \result \from *lldpdu;
   ensures \initialized(&port->context->rxTTL);
   ensures \initialized(&port->statsTLVsUnrecognizedTotal) && \initialized(&port->statsTLVsDiscardedTotal) && \initialized(&port->statsFramesInErrorsTotal) && \initialized(&port->statsFramesDiscardedTotal);
*/
error_t lldpCheckDataUnit(LldpPortEntry *port, LldpDataUnit *lldpdu);

/*@
   requires \valid_read(context);
   requires \initialized(&context->numNeighbors);
   requires context->numNeighbors > 0 ==> \initialized(&context->neighbors);
   requires context->numNeighbors > 0 ==>
      \valid_read(context->neighbors + (0 .. context->numNeighbors-1));
   requires \forall integer k; 0 <= k < context->numNeighbors ==>
      \initialized(&context->neighbors[k].rxInfo.length);
   terminates \true;
   exits \false;
   //summary of the two behaviors
   assigns \result \from context->neighbors, indirect:context->numNeighbors, indirect:context->neighbors[0..context->numNeighbors-1].rxInfo.length;
   behavior empty:
      assumes context->numNeighbors == 0;
      assigns \result \from indirect: context, indirect: context->numNeighbors;
      ensures \result == \null;
   behavior scan:
      assumes context->numNeighbors > 0;
      assigns \result \from context->neighbors, context->numNeighbors,
         context->neighbors[0 .. context->numNeighbors-1].rxInfo.length,
         indirect: context, indirect: context->neighbors,
         indirect: context->numNeighbors,
         indirect: context->neighbors[0 .. context->numNeighbors-1].rxInfo.length;
      ensures \result == \null <==>
         (\forall integer k; 0 <= k < context->numNeighbors ==>
            context->neighbors[k].rxInfo.length != 0);
      ensures \result != \null ==> \valid_read(\result);
      ensures \result != \null ==> \initialized(&\result->rxInfo.length);
      ensures \result != \null ==> (\exists integer k;
         0 <= k < context->numNeighbors && \result == &context->neighbors[k] &&
         context->neighbors[k].rxInfo.length == 0 &&
         (\forall integer j; 0 <= j < k ==> context->neighbors[j].rxInfo.length != 0));
   complete behaviors;
   disjoint behaviors;
*/
LldpNeighborEntry *lldpCreateNeighborEntry(LldpAgentContext *context);

/*@
   //ASSUMED: body outside the reserved files
   requires \valid_read(context) && \initialized(&context->numNeighbors);
   requires \initialized(&(*lldpdu).length) && (*lldpdu).length<=sizeof((*lldpdu).data) && \initialized((*lldpdu).data+(0..(*lldpdu).length-1));
   requires context->numNeighbors>0 ==> \initialized(&context->neighbors) && (\forall integer k; 0<=k<context->numNeighbors ==> \valid(context->neighbors+k));
   requires \forall integer k; 0<=k<context->numNeighbors ==> \initialized(&context->neighbors[k].rxInfo.length);
   requires \forall integer k; 0<=k<context->numNeighbors ==> context->neighbors[k].rxInfo.length<=sizeof(context->neighbors[k].rxInfo.data) && (\forall integer j; 0<=j<context->neighbors[k].rxInfo.length ==> \initialized(context->neighbors[k].rxInfo.data+j));
   terminates \true;
   exits \false;
   assigns lldpdu->pos, context->neighbors[0..context->numNeighbors-1].rxInfo.pos;
   assigns \result \from context->neighbors, indirect:context->numNeighbors, indirect:*lldpdu, indirect:context->neighbors[0..context->numNeighbors-1].rxInfo;
   ensures found: \result==\null || (\exists integer k; 0<=k<context->numNeighbors && \result==context->neighbors+k);
   ensures lengths_kept: \forall integer k; 0<=k<context->numNeighbors ==> \initialized(&context->neighbors[k].rxInfo.length);
*/
LldpNeighborEntry *lldpFindNeighborEntry(LldpAgentContext *context,
   LldpDataUnit *lldpdu);

/*@
   requires \valid(entry);
   terminates \true;
   exits \false;
   assigns entry->rxInfoTTL, entry->rxInfo.length, entry->portIndex
      \from indirect: entry;
   ensures \initialized(&entry->rxInfoTTL);
   ensures \initialized(&entry->rxInfo.length);
   ensures \initialized(&entry->portIndex);
   ensures entry->rxInfoTTL == 0;
   ensures entry->rxInfo.length == 0;
   ensures entry->portIndex == 0;
*/
void lldpDeleteNeighborEntry(LldpNeighborEntry *entry);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
bool_t lldpGetLinkState(LldpAgentContext *context, uint_t portIndex);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t lldpAcceptMulticastAddr(LldpAgentContext *context);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t lldpDropMulticastAddr(LldpAgentContext *context);

/*@
   requires \valid(port);
   requires \initialized(&port->context);
   requires \valid_read(port->context);
   requires \initialized(&port->context->numPorts);
   requires \initialized(&port->context->interface);
   requires \valid_read(port->context->interface);
   requires \initialized(port->context->interface->macAddr.b + (0 .. 5));
   requires port->context->numPorts > 1 ==> \initialized(&port->portIndex);
   requires port->context->numPorts <= 1 ==>
      (&port->macAddr == &port->context->interface->macAddr ||
       \separated(&port->macAddr, &port->context->interface->macAddr));
   terminates \true;
   exits \false;
   ensures \initialized(port->macAddr.b + (0 .. 5));
   ensures \old(port->context->numPorts) <= 1 ==>
      (\forall integer k; 0 <= k < 6 ==> port->macAddr.b[k] == \old(port->context->interface->macAddr.b[k]));
   ensures \old(port->context->numPorts) > 1 ==>
      port->macAddr.b[5] == (\old(port->context->interface->macAddr.b[5]) + \old(port->portIndex)) % 256;
   behavior single:
      assumes port->context->numPorts <= 1;
      assigns port->macAddr \from port->context->interface->macAddr.b[0 .. 5],
         indirect:port, indirect:port->context, indirect:port->context->interface,
         indirect:port->context->numPorts;
   behavior multiple:
      assumes port->context->numPorts > 1;
      assigns port->macAddr \from port->context->interface->macAddr.b[0 .. 5], port->portIndex,
         indirect:port, indirect:port->context, indirect:port->context->interface,
         indirect:port->context->numPorts,
         indirect:port->context->interface->macAddr.b[0 .. 5], indirect:port->portIndex;
   complete behaviors;
   disjoint behaviors;
*/
void lldpGeneratePortAddr(LldpPortEntry *port);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \false;
   assigns ((char *)lldpdu)[..], ((char *)msapId)[..];
*/
error_t lldpGetMsapId(LldpDataUnit *lldpdu, LldpMsapId *msapId);
/*@
   requires \valid_read(msapId1);
   requires \initialized(&msapId1->chassisIdLen);
   requires \valid_read(msapId2);
   requires \initialized(&msapId2->chassisIdLen);
   requires (msapId1->chassisIdLen == msapId2->chassisIdLen) ==> \initialized(&msapId1->chassisId);
   requires (msapId1->chassisIdLen == msapId2->chassisIdLen) ==> msapId1->chassisId != \null;
   requires (msapId1->chassisIdLen == msapId2->chassisIdLen) ==> valid_read_or_empty((void *)msapId1->chassisId,msapId1->chassisIdLen);
   requires (msapId1->chassisIdLen == msapId2->chassisIdLen) ==> \initialized(((char *)msapId1->chassisId)+(0 .. msapId1->chassisIdLen-1));
   requires (msapId1->chassisIdLen == msapId2->chassisIdLen) ==> \initialized(&msapId2->chassisId);
   requires (msapId1->chassisIdLen == msapId2->chassisIdLen) ==> msapId2->chassisId != \null;
   requires (msapId1->chassisIdLen == msapId2->chassisIdLen) ==> valid_read_or_empty((void *)msapId2->chassisId,msapId2->chassisIdLen);
   requires (msapId1->chassisIdLen == msapId2->chassisIdLen) ==> \initialized(((char *)msapId2->chassisId)+(0 .. msapId2->chassisIdLen-1));
   requires (proofLldpChassisEqual(msapId1,msapId2) && msapId1->portIdLen == msapId2->portIdLen) ==> \initialized(&msapId1->portId);
   requires (proofLldpChassisEqual(msapId1,msapId2) && msapId1->portIdLen == msapId2->portIdLen) ==> msapId1->portId != \null;
   requires (proofLldpChassisEqual(msapId1,msapId2) && msapId1->portIdLen == msapId2->portIdLen) ==> valid_read_or_empty((void *)msapId1->portId,msapId1->portIdLen);
   requires (proofLldpChassisEqual(msapId1,msapId2) && msapId1->portIdLen == msapId2->portIdLen) ==> \initialized(((char *)msapId1->portId)+(0 .. msapId1->portIdLen-1));
   requires (proofLldpChassisEqual(msapId1,msapId2) && msapId1->portIdLen == msapId2->portIdLen) ==> \initialized(&msapId2->portId);
   requires (proofLldpChassisEqual(msapId1,msapId2) && msapId1->portIdLen == msapId2->portIdLen) ==> msapId2->portId != \null;
   requires (proofLldpChassisEqual(msapId1,msapId2) && msapId1->portIdLen == msapId2->portIdLen) ==> valid_read_or_empty((void *)msapId2->portId,msapId2->portIdLen);
   requires (proofLldpChassisEqual(msapId1,msapId2) && msapId1->portIdLen == msapId2->portIdLen) ==> \initialized(((char *)msapId2->portId)+(0 .. msapId2->portIdLen-1));
   requires proofLldpChassisEqual(msapId1,msapId2) ==> \initialized(&msapId1->portIdLen);
   requires proofLldpChassisEqual(msapId1,msapId2) ==> \initialized(&msapId2->portIdLen);
   terminates \true;
   exits \false;
   ensures \result == FALSE || \result == TRUE;
   behavior chassis_length:
      assumes !(msapId1->chassisIdLen == msapId2->chassisIdLen);
      assigns \result \from indirect:msapId1,indirect:msapId2,indirect:msapId1->chassisIdLen,indirect:msapId2->chassisIdLen;
      ensures \result == FALSE;
   behavior chassis_bytes:
      assumes msapId1->chassisIdLen == msapId2->chassisIdLen && !proofLldpChassisEqual(msapId1,msapId2);
      assigns \result \from indirect:msapId1,indirect:msapId2,indirect:msapId1->chassisIdLen,indirect:msapId2->chassisIdLen,indirect:msapId1->chassisId,indirect:msapId2->chassisId,indirect:msapId1->chassisId[0 .. msapId1->chassisIdLen-1],indirect:msapId2->chassisId[0 .. msapId2->chassisIdLen-1];
      ensures \result == FALSE;
   behavior port_length:
      assumes proofLldpChassisEqual(msapId1,msapId2) && !(msapId1->portIdLen == msapId2->portIdLen);
      assigns \result \from indirect:msapId1,indirect:msapId2,indirect:msapId1->chassisIdLen,indirect:msapId2->chassisIdLen,indirect:msapId1->chassisId,indirect:msapId2->chassisId,indirect:msapId1->chassisId[0 .. msapId1->chassisIdLen-1],indirect:msapId2->chassisId[0 .. msapId2->chassisIdLen-1],indirect:msapId1->portIdLen,indirect:msapId2->portIdLen;
      ensures \result == FALSE;
   behavior port_bytes:
      assumes proofLldpChassisEqual(msapId1,msapId2) && msapId1->portIdLen == msapId2->portIdLen;
      assigns \result \from indirect:msapId1,indirect:msapId2,indirect:msapId1->chassisIdLen,indirect:msapId2->chassisIdLen,indirect:msapId1->chassisId,indirect:msapId2->chassisId,indirect:msapId1->chassisId[0 .. msapId1->chassisIdLen-1],indirect:msapId2->chassisId[0 .. msapId2->chassisIdLen-1],indirect:msapId1->portIdLen,indirect:msapId2->portIdLen,indirect:msapId1->portId,indirect:msapId2->portId,indirect:msapId1->portId[0 .. msapId1->portIdLen-1],indirect:msapId2->portId[0 .. msapId2->portIdLen-1];
      ensures \result == (memcmp{Here,Here}((char *)msapId1->portId,(char *)msapId2->portId,msapId1->portIdLen)==0 ? TRUE : FALSE);
   complete behaviors;
   disjoint behaviors;
*/
bool_t lldpCompareMsapId(const LldpMsapId *msapId1, const LldpMsapId *msapId2);

/*@
#if (LLDP_TX_MODE_SUPPORT == ENABLED)
   requires \valid_read(context);
   requires \initialized(&context->numPorts);
   requires context->numPorts > 0 ==> \initialized(&context->ports);
   requires context->numPorts > 0 ==>
      \valid(context->ports + (0 .. context->numPorts-1));
   requires context->numPorts > 0 ==>
      \separated(&context->numPorts, &context->ports,
         context->ports + (0 .. context->numPorts-1));
   terminates \true;
   exits \false;
   //default frame, implied by the two complete behaviors
   assigns context->ports[0 .. context->numPorts-1].somethingChangedLocal;
   behavior empty:
      assumes context->numPorts == 0;
      assigns \nothing;
   behavior update:
      assumes context->numPorts > 0;
      assigns context->ports[0 .. context->numPorts-1].somethingChangedLocal
         \from indirect: context, indirect: context->ports, indirect: context->numPorts;
      ensures \forall integer k; 0 <= k < context->numPorts ==>
         context->ports[k].somethingChangedLocal == TRUE;
      ensures \forall integer k; 0 <= k < context->numPorts ==>
         \initialized(&context->ports[k].somethingChangedLocal);
   complete behaviors;
   disjoint behaviors;
#else
   terminates \true;
   exits \false;
   assigns \nothing;
#endif
*/
void lldpSomethingChangedLocal(LldpAgentContext *context);
/*@
   requires \valid(x);
   requires \initialized(x);
   terminates \true;
   exits \false;
   assigns *x \from *x, indirect: *x, indirect: x;
   ensures \initialized(x);
   ensures *x == (\old(*x) > 0 ? \old(*x) - 1 : 0);
*/
void lldpDecrementTimer(uint_t *x);

//C++ guard
#ifdef __cplusplus
}
#endif

#endif
