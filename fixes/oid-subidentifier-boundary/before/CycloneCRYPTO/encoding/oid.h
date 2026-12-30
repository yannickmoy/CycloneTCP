/**
 * @file oid.h
 * @brief OID (Object Identifier)
 *
 * @section License
 *
 * SPDX-License-Identifier: GPL-2.0-or-later
 *
 * Copyright (C) 2010-2026 Oryx Embedded SARL. All rights reserved.
 *
 * This file is part of CycloneCRYPTO Open.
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

#ifndef _OID_H
#define _OID_H

//Dependencies
#include "core/crypto.h"

//Mask definition
#define OID_MORE_FLAG  0x80
#define OID_VALUE_MASK 0x7F

//Compare object identifiers
#define OID_COMP(oid1, oidLen1, oid2) oidComp(oid1, oidLen1, oid2, sizeof(oid2))

//C++ guard
#ifdef __cplusplus
extern "C" {
#endif

/*@
 logic integer oidDecodeReadCount{L}(uint8_t *o, integer len, integer s) =
   s >= len ? 0 : o[s] <= 128 ? 1 : s+1 >= len ? 1 : o[s+1] < 128 ? 2 :
   s+2 >= len ? 2 : o[s+2] < 128 ? 3 : s+3 >= len ? 3 : o[s+3] < 128 ? 4 :
   o[s] > 143 ? 4 : s+4 >= len ? 4 : 5;
 logic integer oidDecodeLength{L}(uint8_t *o, integer len, integer s) =
   oidDecodeReadCount(o,len,s)==0 ? 0 : o[s]==128 ? 0 :
   o[s+oidDecodeReadCount(o,len,s)-1] < 128 ? oidDecodeReadCount(o,len,s) : 0;
 logic integer oidDecodePrefix{L}(uint8_t *o, integer s, integer n) =
   n==1 ? (1 * (o[s+0] & 127)) :
   n==2 ? (128 * (o[s+0] & 127) + 1 * (o[s+1] & 127)) :
   n==3 ? (16384 * (o[s+0] & 127) + 128 * (o[s+1] & 127) + 1 * (o[s+2] & 127)) :
   n==4 ? (2097152 * (o[s+0] & 127) + 16384 * (o[s+1] & 127) + 128 * (o[s+2] & 127) + 1 * (o[s+3] & 127)) :
   n==5 ? (268435456 * (o[s+0] & 127) + 2097152 * (o[s+1] & 127) + 16384 * (o[s+2] & 127) + 128 * (o[s+3] & 127) + 1 * (o[s+4] & 127)) :
   0;
*/

/*@ logic integer oidSubIdLength(integer v) = v < 128 ? 1 : v < 16384 ? 2 : v < 2097152 ? 3 : v < 268435456 ? 4 : 5; */

//OID related functions
error_t oidCheck(const uint8_t *oid, size_t oidLen);

int_t oidComp(const uint8_t *oid1, size_t oidLen1, const uint8_t *oid2,
   size_t oidLen2);

bool_t oidMatch(const uint8_t *oid, size_t oidLen, const uint8_t *subtree,
   size_t subtreeLen, const uint8_t *mask, size_t maskLen);

uint_t oidCountArcs(const uint8_t *oid, size_t oidLen);

/*@
   requires \valid_read(pos);
   requires \initialized(pos);
   requires (size_t)(*pos + oidSubIdLength(value)) <= maxOidLen ==> *pos <= SIZE_MAX - oidSubIdLength(value);
   requires (size_t)(*pos + oidSubIdLength(value)) <= maxOidLen ==> \valid(pos);
   requires (size_t)(*pos + oidSubIdLength(value)) <= maxOidLen ==> \valid(oid + (*pos .. *pos+oidSubIdLength(value)-1));
   requires (size_t)(*pos + oidSubIdLength(value)) <= maxOidLen ==> \separated(pos,oid + (*pos .. *pos+oidSubIdLength(value)-1));
   terminates \true;
   exits \false;
   behavior overflow:
      assumes (size_t)(*pos + oidSubIdLength(value)) > maxOidLen;
      assigns \result \from indirect:pos,indirect:*pos,indirect:maxOidLen,indirect:value;
      ensures \result == ERROR_BUFFER_OVERFLOW;
   behavior encoded:
      assumes (size_t)(*pos + oidSubIdLength(value)) <= maxOidLen;
      assigns pos[0 .. ((size_t)(*pos+oidSubIdLength(value)) <= maxOidLen ? 0 : -1)] \from *pos,indirect:*pos,indirect:pos,value,indirect:value,indirect:maxOidLen;
      assigns oid[*pos .. ((size_t)(*pos+oidSubIdLength(value)) <= maxOidLen ? *pos+oidSubIdLength(value)-1 : *pos-1)] \from value,indirect:value,indirect:oid,indirect:pos,indirect:*pos,indirect:maxOidLen;
      assigns \result \from indirect:pos,indirect:*pos,indirect:maxOidLen,indirect:value;
      ensures \result == NO_ERROR;
      ensures *pos == \old(*pos) + oidSubIdLength(\old(value));
      ensures \initialized(pos);
      ensures \initialized(oid + (\old(*pos) .. *pos-1));
      ensures \forall integer k; 0 <= k < oidSubIdLength(\old(value)) ==>
         oid[\old(*pos)+k] == (((\old(value) >> (7*(oidSubIdLength(\old(value))-k-1))) & 127) |
            (k+1 < oidSubIdLength(\old(value)) ? 128 : 0));
   complete behaviors;
   disjoint behaviors;
*/
error_t oidEncodeSubIdentifier(uint8_t *oid, size_t maxOidLen,
   size_t *pos, uint32_t value);

/*@
   requires \valid_read(pos);
   requires \initialized(pos);
   requires ((integer)*pos+0 < oidLen) ==> \valid_read(oid+(integer)*pos+0);
   requires ((integer)*pos+0 < oidLen) ==> \initialized(oid+(integer)*pos+0);
   requires ((integer)*pos+1 < oidLen && oid[*pos] > 128) ==> \valid_read(oid+(integer)*pos+1);
   requires ((integer)*pos+1 < oidLen && oid[*pos] > 128) ==> \initialized(oid+(integer)*pos+1);
   requires ((integer)*pos+2 < oidLen && oid[*pos] > 128 && oid[(integer)*pos+1] >= 128) ==> \valid_read(oid+(integer)*pos+2);
   requires ((integer)*pos+2 < oidLen && oid[*pos] > 128 && oid[(integer)*pos+1] >= 128) ==> \initialized(oid+(integer)*pos+2);
   requires ((integer)*pos+3 < oidLen && oid[*pos] > 128 && oid[(integer)*pos+1] >= 128 && oid[(integer)*pos+2] >= 128) ==> \valid_read(oid+(integer)*pos+3);
   requires ((integer)*pos+3 < oidLen && oid[*pos] > 128 && oid[(integer)*pos+1] >= 128 && oid[(integer)*pos+2] >= 128) ==> \initialized(oid+(integer)*pos+3);
   requires ((integer)*pos+4 < oidLen && oid[*pos] > 128 && oid[*pos] <= 143 && oid[(integer)*pos+1] >= 128 && oid[(integer)*pos+2] >= 128 && oid[(integer)*pos+3] >= 128) ==> \valid_read(oid+(integer)*pos+4);
   requires ((integer)*pos+4 < oidLen && oid[*pos] > 128 && oid[*pos] <= 143 && oid[(integer)*pos+1] >= 128 && oid[(integer)*pos+2] >= 128 && oid[(integer)*pos+3] >= 128) ==> \initialized(oid+(integer)*pos+4);
   requires oidDecodeLength(oid,oidLen,*pos) > 0 ==> \valid(pos);
   requires \valid(value);
   requires \separated(pos,value);
   requires *pos < oidLen ==> \separated(value,oid+(*pos..*pos+oidDecodeReadCount(oid,oidLen,*pos)-1));
   terminates \true;
   exits \false;
   ensures \initialized(value);
   behavior empty:
      assumes *pos >= oidLen;
      assigns *value \from indirect:value;
      assigns \result \from indirect:pos,indirect:*pos,indirect:oidLen;
      ensures \result == ERROR_INSTANCE_NOT_FOUND;
      ensures *pos == \old(*pos);
      ensures *value == 0;
   behavior malformed:
      assumes *pos < oidLen && oidDecodeLength(oid,oidLen,*pos) == 0;
      assigns *value \from oid[*pos..*pos+oidDecodeReadCount(oid,oidLen,*pos)-1],indirect:value,indirect:pos,indirect:*pos,indirect:oidLen,indirect:oid,indirect:oid[*pos..*pos+oidDecodeReadCount(oid,oidLen,*pos)-1];
      assigns \result \from indirect:pos,indirect:*pos,indirect:oidLen,indirect:oid,indirect:oid[*pos..*pos+oidDecodeReadCount(oid,oidLen,*pos)-1],indirect:value;
      ensures \result == ERROR_INVALID_SYNTAX;
      ensures *pos == \old(*pos);
   behavior decoded:
      assumes oidDecodeLength(oid,oidLen,*pos) > 0;
      assigns pos[0..(oidDecodeLength(oid,oidLen,*pos)>0 ? 0 : -1)] \from *pos,oid[*pos..*pos+oidDecodeReadCount(oid,oidLen,*pos)-1],indirect:pos,indirect:oid,indirect:oidLen,indirect:*pos,indirect:oid[*pos..*pos+oidDecodeReadCount(oid,oidLen,*pos)-1],indirect:value;
      assigns *value \from oid[*pos..*pos+oidDecodeReadCount(oid,oidLen,*pos)-1],indirect:value,indirect:pos,indirect:*pos,indirect:oidLen,indirect:oid,indirect:oid[*pos..*pos+oidDecodeReadCount(oid,oidLen,*pos)-1];
      assigns \result \from indirect:pos,indirect:*pos,indirect:oidLen,indirect:oid,indirect:oid[*pos..*pos+oidDecodeReadCount(oid,oidLen,*pos)-1],indirect:value;
      ensures \result == NO_ERROR;
      ensures *pos == \old(*pos) + \old(oidDecodeLength(oid,oidLen,*pos));
      ensures \initialized(pos);
      ensures *value == \old(oidDecodePrefix(oid,*pos,oidDecodeLength(oid,oidLen,*pos)));
      ensures \initialized(value);
   complete behaviors;
   disjoint behaviors;
*/
error_t oidDecodeSubIdentifier(const uint8_t *oid, size_t oidLen,
   size_t *pos, uint32_t *value);

error_t oidFromString(const char_t *str, uint8_t *oid, size_t maxOidLen,
   size_t *oidLen);

char_t *oidToString(const uint8_t *oid, size_t oidLen, char_t *str,
   size_t maxStrLen);

error_t maskFromString(const char_t *str, uint8_t *mask, size_t maxMaskLen,
   size_t *maskLen);

//C++ guard
#ifdef __cplusplus
}
#endif

#endif
