/**
 * @file igmp_debug.h
 * @brief Data logging functions for debugging purpose (IGMP)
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

#ifndef _IGMP_DEBUG_H
#define _IGMP_DEBUG_H

//Dependencies
#include "core/net.h"
#include "igmp/igmp_common.h"
#include "debug.h"

//C++ guard
#ifdef __cplusplus
extern "C" {
#endif


/**
 * @brief Parameter value/name binding
 **/

typedef struct
{
   uint_t value;
   const char_t *name;
} IgmpParamName;


//Check current trace level
#if (IGMP_TRACE_LEVEL >= TRACE_LEVEL_DEBUG)
   /*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void igmpDumpMessage(const IgmpMessage *message, size_t length);
#else
   #define igmpDumpMessage(message, length)
#endif

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void igmpDumpMembershipQueryV3(const IgmpMembershipQueryV3 *message,
   size_t length);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void igmpDumpMessageMembershipReportV3(const IgmpMembershipReportV3 *message,
   size_t length);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void igmpDumpGroupRecord(const IgmpGroupRecord *record,
   size_t length);

/*@
   requires \valid_read(paramList + (0 .. paramListLen-1));
   requires \forall integer k; 0 <= k < paramListLen ==> \initialized(&paramList[k].value);
   requires \forall integer k; 0 <= k < paramListLen && paramList[k].value == value && (\forall integer j; 0 <= j < k ==> paramList[j].value != value) ==> \initialized(&paramList[k].name);
   requires \forall integer k; 0 <= k < paramListLen && paramList[k].value == value && (\forall integer j; 0 <= j < k ==> paramList[j].value != value) ==> (paramList[k].name == \null || \object_pointer(paramList[k].name));
   //The uint_t index can wrap for larger size_t lengths; do not constrain those inputs away.
   terminates paramListLen <= (uint_t)-1;
   exits \false;
   assigns \result \from paramList[0 .. paramListLen-1].name, indirect:paramList, indirect:paramListLen, indirect:value, indirect:paramList[0 .. paramListLen-1].value;
   ensures !(\forall integer k; 0 <= k < paramListLen ==> paramList[k].value != value) ==> (\exists integer k; 0 <= k < paramListLen && paramList[k].value == value && (\forall integer j; 0 <= j < k ==> paramList[j].value != value) && \result == paramList[k].name);
   ensures (\forall integer k; 0 <= k < paramListLen ==> paramList[k].value != value) ==> \valid_read(\result + (0 .. 7));
   ensures (\forall integer k; 0 <= k < paramListLen ==> paramList[k].value != value) ==> \initialized(\result + (0 .. 7));
   ensures (\forall integer k; 0 <= k < paramListLen ==> paramList[k].value != value) ==> (\result[0]==85 && \result[1]==110 && \result[2]==107 && \result[3]==110 && \result[4]==111 && \result[5]==119 && \result[6]==110 && \result[7]==0);
*/
const char_t *igmpGetParamName(uint_t value, const IgmpParamName *paramList,
   size_t paramListLen);

//C++ guard
#ifdef __cplusplus
}
#endif

#endif
