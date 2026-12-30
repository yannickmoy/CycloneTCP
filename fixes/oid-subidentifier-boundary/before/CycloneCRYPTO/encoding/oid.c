/**
 * @file oid.c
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

//Switch to the appropriate trace level
#define TRACE_LEVEL CRYPTO_TRACE_LEVEL

//Dependencies
#include "core/crypto.h"
#include "encoding/oid.h"
#include "debug.h"

//Check crypto library configuration
#if (OID_SUPPORT == ENABLED)


/**
 * @brief Check whether the specified object identifier is valid
 * @param[in] oid Pointer to the object identifier
 * @param[in] oidLen Length of the OID, in bytes
 * @return Error code
 **/

error_t oidCheck(const uint8_t *oid, size_t oidLen)
{
   size_t i;
   uint_t n;
   uint_t m;
   bool_t first;

   //Check parameters
   if(oid == NULL)
   {
      return ERROR_INVALID_PARAMETER;
   }

   //Check the length of the OID
   if(oidLen == 0)
   {
      return ERROR_INVALID_SYNTAX;
   }

   //The last octet of the OID shall end a sub-identifier
   if((oid[oidLen - 1] & OID_MORE_FLAG) != 0)
   {
      return ERROR_INVALID_SYNTAX;
   }

   //The first sub-identifier encodes the first two arcs
   n = 1;
   //Number of octets in the current sub-identifier
   m = 0;

   //Parse the object identifier
   for(first = TRUE, i = 0; i < oidLen; i++)
   {
      //Leading octet of a sub-identifier?
      if(first)
      {
         //Each sub-identifier shall be encoded in the fewest possible octets,
         //that is, the leading octet of a sub-identifier shall not have the
         //value 0x80
         if(oid[i] == OID_MORE_FLAG)
         {
            return ERROR_INVALID_SYNTAX;
         }

         //Number of octets in the current sub-identifier
         m = 0;
      }

      //Update the number of octets in the current sub-identifier
      m++;

      //Each sub-identifier has a maximum value of 2^32-1 (refer to RFC 2578,
      //section 3.5). Such a value is encoded in at most 5 octets, and the
      //leading octet of a 5-octet sub-identifier is at most 0x8F
      if(m > 5 || (m == 5 && oid[i - 4] > 0x8F))
      {
         return ERROR_INVALID_SYNTAX;
      }

      //Bit 8 of the last octet of a sub-identifier is zero
      if((oid[i] & OID_MORE_FLAG) == 0)
      {
         //Update the total number of arcs
         n++;

         //There are at most 128 sub-identifiers in a value (refer to RFC 2578,
         //section 3.5)
         if(n > 128)
         {
            return ERROR_INVALID_SYNTAX;
         }

         //The next octet is the leading octet of a sub-identifier
         first = TRUE;
      }
      else
      {
         first = FALSE;
      }
   }

   //The specified OID is valid
   return NO_ERROR;
}


/**
 * @brief Compare object identifiers
 * @param[in] oid1 Pointer to the first OID
 * @param[in] oidLen1 Length of the first OID, in bytes
 * @param[in] oid2 Pointer to the second OID
 * @param[in] oidLen2 Length of the second OID, in bytes
 * @return Comparison result
 * @retval 0 Objects identifiers are equal
 * @retval -1 The first OID lexicographically precedes the second OID
 * @retval 1 The second OID lexicographically precedes the first OID
 **/

int_t oidComp(const uint8_t *oid1, size_t oidLen1, const uint8_t *oid2,
   size_t oidLen2)
{
   int_t res;
   size_t n1;
   size_t n2;
   size_t pos1;
   size_t pos2;
   bool_t more1;
   bool_t more2;

   //Initialize variables
   res = 0;
   n1 = 0;
   n2 = 0;
   pos1 = 0;
   pos2 = 0;
   more1 = TRUE;
   more2 = TRUE;

   //Perform lexicographical comparison
   while(res == 0)
   {
      //Extract sub-identifier from first OID
      if(more1)
      {
         if(pos1 >= oidLen1)
         {
            more1 = FALSE;
         }
         else if((oid1[pos1] & OID_MORE_FLAG) != 0)
         {
            pos1++;
            n1++;
         }
         else
         {
            pos1++;
            n1++;
            more1 = FALSE;
         }
      }

      //Extract sub-identifier from second OID
      if(more2)
      {
         if(pos2 >= oidLen2)
         {
            more2 = FALSE;
         }
         else if((oid2[pos2] & OID_MORE_FLAG) != 0)
         {
            pos2++;
            n2++;
         }
         else
         {
            pos2++;
            n2++;
            more2 = FALSE;
         }
      }

      //Compare sub-identifiers
      if(!more1 && !more2)
      {
         //Check the length of the sub-identifiers
         if(n1 == 0 && n2 == 0)
         {
            res = 0;
            break;
         }
         else if(n1 < n2)
         {
            res = -1;
         }
         else if(n1 > n2)
         {
            res = 1;
         }
         else
         {
            //Compare sub-identifier values
            res = osMemcmp(oid1 + pos1 - n1, oid2 + pos2 - n2, n1);

            //Check comparison result
            if(res < 0)
            {
               res = -1;
            }
            else if(res > 0)
            {
               res = 1;
            }
            else
            {
               //Decode next sub-identifiers
               n1 = 0;
               n2 = 0;
               more1 = TRUE;
               more2 = TRUE;
            }
         }
      }
   }

   //Return comparison result
   return res;
}


/**
 * @brief Check whether an OID matches the specified subtree
 * @param[in] oid Pointer to the object identifier
 * @param[in] oidLen Length of the OID, in bytes
 * @param[in] subtree Pointer to the subtree
 * @param[in] subtreeLen Length of the subtree, in bytes
 * @param[in] mask Pointer to the mask
 * @param[in] maskLen Length of the mask, in bytes
 * @return TRUE if the OID matches the specified subtree, else FALSE
 **/

bool_t oidMatch(const uint8_t *oid, size_t oidLen, const uint8_t *subtree,
   size_t subtreeLen, const uint8_t *mask, size_t maskLen)
{
   error_t error;
   uint_t i;
   bool_t flag;
   size_t oidPos;
   size_t subtreePos;
   uint32_t oidValue;
   uint32_t subtreeValue;
   uint32_t oidArc;
   uint32_t subtreeArc;

   //Initialize variables
   oidPos = 0;
   subtreePos = 0;
   oidValue = 0;
   subtreeValue = 0;

   //Loop through the arcs of the subtree (the first sub-identifier encodes
   //the first two arcs)
   for(i = 0; i == 1 || subtreePos < subtreeLen; i++)
   {
      //First arc?
      if(i == 0)
      {
         //Decode the first sub-identifier of the OID
         error = oidDecodeSubIdentifier(oid, oidLen, &oidPos, &oidValue);
         //Any error to report?
         if(error)
         {
            return FALSE;
         }

         //Decode the first sub-identifier of the subtree
         error = oidDecodeSubIdentifier(subtree, subtreeLen, &subtreePos,
            &subtreeValue);
         //Any error to report?
         if(error)
         {
            return FALSE;
         }

         //The first sub-identifier encodes the first two arcs as (X * 40) + Y,
         //where X is 0, 1 or 2 (refer to X.690, section 8.19.4)
         oidArc = MIN(oidValue / 40, 2);
         subtreeArc = MIN(subtreeValue / 40, 2);
      }
      else if(i == 1)
      {
         //Retrieve the value of the second arc
         oidArc = oidValue - (MIN(oidValue / 40, 2) * 40);
         subtreeArc = subtreeValue - (MIN(subtreeValue / 40, 2) * 40);
      }
      else
      {
         //Decode the next sub-identifier of the OID (the OID must have at
         //least as many arcs as the subtree)
         error = oidDecodeSubIdentifier(oid, oidLen, &oidPos, &oidArc);
         //Any error to report?
         if(error)
         {
            return FALSE;
         }

         //Decode the next sub-identifier of the subtree
         error = oidDecodeSubIdentifier(subtree, subtreeLen, &subtreePos,
            &subtreeArc);
         //Any error to report?
         if(error)
         {
            return FALSE;
         }
      }

      //The bit mask is extended with 1's to be the required length
      if((i / 8) < maskLen)
      {
         flag = (mask[i / 8] & (1U << (7 - (i % 8)))) ? TRUE : FALSE;
      }
      else
      {
         flag = TRUE;
      }

      //A 0 bit in the mask allows any value for the corresponding arc
      if(flag && oidArc != subtreeArc)
      {
         return FALSE;
      }
   }

   //The OID matches the specified subtree
   return TRUE;
}


/**
 * @brief Calculate the number of arcs
 * @param[in] oid Pointer to the object identifier
 * @param[in] oidLen Length of the OID, in bytes
 * @return Number of arcs
 **/

uint_t oidCountArcs(const uint8_t *oid, size_t oidLen)
{
   size_t i;
   uint_t n;

   //Check the length of the OID
   if(oidLen == 0)
   {
      //The OID is empty
      n = 0;
   }
   else
   {
      //The first sub-identifier encodes two arcs
      n = 1;

      //Parse the object identifier
      for(i = 0; i < oidLen; i++)
      {
         //Update the total number of sub-identifiers
         if((oid[i] & OID_MORE_FLAG) == 0)
         {
            n++;
         }
      }
   }

   //Return the total number of sub-identifiers
   return n;
}


/**
 * @brief Encode OID sub-identifier
 * @param[in] oid Pointer to the object identifier
 * @param[in] maxOidLen Maximum number of bytes the OID can hold
 * @param[in,out] pos Offset where to write the sub-identifier
 * @param[in] value Value of the sub-identifier
 * @return Error code
 **/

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
   size_t *pos, uint32_t value)
{
   size_t i;
   size_t n;
   uint8_t temp[5];

   /*@ assert oid_shift_7: (value >> 7) == value/128 && value < 128*(value/128+1); */
   /*@ assert oid_shift_14: (value >> 14) == value/16384 && value < 16384*(value/16384+1); */
   /*@ assert oid_shift_21: (value >> 21) == value/2097152 && value < 2097152*(value/2097152+1); */
   /*@ assert oid_shift_28: (value >> 28) == value/268435456 && value < 268435456*(value/268435456+1); */

   //Encode the first byte of the sub-identifier
   temp[0] = value & OID_VALUE_MASK;
   //Shift the value to the right
   value >>= 7;

   //Encode the remaining bytes
   /*@
      loop invariant 1 <= n <= 5;
      loop invariant n <= oidSubIdLength(\at(value,Pre));
      loop invariant value == (n==1 ? (\at(value,Pre)/128) : n==2 ? (\at(value,Pre)/16384) : n==3 ? (\at(value,Pre)/2097152) : n==4 ? (\at(value,Pre)/268435456) : 0);
      loop invariant (value == 0) <==> (n == oidSubIdLength(\at(value,Pre)));
      loop invariant \initialized(temp + (0 .. n-1));
      loop invariant temp[0] == (\at(value,Pre) & 127);
      loop invariant n > 1 ==> temp[1] == (128 | ((\at(value,Pre) >> 7) & 127));
      loop invariant n > 2 ==> temp[2] == (128 | ((\at(value,Pre) >> 14) & 127));
      loop invariant n > 3 ==> temp[3] == (128 | ((\at(value,Pre) >> 21) & 127));
      loop invariant n > 4 ==> temp[4] == (128 | ((\at(value,Pre) >> 28) & 127));
      loop assigns n,value,temp[1..4];
      loop variant 5-n;
   */
   for(n = 1; value != 0; n++)
   {
      //Encode current byte
      temp[n] = OID_MORE_FLAG | (value & OID_VALUE_MASK);
      /*@ assert oid_shift_step: (value >> 7) == value/128 && value < 128*(value/128+1); */
      //Shift the value to the right
      value >>= 7;
   }

   //Sanity check
   if((*pos + n) > maxOidLen)
   {
      return ERROR_BUFFER_OVERFLOW;
   }

   //Write the current sub-identifier
   /*@
      loop invariant 0 <= i <= n;
      loop invariant 1 <= n <= 5;
      loop invariant n == oidSubIdLength(\at(value,Pre));
      loop invariant *pos == \at(*pos,Pre);
      loop invariant \initialized(temp + (0 .. n-1));
      loop invariant \initialized(oid + (\at(*pos,Pre) .. \at(*pos,Pre)+i-1));
      loop invariant \forall integer k; 0 <= k < i ==>
         oid[\at(*pos,Pre)+k] == (((\at(value,Pre) >> (7*(n-k-1))) & 127) | (k+1<n ? 128 : 0));
      loop assigns i,oid[\at(*pos,Pre) .. \at(*pos,Pre)+n-1];
      loop variant n-i;
   */
   for(i = 0; i < n; i++)
   {
      oid[*pos + i] = temp[n - i - 1];
   }

   //Update offset value
   *pos += n;

   //Successful processing
   return NO_ERROR;
}


/**
 * @brief Decode OID sub-identifier
 * @param[in] oid Pointer to the object identifier
 * @param[in] oidLen Length of the OID, in bytes
 * @param[in,out] pos Offset where to read the sub-identifier
 * @param[out] value Value of the sub-identifier
 * @return Error code
 **/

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
   size_t *pos, uint32_t *value)
{
   size_t i;

   /*@ assert decode_shift_rule: \forall uint32_t a; a<=33554431 ==>
      ((a<<7)==128*(integer)a && a < 128*(a/128+1)); */
   /*@ assert decode_disjoint_rule: \forall uint32_t a; \forall uint8_t b;
      0<=a<=33554431 && 0<=b<=255 ==>
      (((a<<7)&(b&127))==0 && a < 128*(a/128+1)); */

   //Initialize the value of the sub-identifier
   *value = 0;

   //Sanity check
   if(*pos >= oidLen)
   {
      return ERROR_INSTANCE_NOT_FOUND;
   }

   //Each sub-identifier shall be encoded in the fewest possible octets, that
   //is, the leading octet of a sub-identifier shall not have the value 0x80
   //(refer to X.690, section 8.19.2)
   if(oid[*pos] == OID_MORE_FLAG)
   {
      return ERROR_INVALID_SYNTAX;
   }

   /*@ assert decode_first_digit: (oid[*pos]&127)==(oid[*pos]<128 ? oid[*pos] : oid[*pos]-128); */

   //Read the OID until the last byte of the sub-identifier is found
   /*@
      loop invariant \at(*pos,Pre) <= i <= oidLen;
      loop invariant 0 <= i-\at(*pos,Pre) <= 5;
      loop invariant i-\at(*pos,Pre) <= oidDecodeReadCount{Pre}(oid,oidLen,\at(*pos,Pre));
      loop invariant *pos == \at(*pos,Pre);
      loop invariant \initialized(value);
      loop invariant *value == oidDecodePrefix{Pre}(oid,\at(*pos,Pre),i-\at(*pos,Pre));
      loop invariant \forall integer k;\at(*pos,Pre)<=k<i ==> oid[k]>=128;
      loop invariant \forall integer k;0<=k<oidDecodeReadCount{Pre}(oid,oidLen,\at(*pos,Pre)) ==> oid[\at(*pos,Pre)+k]==\at(oid[\at(*pos,Pre)+k],Pre);
      loop invariant \initialized(oid+(\at(*pos,Pre)..\at(*pos,Pre)+oidDecodeReadCount{Pre}(oid,oidLen,\at(*pos,Pre))-1));
      loop invariant i>\at(*pos,Pre) ==> oid[\at(*pos,Pre)]>128;
      loop invariant oidDecodeLength{Pre}(oid,oidLen,\at(*pos,Pre))>0 ==> i-\at(*pos,Pre)<oidDecodeLength{Pre}(oid,oidLen,\at(*pos,Pre));
      loop invariant decode_overflow_read: i<oidLen && i-\at(*pos,Pre)==oidDecodeReadCount{Pre}(oid,oidLen,\at(*pos,Pre)) ==> *value>33554431;
      loop invariant decode_overflow_count: i-\at(*pos,Pre)==5 ==> *value>33554431;
      loop invariant i-\at(*pos,Pre)<=1 ==> *value<=(oid[\at(*pos,Pre)]<=143 ? 15 : 127);
      loop invariant i-\at(*pos,Pre)<=2 ==> *value<=(oid[\at(*pos,Pre)]<=143 ? 2047 : 16383);
      loop invariant i-\at(*pos,Pre)<=3 ==> *value<=(oid[\at(*pos,Pre)]<=143 ? 262143 : 2097151);
      loop invariant i-\at(*pos,Pre)<=4 && oid[\at(*pos,Pre)]<=143 ==> *value<=33554431;
      loop invariant oidDecodeLength{Pre}(oid,oidLen,\at(*pos,Pre))>0 ==> *value<=33554431;
      loop invariant decode_lower_1: i-\at(*pos,Pre)>=1 ==> *value >= 1*(oid[\at(*pos,Pre)]&127);
      loop invariant decode_lower_2: i-\at(*pos,Pre)>=2 ==> *value >= 128*(oid[\at(*pos,Pre)]&127);
      loop invariant decode_lower_3: i-\at(*pos,Pre)>=3 ==> *value >= 16384*(oid[\at(*pos,Pre)]&127);
      loop invariant decode_lower_4: i-\at(*pos,Pre)>=4 ==> *value >= 2097152*(oid[\at(*pos,Pre)]&127);
      loop invariant decode_lower_5: i-\at(*pos,Pre)>=5 ==> *value >= 268435456*(oid[\at(*pos,Pre)]&127);
      loop assigns i,*value,pos[0..(oidDecodeLength{Pre}(oid,oidLen,\at(*pos,Pre))>0 ? 0 : -1)];
      loop variant oidLen-i;
   */
   for(i = *pos; i < oidLen; i++)
   {
      //The value of the sub-identifier must fit in 32 bits
      if(*value > (UINT32_MAX >> 7))
      {
         return ERROR_INVALID_SYNTAX;
      }

      //Shift the value to the left
      /*@ assert decode_disjoint: ((*value << 7)&(oid[i]&127))==0; */
      /*@ assert decode_binary: (*value << 7)==128*(integer)*value && *value < 128*(*value/128+1); */
      /*@ assert decode_shift: ((uint32_t)(*value << 7) | (oid[i] & 127)) == 128*(integer)*value+(oid[i]&127); */
      /*@ assert decode_digit: (oid[i]&127)==(oid[i]<128 ? oid[i] : oid[i]-128); */
      *value <<= 7;
      //Update value of the sub-identifier
      *value |= oid[i] & OID_VALUE_MASK;
      /*@ assert decode_prefix: *value == oidDecodePrefix{Pre}(oid,\at(*pos,Pre),i-\at(*pos,Pre)+1); */

      //Bit b8 is set to zero to indicate the last byte
      /*@ assert continuation_bit: ((oid[i] & 128) == 0) <==> (oid[i] < 128); */
      if((oid[i] & OID_MORE_FLAG) == 0)
      {
         /*@ assert decoded_stop: oidDecodeLength{Pre}(oid,oidLen,\at(*pos,Pre)) == i-\at(*pos,Pre)+1; */
         //Update offset value
         *pos = i + 1;
         //Successful processing
         return NO_ERROR;
      }
   }

   //The specified OID is not valid
   return ERROR_INVALID_SYNTAX;
}


/**
 * @brief Convert a string representation of an OID to a binary OID
 * @param[in] str NULL-terminated string representing the OID
 * @param[out] oid Object identifier
 * @param[in] maxOidLen Maximum number of bytes the OID can hold
 * @param[out] oidLen Length of the object identifier
 * @return Error code
 **/

error_t oidFromString(const char_t *str, uint8_t *oid, size_t maxOidLen,
   size_t *oidLen)
{
   error_t error;
   uint_t n;
   uint_t digits;
   uint32_t d;
   uint32_t value;
   uint32_t firstArc;

   //Reset the length of the OID
   *oidLen = 0;

   //Initialize status code
   error = NO_ERROR;

   //Number of arcs
   n = 0;
   //Number of digits in the current arc
   digits = 0;
   //Value of the current arc
   value = 0;
   //Value of the first arc
   firstArc = 0;

   //Parse input string
   do
   {
      //Check current character
      if(osIsdigit(*str))
      {
         //Get the value of the digit
         d = *str - '0';

         //The value of each arc must fit in 32 bits
         if(value > ((UINT32_MAX - d) / 10))
         {
            //The conversion failed
            error = ERROR_INVALID_SYNTAX;
         }
         else
         {
            //Update the value of the current arc
            value = (value * 10) + d;
            digits++;
         }
      }
      else if(*str == '.' || *str == '\0')
      {
         //Each arc must contain at least one digit
         if(digits == 0)
         {
            //The conversion failed
            error = ERROR_INVALID_SYNTAX;
         }
         else
         {
            //First arc?
            if(n == 0)
            {
               //An OID consists of at least two arcs
               if(*str == '\0')
               {
                  //The conversion failed
                  error = ERROR_INVALID_SYNTAX;
               }
               else
               {
                  //Check the value of the first arc
                  if(value > 2)
                  {
                     //The value of the first arc shall be 0, 1 or 2
                     error = ERROR_INVALID_SYNTAX;
                  }
                  else
                  {
                     //The first arc is combined with the second one
                     firstArc = value;
                  }
               }
            }
            else if(n == 1)
            {
               //Check the value of the second arc
               if(firstArc < 2 && value > 39)
               {
                  //The value of the second arc shall be in range 0 to 39 when
                  //the first arc is 0 or 1
                  error = ERROR_INVALID_SYNTAX;
               }
               else if(value > (UINT32_MAX - (firstArc * 40)))
               {
                  //The combined value must fit in 32 bits
                  error = ERROR_INVALID_SYNTAX;
               }
               else
               {
                  //The first two arcs are encoded as a single sub-identifier
                  //whose value is (X * 40) + Y (refer to X.690, section 8.19.4)
                  error = oidEncodeSubIdentifier(oid, maxOidLen, oidLen,
                     (firstArc * 40) + value);
               }
            }
            else
            {
               //Encode the current sub-identifier
               error = oidEncodeSubIdentifier(oid, maxOidLen, oidLen, value);
            }

            //Number of arcs
            n++;

            //Prepare to decode the next arc
            value = 0;
            digits = 0;
         }
      }
      else
      {
         //Invalid character
         error = ERROR_INVALID_SYNTAX;
      }

      //Loop until the end of the string is reached or an error occurs
   } while(*(str++) != '\0' && !error);

   //Return status code
   return error;
}


/**
 * @brief Convert a binary OID to a string representation
 * @param[in] oid Object identifier
 * @param[in] oidLen Length of the object identifier, in bytes
 * @param[out] str NULL-terminated string representing the OID
 * @param[in] maxStrLen Maximum length of the resulting string
 * @return Pointer to the formatted string
 **/

char_t *oidToString(const uint8_t *oid, size_t oidLen, char_t *str,
   size_t maxStrLen)
{
   static char_t buffer[128];
   error_t error;
   uint_t i;
   size_t n;
   size_t pos;
   uint32_t value;
   char_t *p;
   char_t temp[16];

   //The str parameter is optional
   if(str == NULL)
   {
      //Point to the internal buffer
      str = buffer;
      //Maximum length of the resulting string
      maxStrLen = sizeof(buffer) - 1;
   }

   //Point to the beginning of the string
   p = str;
   //Properly terminate the string
   *p = '\0';

   //Convert the sub-identifiers one by one
   for(i = 0, pos = 0; pos < oidLen; i++)
   {
      //Decode the current sub-identifier
      error = oidDecodeSubIdentifier(oid, oidLen, &pos, &value);
      //Invalid sub-identifier?
      if(error)
      {
         break;
      }

      //First sub-identifier?
      if(i == 0)
      {
         //The first sub-identifier encodes the first two arcs as (X * 40) + Y,
         //where X is 0, 1 or 2 (refer to X.690, section 8.19.4)
         if(value < 80)
         {
            n = osSprintf(temp, "%" PRIu32 ".%" PRIu32, value / 40,
               value % 40);
         }
         else
         {
            n = osSprintf(temp, "2.%" PRIu32, value - 80);
         }
      }
      else
      {
         //Format the current arc
         n = osSprintf(temp, ".%" PRIu32, value);
      }

      //Stop at the first arc that does not fit
      if(n > maxStrLen)
      {
         break;
      }

      //Copy the resulting string
      osStrcpy(p, temp);

      //Advance write pointer
      p += n;
      maxStrLen -= n;
   }

   //Return a pointer to the formatted string
   return str;
}


/**
 * @brief Convert a bit mask to binary representation
 * @param[in] str NULL-terminated string representing the bit mask
 * @param[out] mask Pointer to the buffer where to store the resulting mask
 * @param[in] maxMaskLen Maximum number of bytes the buffer can hold
 * @param[out] maskLen Length of the mask
 * @return Error code
 **/

error_t maskFromString(const char_t *str, uint8_t *mask, size_t maxMaskLen,
   size_t *maskLen)
{
   error_t error;
   size_t i;
   size_t j;

   //Point to the first byte
   i = 0;
   //Point to the most-significant bit
   j = 8;

   //Parse input string
   while(1)
   {
      //Check current character
      if(*str == '0' || *str == '1')
      {
         //Make sure the output buffer is large enough
         if(i >= maxMaskLen)
         {
            //Report an error
            error = ERROR_BUFFER_OVERFLOW;
            break;
         }

         //Update bit mask
         if(*str == '1')
         {
            mask[i] |= (1U << (j - 1));
         }
         else
         {
            mask[i] &= ~(1U << (j - 1));
         }

         //Next bit
         j--;
      }
      else if(*str == '\0')
      {
         //End of string detected
         error = NO_ERROR;
         break;
      }
      else
      {
         //Discard any other characters
      }

      //Check whether the least-significant bit has been reached
      if(j == 0)
      {
         //Point to the most-significant bit of the next byte
         j = 8;
         i++;
      }

      //Point to the next character
      str++;
   }

   //Check status code
   if(!error)
   {
      //Incomplete byte?
      if(j < 8)
      {
         //The bit mask is extended with 1's to be the required length
         mask[i] |= (1U << j) - 1;
         //Save the length of the resulting mask
         *maskLen = i + 1;
      }
      else
      {
         //Save the length of the resulting mask
         *maskLen = i;
      }
   }

   //Return status code
   return error;
}

#endif
