/**
 * @file ndp_misc.h
 * @brief Helper functions for NDP (Neighbor Discovery Protocol)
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

#ifndef _NDP_MISC_H
#define _NDP_MISC_H

//Dependencies
#include "core/net.h"
#include "ipv6/ndp.h"

//C++ guard
#ifdef __cplusplus
extern "C" {
#endif

//NDP related functions
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void ndpParsePrefixInfoOption(NetInterface *interface, NdpPrefixInfoOption *option);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void ndpUpdateAddrList(NetInterface *interface);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void ndpUpdatePrefixList(NetInterface *interface);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void ndpUpdateDefaultRouterList(NetInterface *interface);

/* Detailed contract in ndp_misc.c; --contract-interfaces imports it after complete types. */
error_t ndpSelectDefaultRouter(NetInterface *interface,
   const Ipv6Addr *unreachableAddr, Ipv6Addr *addr);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \false;
   assigns \nothing;
*/
bool_t ndpIsFirstHopRouter(NetInterface *interface,
   const Ipv6Addr *destAddr, const Ipv6Addr *nextHop);

/* Detailed contract in ndp_misc.c; --contract-interfaces imports it after complete types. */
error_t ndpSelectNextHop(NetInterface *interface, const Ipv6Addr *destAddr,
   const Ipv6Addr *unreachableNextHop, Ipv6Addr *nextHop, bool_t dontRoute);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \false;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void ndpUpdateNextHop(NetInterface *interface, const Ipv6Addr *nextHop);

void ndpAddOption(void *message, size_t *messageLen, uint8_t type,
   const void *value, size_t length);

/*@
   requires length <= SIZE_MAX - 2048;
   requires length >= 2 ==> \valid_read(options+(0 .. length-1));
   requires length >= 2 ==> \initialized(options+(0 .. length-1));
   terminates \true;
   exits \false;
   behavior short:
      assumes length < 2;
      assigns \result \from indirect:length;
      ensures \result == \null;
   behavior parse:
      assumes length >= 2;
      assigns \result \from options,options[0 .. length-1],indirect:options,indirect:options[0 .. length-1],indirect:length,indirect:type;
      ensures \result == \null || \valid_read((uint8_t *)\result+(0 .. 7));
      ensures \result == \null || \initialized((uint8_t *)\result+(0 .. 7));
      ensures \result != \null ==> (\exists integer j; 0 <= j && j+8 <= length && j%8==0 && \result == options+j && options[j+1] > 0 && j+8*options[j+1] <= length && (options[j]==type || type==NDP_OPT_ANY));
      ensures options[1] == 0 || 8*options[1] > length ==> \result == \null;
      ensures options[1] > 0 && 8*options[1] <= length && (options[0]==type || type==NDP_OPT_ANY) ==> \result == options;
   complete behaviors;
   disjoint behaviors;
*/
void *ndpGetOption(uint8_t *options, size_t length, uint8_t type);

/*@
   requires length <= SIZE_MAX - 2048;
   requires length >= 2 ==> \valid_read(options+(0 .. length-1));
   requires \forall integer k; 0 <= k && 8*k+1 < length ==> \initialized(options+8*k+1);
   terminates \true;
   exits \false;
   behavior short:
      assumes length < 2;
      assigns \result \from indirect:length;
      ensures \result == NO_ERROR;
   behavior parse:
      assumes length >= 2;
      assigns \result \from indirect:options,indirect:length,indirect:options[0 .. length-1];
      ensures \result == NO_ERROR || \result == ERROR_INVALID_OPTION;
      ensures \old(options[1]) == 0 ==> \result == ERROR_INVALID_OPTION;
      ensures \old(options[1]) > 0 && 8*\old(options[1])+2 > length ==> \result == NO_ERROR;
   complete behaviors;
   disjoint behaviors;
*/
error_t ndpCheckOptions(const uint8_t *options, size_t length);

//C++ guard
#ifdef __cplusplus
}
#endif

#endif
