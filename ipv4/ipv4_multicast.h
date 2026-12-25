/**
 * @file ipv4_multicast.h
 * @brief IPv4 multicast filtering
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

#ifndef _IPV4_MULTICAST_H
#define _IPV4_MULTICAST_H

//Dependencies
#include "core/net.h"
#include "ipv4/ipv4.h"

//C++ guard
#ifdef __cplusplus
extern "C" {
#endif

//IPv4 multicast related functions
error_t ipv4MulticastFilter(NetInterface *interface, Ipv4Addr destAddr,
   Ipv4Addr srcAddr);

error_t ipv4JoinMulticastGroup(NetInterface *interface, Ipv4Addr groupAddr);
error_t ipv4LeaveMulticastGroup(NetInterface *interface, Ipv4Addr groupAddr);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void ipv4UpdateMulticastFilter(NetInterface *interface, Ipv4Addr groupAddr);

void ipv4DeriveInterfaceState(Ipv4FilterEntry *entry,
   SocketMulticastGroup *group);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t ipv4AcceptMulticastAddr(NetInterface *interface, Ipv4Addr groupAddr);
/* Full field-level contract: see definition and proof contract interfaces. */
void ipv4DropMulticastAddr(NetInterface *interface, Ipv4Addr groupAddr);

/*@
   requires macAddr != \null && ipv4IsMulticastAddr(ipAddr) ==> \valid(macAddr);
   terminates \true;
   exits \false;
   behavior null_output:
      assumes macAddr == \null;
      assigns \result \from indirect: macAddr;
      ensures \result == ERROR_INVALID_PARAMETER;
   behavior invalid_address:
      assumes macAddr != \null && !ipv4IsMulticastAddr(ipAddr);
      assigns \result \from indirect: macAddr, indirect: ipAddr;
      ensures \result == ERROR_INVALID_ADDRESS;
   behavior mapped:
      assumes macAddr != \null && ipv4IsMulticastAddr(ipAddr);
      assigns \result \from indirect: macAddr, indirect: ipAddr;
      assigns macAddr->b[0 .. 5] \from ipAddr, indirect: macAddr, indirect: ipAddr;
      ensures \result == NO_ERROR;
      ensures \initialized(macAddr->b + (0 .. 5));
      ensures macAddr->b[0] == 1 && macAddr->b[1] == 0 && macAddr->b[2] == 0x5E;
#ifdef _CPU_BIG_ENDIAN
      ensures macAddr->b[3] == ((ipAddr >> 16) & 0x7F);
      ensures macAddr->b[4] == ((ipAddr >> 8) & 0xFF);
      ensures macAddr->b[5] == (ipAddr & 0xFF);
#else
      ensures macAddr->b[3] == ((ipAddr >> 8) & 0x7F);
      ensures macAddr->b[4] == ((ipAddr >> 16) & 0xFF);
      ensures macAddr->b[5] == ((ipAddr >> 24) & 0xFF);
#endif
   complete behaviors;
   disjoint behaviors;
*/
error_t ipv4MapMulticastAddrToMac(Ipv4Addr ipAddr, MacAddr *macAddr);

/*@
   requires \valid(interface);
   requires \forall integer k; 0 <= k < IPV4_MULTICAST_FILTER_SIZE ==> \initialized(&interface->ipv4Context.multicastFilter[k].addr);
   terminates \true;
   exits \false;
   behavior full:
      assumes \forall integer k; 0 <= k < IPV4_MULTICAST_FILTER_SIZE ==> interface->ipv4Context.multicastFilter[k].addr != IPV4_UNSPECIFIED_ADDR;
      assigns \result \from interface, interface->ipv4Context.multicastFilter[0 .. IPV4_MULTICAST_FILTER_SIZE-1].addr,
         indirect: interface, indirect: interface->ipv4Context.multicastFilter[0 .. IPV4_MULTICAST_FILTER_SIZE-1].addr;
      ensures \result == \null;
   behavior available:
      assumes \exists integer k; 0 <= k < IPV4_MULTICAST_FILTER_SIZE && interface->ipv4Context.multicastFilter[k].addr == IPV4_UNSPECIFIED_ADDR;
      assigns \result \from interface, interface->ipv4Context.multicastFilter[0 .. IPV4_MULTICAST_FILTER_SIZE-1].addr,
         indirect: interface, indirect: interface->ipv4Context.multicastFilter[0 .. IPV4_MULTICAST_FILTER_SIZE-1].addr;
      assigns interface->ipv4Context.multicastFilter[0 .. IPV4_MULTICAST_FILTER_SIZE-1].addr \from interface->ipv4Context.multicastFilter[0 .. IPV4_MULTICAST_FILTER_SIZE-1].addr, multicastAddr, indirect: interface, indirect: interface->ipv4Context.multicastFilter[0 .. IPV4_MULTICAST_FILTER_SIZE-1].addr;
      assigns interface->ipv4Context.multicastFilter[0 .. IPV4_MULTICAST_FILTER_SIZE-1].anySourceRefCount \from interface->ipv4Context.multicastFilter[0 .. IPV4_MULTICAST_FILTER_SIZE-1].anySourceRefCount, indirect: interface, indirect: interface->ipv4Context.multicastFilter[0 .. IPV4_MULTICAST_FILTER_SIZE-1].addr;
      assigns interface->ipv4Context.multicastFilter[0 .. IPV4_MULTICAST_FILTER_SIZE-1].macFilterConfigured \from interface->ipv4Context.multicastFilter[0 .. IPV4_MULTICAST_FILTER_SIZE-1].macFilterConfigured, indirect: interface, indirect: interface->ipv4Context.multicastFilter[0 .. IPV4_MULTICAST_FILTER_SIZE-1].addr;
      assigns interface->ipv4Context.multicastFilter[0 .. IPV4_MULTICAST_FILTER_SIZE-1].srcFilterMode \from interface->ipv4Context.multicastFilter[0 .. IPV4_MULTICAST_FILTER_SIZE-1].srcFilterMode, indirect: interface, indirect: interface->ipv4Context.multicastFilter[0 .. IPV4_MULTICAST_FILTER_SIZE-1].addr;
      assigns interface->ipv4Context.multicastFilter[0 .. IPV4_MULTICAST_FILTER_SIZE-1].srcFilter.numSources \from interface->ipv4Context.multicastFilter[0 .. IPV4_MULTICAST_FILTER_SIZE-1].srcFilter.numSources, indirect: interface, indirect: interface->ipv4Context.multicastFilter[0 .. IPV4_MULTICAST_FILTER_SIZE-1].addr;
      ensures \result != \null && \valid(\result);
      ensures \exists integer k; 0 <= k < IPV4_MULTICAST_FILTER_SIZE && \result == &interface->ipv4Context.multicastFilter[k] &&
         \old(interface->ipv4Context.multicastFilter[k].addr) == IPV4_UNSPECIFIED_ADDR &&
         (\forall integer j; 0 <= j < k ==> \old(interface->ipv4Context.multicastFilter[j].addr) != IPV4_UNSPECIFIED_ADDR);
      ensures \forall integer k; 0 <= k < IPV4_MULTICAST_FILTER_SIZE && \result != &interface->ipv4Context.multicastFilter[k] ==>
         interface->ipv4Context.multicastFilter[k].addr == \old(interface->ipv4Context.multicastFilter[k].addr);
      ensures \result->addr == multicastAddr;
      ensures \initialized(&\result->addr);
      ensures \result->anySourceRefCount == 0;
      ensures \initialized(&\result->anySourceRefCount);
      ensures \result->macFilterConfigured == FALSE;
      ensures \initialized(&\result->macFilterConfigured);
      ensures \result->srcFilterMode == IP_FILTER_MODE_INCLUDE;
      ensures \initialized(&\result->srcFilterMode);
      ensures \result->srcFilter.numSources == 0;
      ensures \initialized(&\result->srcFilter.numSources);
   complete behaviors;
   disjoint behaviors;
*/
Ipv4FilterEntry *ipv4CreateMulticastFilterEntry(NetInterface *interface,
   Ipv4Addr multicastAddr);

/*@
   requires \valid_read(interface);
   requires \forall integer k; 0 <= k < IPV4_MULTICAST_FILTER_SIZE ==>
      \initialized(&interface->ipv4Context.multicastFilter[k].addr);
   terminates \true;
   exits \false;
   assigns \result \from interface, multicastAddr,
      interface->ipv4Context.multicastFilter[0 .. IPV4_MULTICAST_FILTER_SIZE-1].addr,
      indirect: interface, indirect: multicastAddr,
      indirect: interface->ipv4Context.multicastFilter[0 .. IPV4_MULTICAST_FILTER_SIZE-1].addr;
   ensures \result == \null <==>
      (\forall integer k; 0 <= k < IPV4_MULTICAST_FILTER_SIZE ==>
         interface->ipv4Context.multicastFilter[k].addr != multicastAddr);
   ensures \result != \null ==> \valid_read(\result);
   ensures \result != \null ==> \initialized(&\result->addr);
   ensures \result != \null ==> (\exists integer k; 0 <= k < IPV4_MULTICAST_FILTER_SIZE &&
      \result == &interface->ipv4Context.multicastFilter[k] &&
      interface->ipv4Context.multicastFilter[k].addr == multicastAddr &&
      (\forall integer j; 0 <= j < k ==> interface->ipv4Context.multicastFilter[j].addr != multicastAddr));
*/
Ipv4FilterEntry *ipv4FindMulticastFilterEntry(NetInterface *interface,
   Ipv4Addr multicastAddr);

/*@
   requires \valid(entry);
   terminates \true;
   exits \false;
   assigns entry->addr \from indirect: entry;
   ensures entry->addr == IPV4_UNSPECIFIED_ADDR;
   ensures \initialized(&entry->addr);
*/
void ipv4DeleteMulticastFilterEntry(Ipv4FilterEntry *entry);

/*@
#if (IPV4_MAX_MULTICAST_SOURCES > 0)
   requires \valid(list);
   requires \initialized(&list->numSources);
   requires list->numSources <= IPV4_MAX_MULTICAST_SOURCES;
   requires \forall integer k; 0 <= k < list->numSources ==> \initialized(&list->sources[k]);
   terminates \true;
   exits \false;
   behavior duplicate:
      assumes \exists integer k; 0 <= k < list->numSources && list->sources[k] == srcAddr;
      assigns \result \from indirect: list, indirect: list->numSources,
         indirect: list->sources[0 .. list->numSources-1], indirect: srcAddr;
      ensures \result == NO_ERROR;
   behavior full:
      assumes \forall integer k; 0 <= k < list->numSources ==> list->sources[k] != srcAddr;
      assumes list->numSources == IPV4_MAX_MULTICAST_SOURCES;
      assigns \result \from indirect: list, indirect: list->numSources,
         indirect: list->sources[0 .. list->numSources-1], indirect: srcAddr;
      ensures \result == ERROR_OUT_OF_RESOURCES;
   behavior append:
      assumes \forall integer k; 0 <= k < list->numSources ==> list->sources[k] != srcAddr;
      assumes list->numSources < IPV4_MAX_MULTICAST_SOURCES;
      assigns list->numSources \from list->numSources, indirect: list, indirect: list->numSources,
         indirect: list->sources[0 .. list->numSources-1], indirect: srcAddr;
      assigns list->sources[list->numSources] \from srcAddr, indirect: list, indirect: list->numSources,
         indirect: list->sources[0 .. list->numSources-1], indirect: srcAddr;
      assigns \result \from indirect: list, indirect: list->numSources,
         indirect: list->sources[0 .. list->numSources-1], indirect: srcAddr;
      ensures \result == NO_ERROR;
      ensures list->numSources == \old(list->numSources)+1;
      ensures list->sources[\old(list->numSources)] == srcAddr;
      ensures \initialized(&list->sources[\old(list->numSources)]);
      ensures \forall integer k; 0 <= k < \old(list->numSources) ==>
         list->sources[k] == \old(list->sources[k]);
   complete behaviors;
   disjoint behaviors;
#else
   terminates \true;
   exits \false;
   assigns \nothing;
   ensures \result == ERROR_NOT_IMPLEMENTED;
#endif
*/
error_t ipv4AddSrcAddr(Ipv4SrcAddrList *list, Ipv4Addr srcAddr);
/*@
#if (IPV4_MAX_MULTICAST_SOURCES > 0)
   requires \valid(list);
   requires \initialized(&list->numSources);
   requires list->numSources <= IPV4_MAX_MULTICAST_SOURCES;
   requires \forall integer k; 0 <= k < list->numSources ==> \initialized(&list->sources[k]);
   terminates \true;
   exits \false;
   behavior absent:
      assumes \forall integer k; 0 <= k < list->numSources ==> list->sources[k] != srcAddr;
      assigns \nothing;
   behavior remove:
      assumes \exists integer k; 0 <= k < list->numSources && list->sources[k] == srcAddr;
      assigns list->numSources \from list->numSources, indirect: list, indirect: list->numSources,
         indirect: list->sources[0 .. list->numSources-1], indirect: srcAddr;
      assigns list->sources[0 .. list->numSources-1] \from list->sources[0 .. list->numSources-1],
         indirect: list, indirect: list->numSources, indirect: list->sources[0 .. list->numSources-1], indirect: srcAddr;
      ensures list->numSources == \old(list->numSources)-1;
      ensures \forall integer k; 0 <= k < list->numSources ==> \initialized(&list->sources[k]);
      ensures \exists integer p; 0 <= p < \old(list->numSources) &&
         \old(list->sources[p]) == srcAddr &&
         (\forall integer k; 0 <= k < p ==> \old(list->sources[k]) != srcAddr && list->sources[k] == \old(list->sources[k])) &&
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
void ipv4RemoveSrcAddr(Ipv4SrcAddrList *list, Ipv4Addr srcAddr);
/*@
#if (IPV4_MAX_MULTICAST_SOURCES > 0)
   requires \valid_read(list);
   requires \initialized(&list->numSources);
   requires list->numSources <= IPV4_MAX_MULTICAST_SOURCES;
   requires \forall integer k; 0 <= k < list->numSources ==> \initialized(&list->sources[k]);
   terminates \true;
   exits \false;
   assigns \result \from list->numSources, list->sources[0 .. list->numSources-1], srcAddr,
      indirect: list, indirect: list->numSources,
      indirect: list->sources[0 .. list->numSources-1], indirect: srcAddr;
   ensures -1 <= \result < list->numSources;
   ensures \result == -1 <==>
      (\forall integer k; 0 <= k < list->numSources ==> list->sources[k] != srcAddr);
   ensures \result >= 0 ==> list->sources[\result] == srcAddr &&
      (\forall integer k; 0 <= k < \result ==> list->sources[k] != srcAddr);
#else
   terminates \true;
   exits \false;
   assigns \nothing;
   ensures \result == -1;
#endif
*/
int_t ipv4FindSrcAddr(const Ipv4SrcAddrList *list, Ipv4Addr srcAddr);

/*@
#if (IPV4_MAX_MULTICAST_SOURCES > 0)
   requires \valid_read(list1);
   requires \valid_read(list2);
   requires \initialized(&list1->numSources);
   requires \initialized(&list2->numSources);
   requires list1->numSources == list2->numSources ==> list1->numSources <= IPV4_MAX_MULTICAST_SOURCES;
   requires list1->numSources == list2->numSources ==>
      (\forall integer k; 0 <= k < list1->numSources ==> \initialized(&list1->sources[k]));
   requires list1->numSources == list2->numSources ==>
      (\forall integer k; 0 <= k < list2->numSources ==> \initialized(&list2->sources[k]));
   terminates \true;
   exits \false;
   behavior different_count:
      assumes list1->numSources != list2->numSources;
      assigns \result \from indirect: list1, indirect: list2, indirect: list1->numSources, indirect: list2->numSources;
      ensures \result == FALSE;
   behavior equal_count:
      assumes list1->numSources == list2->numSources;
      assigns \result \from indirect: list1, indirect: list2, indirect: list1->numSources, indirect: list2->numSources,
         indirect: list1->sources[0 .. list1->numSources-1], indirect: list2->sources[0 .. list2->numSources-1];
      ensures \result == TRUE || \result == FALSE;
      ensures \result == TRUE ==>
         (\forall integer k; 0 <= k < list1->numSources ==>
            (\exists integer j; 0 <= j < list2->numSources && list1->sources[k] == list2->sources[j]));
      ensures (\forall integer k; 0 <= k < list1->numSources ==>
            (\exists integer j; 0 <= j < list2->numSources && list1->sources[k] == list2->sources[j])) ==> \result == TRUE;
   complete behaviors;
   disjoint behaviors;
#else
   terminates \true;
   exits \false;
   assigns \nothing;
   ensures \result == TRUE;
#endif
*/
bool_t ipv4CompareSrcAddrLists(const Ipv4SrcAddrList *list1,
   const Ipv4SrcAddrList *list2);

//C++ guard
#ifdef __cplusplus
}
#endif

#endif
