/**
 * @file mib_common.c
 * @brief Common definitions for MIB modules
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

//Dependencies
#include "core/net.h"
#include "mibs/mib_common.h"
#include "encoding/oid.h"
#include "debug.h"


/**
 * @brief Encode instance identifier (index)
 * @param[in] oid Pointer to the object identifier
 * @param[in] maxOidLen Maximum number of bytes the OID can hold
 * @param[in,out] pos Offset where to write the instance identifier
 * @param[in] index Index value
 * @return Error code
 **/

/*@
   requires \valid_read(pos);
   requires \initialized(pos);
   requires (size_t)(*pos + mibOidSubIdLength(index)) <= maxOidLen ==> *pos <= SIZE_MAX - mibOidSubIdLength(index);
   requires (size_t)(*pos + mibOidSubIdLength(index)) <= maxOidLen ==> \valid(pos);
   requires (size_t)(*pos + mibOidSubIdLength(index)) <= maxOidLen ==> \valid(oid + (*pos .. *pos+mibOidSubIdLength(index)-1));
   requires (size_t)(*pos + mibOidSubIdLength(index)) <= maxOidLen ==> \separated(pos,oid + (*pos .. *pos+mibOidSubIdLength(index)-1));
   terminates \true;
   exits \false;
   behavior overflow:
      assumes (size_t)(*pos + mibOidSubIdLength(index)) > maxOidLen;
      assigns \result \from indirect:pos,indirect:*pos,indirect:maxOidLen,indirect:index;
      ensures \result == ERROR_BUFFER_OVERFLOW;
   behavior encoded:
      assumes (size_t)(*pos + mibOidSubIdLength(index)) <= maxOidLen;
      assigns *pos \from *pos,indirect:*pos,indirect:pos,index,indirect:index,indirect:maxOidLen;
      assigns oid[*pos .. *pos+mibOidSubIdLength(index)-1] \from index,indirect:index,indirect:oid,indirect:pos,indirect:*pos,indirect:maxOidLen;
      assigns \result \from indirect:pos,indirect:*pos,indirect:maxOidLen,indirect:index;
      ensures \result == NO_ERROR;
      ensures *pos == \old(*pos) + mibOidSubIdLength(\old(index));
      ensures \initialized(pos);
      ensures \initialized(oid + (\old(*pos) .. *pos-1));
      ensures \forall integer k; 0 <= k < mibOidSubIdLength(\old(index)) ==>
         oid[\old(*pos)+k] == (((\old(index) >> (7*(mibOidSubIdLength(\old(index))-k-1))) & 127) |
            (k+1 < mibOidSubIdLength(\old(index)) ? 128 : 0));
   complete behaviors;
   disjoint behaviors;
*/
error_t mibEncodeIndex(uint8_t *oid, size_t maxOidLen, size_t *pos,
   uint_t index)
{
   //Encode instance identifier
   return oidEncodeSubIdentifier(oid, maxOidLen, pos, index);
}


/**
 * @brief Decode instance identifier (index)
 * @param[in] oid Pointer to the object identifier
 * @param[in] oidLen Length of the OID, in bytes
 * @param[in,out] pos Offset where to read the instance identifier
 * @param[out] index Index value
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
   requires mibOidDecodeLength(oid,oidLen,*pos) > 0 ==> \valid(pos);
   requires (mibOidDecodeLength(oid,oidLen,*pos) > 0) ==> \valid(index);
   requires (mibOidDecodeLength(oid,oidLen,*pos) > 0) ==> \separated(pos,index);
   terminates \true;
   exits \false;
   behavior empty:
      assumes *pos >= oidLen;
      assigns \result \from indirect:pos,indirect:*pos,indirect:oidLen;
      ensures \result == ERROR_INSTANCE_NOT_FOUND;
      ensures *pos == \old(*pos);
   behavior malformed:
      assumes *pos < oidLen && mibOidDecodeLength(oid,oidLen,*pos) == 0;
      assigns \result \from indirect:pos,indirect:*pos,indirect:oidLen,indirect:oid,indirect:oid[*pos..*pos+mibOidDecodeReadCount(oid,oidLen,*pos)-1];
      ensures \result == ERROR_INVALID_SYNTAX;
      ensures *pos == \old(*pos);
   behavior decoded:
      assumes mibOidDecodeLength(oid,oidLen,*pos) > 0;
      assigns pos[0..(mibOidDecodeLength(oid,oidLen,*pos)>0 ? 0 : -1)] \from *pos,oid[*pos..*pos+mibOidDecodeReadCount(oid,oidLen,*pos)-1],indirect:pos,indirect:oid,indirect:oidLen,indirect:*pos,indirect:oid[*pos..*pos+mibOidDecodeReadCount(oid,oidLen,*pos)-1];
      assigns index[0..((mibOidDecodeLength(oid,oidLen,*pos) > 0) ? 0 : -1)] \from oid[*pos..*pos+mibOidDecodeReadCount(oid,oidLen,*pos)-1],indirect:index,indirect:pos,indirect:*pos,indirect:oidLen,indirect:oid,indirect:oid[*pos..*pos+mibOidDecodeReadCount(oid,oidLen,*pos)-1];
      assigns \result \from indirect:pos,indirect:*pos,indirect:oidLen,indirect:oid,indirect:oid[*pos..*pos+mibOidDecodeReadCount(oid,oidLen,*pos)-1];
      ensures \result == NO_ERROR;
      ensures *pos == \old(*pos) + \old(mibOidDecodeLength(oid,oidLen,*pos));
      ensures \initialized(pos);
      ensures *index == (uint_t)\old(mibOidDecodePrefix(oid,*pos,mibOidDecodeLength(oid,oidLen,*pos)));
      ensures \initialized(index);
   complete behaviors;
   disjoint behaviors;
*/
error_t mibDecodeIndex(const uint8_t *oid, size_t oidLen, size_t *pos,
   uint_t *index)
{
   error_t error;
   uint32_t value;

   //Decode instance identifier
   error = oidDecodeSubIdentifier(oid, oidLen, pos, &value);

   //Check status code
   if(!error)
   {
      //Save index value
      *index = (uint_t) value;
   }

   //Return status code
   return error;
}


/**
 * @brief Encode instance identifier (unsigned 32-bit integer)
 * @param[in] oid Pointer to the object identifier
 * @param[in] maxOidLen Maximum number of bytes the OID can hold
 * @param[in,out] pos Offset where to write the instance identifier
 * @param[in] value Unsigned 32-bit integer
 * @return Error code
 **/

/*@
   requires \valid_read(pos);
   requires \initialized(pos);
   requires (size_t)(*pos + mibOidSubIdLength(value)) <= maxOidLen ==> *pos <= SIZE_MAX - mibOidSubIdLength(value);
   requires (size_t)(*pos + mibOidSubIdLength(value)) <= maxOidLen ==> \valid(pos);
   requires (size_t)(*pos + mibOidSubIdLength(value)) <= maxOidLen ==> \valid(oid + (*pos .. *pos+mibOidSubIdLength(value)-1));
   requires (size_t)(*pos + mibOidSubIdLength(value)) <= maxOidLen ==> \separated(pos,oid + (*pos .. *pos+mibOidSubIdLength(value)-1));
   terminates \true;
   exits \false;
   behavior overflow:
      assumes (size_t)(*pos + mibOidSubIdLength(value)) > maxOidLen;
      assigns \result \from indirect:pos,indirect:*pos,indirect:maxOidLen,indirect:value;
      ensures \result == ERROR_BUFFER_OVERFLOW;
   behavior encoded:
      assumes (size_t)(*pos + mibOidSubIdLength(value)) <= maxOidLen;
      assigns *pos \from *pos,indirect:*pos,indirect:pos,value,indirect:value,indirect:maxOidLen;
      assigns oid[*pos .. *pos+mibOidSubIdLength(value)-1] \from value,indirect:value,indirect:oid,indirect:pos,indirect:*pos,indirect:maxOidLen;
      assigns \result \from indirect:pos,indirect:*pos,indirect:maxOidLen,indirect:value;
      ensures \result == NO_ERROR;
      ensures *pos == \old(*pos) + mibOidSubIdLength(\old(value));
      ensures \initialized(pos);
      ensures \initialized(oid + (\old(*pos) .. *pos-1));
      ensures \forall integer k; 0 <= k < mibOidSubIdLength(\old(value)) ==>
         oid[\old(*pos)+k] == (((\old(value) >> (7*(mibOidSubIdLength(\old(value))-k-1))) & 127) |
            (k+1 < mibOidSubIdLength(\old(value)) ? 128 : 0));
   complete behaviors;
   disjoint behaviors;
*/
error_t mibEncodeUnsigned32(uint8_t *oid, size_t maxOidLen, size_t *pos,
   uint32_t value)
{
   //Encode instance identifier
   return oidEncodeSubIdentifier(oid, maxOidLen, pos, value);
}


/**
 * @brief Decode instance identifier (unsigned 32-bit integer)
 * @param[in] oid Pointer to the object identifier
 * @param[in] oidLen Length of the OID, in bytes
 * @param[in,out] pos Offset where to read the instance identifier
 * @param[out] value Unsigned 32-bit integer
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
   requires mibOidDecodeLength(oid,oidLen,*pos) > 0 ==> \valid(pos);
   requires \valid(value);
   requires \separated(pos,value);
   requires *pos < oidLen ==> \separated(value,oid+(*pos..*pos+mibOidDecodeReadCount(oid,oidLen,*pos)-1));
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
      assumes *pos < oidLen && mibOidDecodeLength(oid,oidLen,*pos) == 0;
      assigns *value \from oid[*pos..*pos+mibOidDecodeReadCount(oid,oidLen,*pos)-1],indirect:value,indirect:pos,indirect:*pos,indirect:oidLen,indirect:oid,indirect:oid[*pos..*pos+mibOidDecodeReadCount(oid,oidLen,*pos)-1];
      assigns \result \from indirect:pos,indirect:*pos,indirect:oidLen,indirect:oid,indirect:oid[*pos..*pos+mibOidDecodeReadCount(oid,oidLen,*pos)-1],indirect:value;
      ensures \result == ERROR_INVALID_SYNTAX;
      ensures *pos == \old(*pos);
   behavior decoded:
      assumes mibOidDecodeLength(oid,oidLen,*pos) > 0;
      assigns pos[0..(mibOidDecodeLength(oid,oidLen,*pos)>0 ? 0 : -1)] \from *pos,oid[*pos..*pos+mibOidDecodeReadCount(oid,oidLen,*pos)-1],indirect:pos,indirect:oid,indirect:oidLen,indirect:*pos,indirect:oid[*pos..*pos+mibOidDecodeReadCount(oid,oidLen,*pos)-1],indirect:value;
      assigns *value \from oid[*pos..*pos+mibOidDecodeReadCount(oid,oidLen,*pos)-1],indirect:value,indirect:pos,indirect:*pos,indirect:oidLen,indirect:oid,indirect:oid[*pos..*pos+mibOidDecodeReadCount(oid,oidLen,*pos)-1];
      assigns \result \from indirect:pos,indirect:*pos,indirect:oidLen,indirect:oid,indirect:oid[*pos..*pos+mibOidDecodeReadCount(oid,oidLen,*pos)-1],indirect:value;
      ensures \result == NO_ERROR;
      ensures *pos == \old(*pos) + \old(mibOidDecodeLength(oid,oidLen,*pos));
      ensures \initialized(pos);
      ensures *value == \old(mibOidDecodePrefix(oid,*pos,mibOidDecodeLength(oid,oidLen,*pos)));
      ensures \initialized(value);
   complete behaviors;
   disjoint behaviors;
*/
error_t mibDecodeUnsigned32(const uint8_t *oid, size_t oidLen, size_t *pos,
   uint32_t *value)
{
   //Decode instance identifier
   return oidDecodeSubIdentifier(oid, oidLen, pos, value);
}


/**
 * @brief Encode instance identifier (string)
 * @param[in] oid Pointer to the object identifier
 * @param[in] maxOidLen Maximum number of bytes the OID can hold
 * @param[in,out] pos Offset where to write the instance identifier
 * @param[in] string NULL-terminated string
 * @param[in] implied Specifies whether the index is preceded by the IMPLIED keyword
 * @return Error code
 **/

/*@
   requires valid_read_string(string);
   requires \initialized(string+(0..strlen(string)));
   requires (!implied || strlen(string)>0) ==> \valid_read(pos);
   requires (!implied || strlen(string)>0) ==> \initialized(pos);
   terminates strlen(string) <= UINT_MAX || (!implied &&
      (size_t)(*pos+mibOidSubIdLength((uint32_t)(strlen(string)))) > maxOidLen);
   exits \false;
   assigns \result, pos[0..((!implied || strlen(string)>0) ? 0 : -1)],
      oid[0..((!implied || strlen(string)>0) ? (integer)maxOidLen : 0)-1];
   ensures \result==NO_ERROR || \result==ERROR_BUFFER_OVERFLOW;
   behavior empty_implied:
      assumes implied && strlen(string)==0;
      assigns \result \from indirect:string,indirect:string[0..strlen(string)],indirect:implied;
      ensures \result==NO_ERROR;
*/
error_t mibEncodeString(uint8_t *oid, size_t maxOidLen, size_t *pos,
   const char_t *string, bool_t implied)
{
   //Encode string
   return mibEncodeOctetString(oid, maxOidLen, pos, (const uint8_t *) string,
      osStrlen(string), implied);
}


/**
 * @brief Decode instance identifier (string)
 * @param[in] oid Pointer to the object identifier
 * @param[in] oidLen Length of the OID, in bytes
 * @param[in,out] pos Offset where to read the instance identifier
 * @param[out] string NULL-terminated string
 * @param[in] maxStringLen Maximum number of characters the string can hold
 * @param[in] implied Specifies whether the index is preceded by the IMPLIED keyword
 * @return Error code
 **/

/*@
   requires \valid_read(pos);
   requires \initialized(pos);
   terminates !implied || maxStringLen <= UINT_MAX || *pos >= oidLen;
   exits \false;
   assigns \result, *pos, string[0..(maxStringLen < UINT_MAX ? maxStringLen : UINT_MAX)];
   ensures \result == NO_ERROR ==> \exists integer k; 0<=k<=maxStringLen && k<=UINT_MAX && string[k]==0;
*/
error_t mibDecodeString(const uint8_t *oid, size_t oidLen, size_t *pos,
   char_t *string, size_t maxStringLen, bool_t implied)
{
   error_t error;
   size_t stringLen;

   //Decode string
   error = mibDecodeOctetString(oid, oidLen, pos, (uint8_t *) string,
      maxStringLen, &stringLen, implied);

   //Check status code
   if(!error)
   {
      //Properly terminate the string with a NULL character
      string[stringLen] = '\0';
   }

   //Return status code
   return error;
}


/**
 * @brief Encode instance identifier (octet string)
 * @param[in] oid Pointer to the object identifier
 * @param[in] maxOidLen Maximum number of bytes the OID can hold
 * @param[in,out] pos Offset where to write the instance identifier
 * @param[in] data Pointer to the octet string
 * @param[in] dataLen Length of the octet string, in bytes
 * @param[in] implied Specifies whether the index is preceded by the IMPLIED keyword
 * @return Error code
 **/

/*@
   requires (!implied || dataLen>0) ==> \valid_read(pos);
   requires (!implied || dataLen>0) ==> \initialized(pos);
   terminates dataLen <= UINT_MAX || (!implied &&
      (size_t)(*pos+mibOidSubIdLength((uint32_t)(dataLen))) > maxOidLen);
   exits \false;
   assigns \result, pos[0..((!implied || dataLen>0) ? 0 : -1)],
      oid[0..((!implied || dataLen>0) ? (integer)maxOidLen : 0)-1];
   ensures \result==NO_ERROR || \result==ERROR_BUFFER_OVERFLOW;
   behavior empty_implied:
      assumes implied && dataLen==0;
      assigns \result \from indirect:dataLen,indirect:implied;
      ensures \result==NO_ERROR;
*/
error_t mibEncodeOctetString(uint8_t *oid, size_t maxOidLen, size_t *pos,
   const uint8_t *data, size_t dataLen, bool_t implied)
{
   error_t error;
   uint_t i;

   //Check whether the index is preceded by the IMPLIED keyword
   if(!implied)
   {
      //Encode the length of the octet string
      error = oidEncodeSubIdentifier(oid, maxOidLen, pos, dataLen);
      //Any error to report?
      if(error)
      {
         return error;
      }
   }

   //Encode the octet string
   /*@
      loop invariant 0<=i<=dataLen;
      loop assigns i,error,pos[0..(dataLen>0 ? 0 : -1)],
         oid[0..(dataLen>0 ? (integer)maxOidLen : 0)-1];
      loop variant dataLen-i;
   */
   for(i = 0; i < dataLen; i++)
   {
      //Encode the current byte
      error = oidEncodeSubIdentifier(oid, maxOidLen, pos, data[i]);
      //Any error to report?
      if(error)
      {
         return error;
      }
   }

   //Successful processing
   return NO_ERROR;
}


/**
 * @brief Decode instance identifier (octet string)
 * @param[in] oid Pointer to the object identifier
 * @param[in] oidLen Length of the OID, in bytes
 * @param[in,out] pos Offset where to read the instance identifier
 * @param[out] data Buffer where to store the octet string
 * @param[in] maxDataLen Maximum number of bytes the buffer can hold
 * @param[out] dataLen Length of the octet string, in bytes
 * @param[in] implied Specifies whether the index is preceded by the IMPLIED keyword
 * @return Error code
 **/

/*@
   requires \valid_read(pos);
   requires \initialized(pos);
   terminates !implied || maxDataLen <= UINT_MAX || *pos >= oidLen;
   exits \false;
   assigns \result, *pos, data[0..(maxDataLen < (integer)UINT_MAX+1 ? maxDataLen : (integer)UINT_MAX+1)-1], *dataLen;
   ensures \result == NO_ERROR ==> \initialized(dataLen);
   ensures \result == NO_ERROR ==> *dataLen <= maxDataLen && *dataLen <= UINT_MAX;
*/
error_t mibDecodeOctetString(const uint8_t *oid, size_t oidLen, size_t *pos,
   uint8_t *data, size_t maxDataLen, size_t *dataLen, bool_t implied)
{
   error_t error;
   uint_t i;
   uint32_t n;
   uint32_t value;

   //Check whether the index is preceded by the IMPLIED keyword
   if(!implied)
   {
      //Decode the length of the octet string
      error = oidDecodeSubIdentifier(oid, oidLen, pos, &n);
      //Any error to report?
      if(error)
      {
         return error;
      }
   }

   //Decode the octet string
   /*@
      loop invariant implied && \at(*pos,Pre)>=oidLen ==> i==0 && *pos==\at(*pos,Pre);
      loop invariant i <= maxDataLen;
      loop invariant !implied ==> \initialized(&n);
      loop invariant !implied ==> i <= n;
      loop assigns i, error, value, *pos,
         data[0..(maxDataLen < (integer)UINT_MAX+1 ? maxDataLen : (integer)UINT_MAX+1)-1];
      loop variant (!implied ? (integer)n : (integer)maxDataLen)+1-i;
   */
   for(i = 0; ; i++)
   {
      //Check whether the index is preceded by the IMPLIED keyword
      if(!implied)
      {
         //Check loop condition
         if(i >= n)
         {
            break;
         }
      }
      else
      {
         //Check loop condition
         if(*pos >= oidLen)
         {
            break;
         }
      }

      //Decode the current sub-identifier
      error = oidDecodeSubIdentifier(oid, oidLen, pos, &value);
      //Invalid sub-identifier?
      if(error)
      {
         return error;
      }

      //Each byte of the octet string must be in the range 0-255
      if(value > UINT8_MAX)
      {
         return ERROR_INSTANCE_NOT_FOUND;
      }

      //Ensure the output buffer is large enough to hold of the octet string
      if(i >= maxDataLen)
      {
         return ERROR_INSTANCE_NOT_FOUND;
      }

      //Save the current byte
      data[i] = (uint8_t) value;
   }

   //Return the length of the octet string
   *dataLen = i;

   //Successful processing
   return NO_ERROR;
}


/**
 * @brief Encode instance identifier (object identifier)
 * @param[in] oid Pointer to the object identifier
 * @param[in] maxOidLen Maximum number of bytes the OID can hold
 * @param[in,out] pos Offset where to write the instance identifier
 * @param[in] objectId Object identifier to be encoded
 * @param[in] objectIdLen Length of the object identifier, in bytes
 * @param[in] implied Specifies whether the index is preceded by the IMPLIED keyword
 * @return Error code
 **/

/*@
   requires implied && objectIdLen>0 ==> \valid_read(objectId);
   requires implied && objectIdLen>0 ==> \initialized(objectId);
   requires (implied && objectIdLen>0 || !implied && objectIdLen<=1) ==> \valid_read(pos);
   requires (implied && objectIdLen>0 || !implied && objectIdLen<=1) ==> \initialized(pos);
   terminates \true;
   exits \false;
   assigns \result, pos[0..(!implied || objectIdLen>0 ? 0 : -1)],
      oid[0..(!implied || objectIdLen>0 ? (integer)maxOidLen : 0)-1];
   ensures \result==NO_ERROR || \result==ERROR_BUFFER_OVERFLOW ||
      \result==ERROR_INVALID_SYNTAX || \result==ERROR_INSTANCE_NOT_FOUND;
   behavior empty_implied:
      assumes implied && objectIdLen==0;
      assigns \result \from indirect:implied,indirect:objectIdLen;
      ensures \result==NO_ERROR;
*/
error_t mibEncodeObjectIdentifier(uint8_t *oid, size_t maxOidLen, size_t *pos,
   const uint8_t *objectId, size_t objectIdLen, bool_t implied)
{
   error_t error;
   uint32_t n;
   uint32_t value;
   size_t objectIdPos;

   //Check whether the index is preceded by the IMPLIED keyword
   if(!implied)
   {
      //Check the length of the object identifier
      if(objectIdLen > 0)
      {
         //Calculate the number of sub-identifiers in the value
         /*@
            loop invariant 1<=objectIdPos<=objectIdLen;
            loop invariant \initialized(&objectIdPos);
            loop assigns n,objectIdPos,error,value;
            loop variant objectIdLen-objectIdPos;
         */
         for(n = 2, objectIdPos = 1; objectIdPos < objectIdLen; n++)
         {
            //Decode the current sub-identifier
            error = oidDecodeSubIdentifier(objectId, objectIdLen,
               &objectIdPos, &value);
            //Invalid sub-identifier?
            if(error)
            {
               return error;
            }
         }
      }
      else
      {
         n = 0;
      }

      //Encode the number of sub-identifiers in the value
      error = oidEncodeSubIdentifier(oid, maxOidLen, pos, n);
      //Any error to report?
      if(error)
      {
         return error;
      }
   }

   //Check the length of the object identifier
   if(objectIdLen > 0)
   {
      //Encode the first sub-identifier
      error = oidEncodeSubIdentifier(oid, maxOidLen, pos, objectId[0] / 40);
      //Any error to report?
      if(error)
      {
         return error;
      }

      //Encode the second sub-identifier
      error = oidEncodeSubIdentifier(oid, maxOidLen, pos, objectId[0] % 40);
      //Any error to report?
      if(error)
      {
         return error;
      }

      //Sanity check
      if((*pos + objectIdLen - 1) > maxOidLen)
      {
         return ERROR_BUFFER_OVERFLOW;
      }

      //Encode the rest of the object identifier
      osMemcpy(oid + *pos, objectId + 1, objectIdLen - 1);

      //Update offset value
      *pos += objectIdLen - 1;
   }

   //Successful processing
   return NO_ERROR;
}


/**
 * @brief Decode instance identifier (object identifier)
 * @param[in] oid Pointer to the object identifier
 * @param[in] oidLen Length of the OID, in bytes
 * @param[in,out] pos Offset where to read the instance identifier
 * @param[out] objectId Buffer where to store the object identifier
 * @param[in] maxObjectIdLen Maximum number of bytes the buffer can hold
 * @param[out] objectIdLen Length of the object identifier, in bytes
 * @param[in] implied Specifies whether the index is preceded by the IMPLIED keyword
 * @return Error code
 **/

/*@
   requires \valid(objectIdLen);
   requires \valid_read(pos);
   //Cursor initialization can be supplied by the initial output-length store
   //when pos aliases objectIdLen; complete reached-read requirements remain open.
   terminates !implied || oidLen==0;
   exits \false;
   assigns \result, *pos, *objectIdLen, objectId[0..(integer)maxObjectIdLen-1];
   ensures \initialized(objectIdLen);
   ensures \result==NO_ERROR || \result==ERROR_BUFFER_OVERFLOW ||
      \result==ERROR_INVALID_SYNTAX || \result==ERROR_INSTANCE_NOT_FOUND;
*/
error_t mibDecodeObjectIdentifier(const uint8_t *oid, size_t oidLen, size_t *pos,
   uint8_t *objectId, size_t maxObjectIdLen, size_t *objectIdLen, bool_t implied)
{
   error_t error;
   uint32_t i;
   uint32_t n;
   uint32_t value;

   //Length of the object identifier, in bytes
   *objectIdLen = 0;

   //Check whether the index is preceded by the IMPLIED keyword
   if(!implied)
   {
      //Decode the number of sub-identifiers in the value
      error = oidDecodeSubIdentifier(oid, oidLen, pos, &n);
      //Invalid sub-identifier?
      if(error)
      {
         return error;
      }
   }

   //Decode object identifier
   /*@
      loop invariant !implied ==> \initialized(&n);
      loop invariant !implied ==> i<=n;
      loop invariant implied && oidLen==0 ==> i==0;
      loop invariant \initialized(objectIdLen);
      loop assigns i,error,value,*pos,*objectIdLen,
         objectId[0..(integer)maxObjectIdLen-1];
      loop variant (!implied ? (integer)n : 0)-i;
   */
   for(i = 0; ; i++)
   {
      //Check whether the index is preceded by the IMPLIED keyword
      if(!implied)
      {
         //Check loop condition
         if(i >= n)
         {
            break;
         }
      }
      else
      {
         //Check loop condition
         if(*pos >= oidLen)
         {
            break;
         }
      }

      //Decode the current sub-identifier
      error = oidDecodeSubIdentifier(oid, oidLen, pos, &value);
      //Invalid sub-identifier?
      if(error)
      {
         return error;
      }

      //First node?
      if(i == 0)
      {
         //Check the value of the first sub-identifier
         if(value > 6)
         {
            return ERROR_INVALID_SYNTAX;
         }

         //Check the length of the output buffer
         if(maxObjectIdLen == 0)
         {
            return ERROR_BUFFER_OVERFLOW;
         }

         //Encode the first sub-identifier
         objectId[0] = value * 40;
         //Prepare to decode the next node
         *objectIdLen = 1;
      }
      //Second node?
      else if(i == 1)
      {
         //Check the value of the second sub-identifier
         if(value > 39)
         {
            return ERROR_INVALID_SYNTAX;
         }

         //Check the length of the output buffer
         if(maxObjectIdLen == 0)
         {
            return ERROR_BUFFER_OVERFLOW;
         }

         //Encode the second sub-identifier
         objectId[0] |= value;
         //Prepare to decode the next node
         *objectIdLen = 1;
      }
      else
      {
         //Encode the current sub-identifier
         error = oidEncodeSubIdentifier(objectId, maxObjectIdLen,
            objectIdLen, value);
         //Invalid sub-identifier?
         if(error)
         {
            return error;
         }
      }
   }

   //Successful processing
   return NO_ERROR;
}


/**
 * @brief Encode instance identifier (port number)
 * @param[in] oid Pointer to the object identifier
 * @param[in] maxOidLen Maximum number of bytes the OID can hold
 * @param[in,out] pos Offset where to write the instance identifier
 * @param[in] port Port number
 * @return Error code
 **/

/*@
   requires \valid_read(pos);
   requires \initialized(pos);
   requires (size_t)(*pos + mibOidSubIdLength(port)) <= maxOidLen ==> *pos <= SIZE_MAX - mibOidSubIdLength(port);
   requires (size_t)(*pos + mibOidSubIdLength(port)) <= maxOidLen ==> \valid(pos);
   requires (size_t)(*pos + mibOidSubIdLength(port)) <= maxOidLen ==> \valid(oid + (*pos .. *pos+mibOidSubIdLength(port)-1));
   requires (size_t)(*pos + mibOidSubIdLength(port)) <= maxOidLen ==> \separated(pos,oid + (*pos .. *pos+mibOidSubIdLength(port)-1));
   terminates \true;
   exits \false;
   behavior overflow:
      assumes (size_t)(*pos + mibOidSubIdLength(port)) > maxOidLen;
      assigns \result \from indirect:pos,indirect:*pos,indirect:maxOidLen,indirect:port;
      ensures \result == ERROR_BUFFER_OVERFLOW;
   behavior encoded:
      assumes (size_t)(*pos + mibOidSubIdLength(port)) <= maxOidLen;
      assigns *pos \from *pos,indirect:*pos,indirect:pos,port,indirect:port,indirect:maxOidLen;
      assigns oid[*pos .. *pos+mibOidSubIdLength(port)-1] \from port,indirect:port,indirect:oid,indirect:pos,indirect:*pos,indirect:maxOidLen;
      assigns \result \from indirect:pos,indirect:*pos,indirect:maxOidLen,indirect:port;
      ensures \result == NO_ERROR;
      ensures *pos == \old(*pos) + mibOidSubIdLength(\old(port));
      ensures \initialized(pos);
      ensures \initialized(oid + (\old(*pos) .. *pos-1));
      ensures \forall integer k; 0 <= k < mibOidSubIdLength(\old(port)) ==>
         oid[\old(*pos)+k] == (((\old(port) >> (7*(mibOidSubIdLength(\old(port))-k-1))) & 127) |
            (k+1 < mibOidSubIdLength(\old(port)) ? 128 : 0));
   complete behaviors;
   disjoint behaviors;
*/
error_t mibEncodePort(uint8_t *oid, size_t maxOidLen, size_t *pos,
   uint16_t port)
{
   //Encode instance identifier
   return oidEncodeSubIdentifier(oid, maxOidLen, pos, port);
}


/**
 * @brief Decode instance identifier (port number)
 * @param[in] oid Pointer to the object identifier
 * @param[in] oidLen Length of the OID, in bytes
 * @param[in,out] pos Offset where to read the instance identifier
 * @param[out] port Port number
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
   requires mibOidDecodeLength(oid,oidLen,*pos) > 0 ==> \valid(pos);
   requires (mibOidDecodeLength(oid,oidLen,*pos) > 0 && mibOidDecodePrefix(oid,*pos,mibOidDecodeLength(oid,oidLen,*pos)) <= 65535) ==> \valid(port);
   requires (mibOidDecodeLength(oid,oidLen,*pos) > 0 && mibOidDecodePrefix(oid,*pos,mibOidDecodeLength(oid,oidLen,*pos)) <= 65535) ==> \separated(pos,port);
   terminates \true;
   exits \false;
   behavior empty:
      assumes *pos >= oidLen;
      assigns \result \from indirect:pos,indirect:*pos,indirect:oidLen;
      ensures \result == ERROR_INSTANCE_NOT_FOUND;
      ensures *pos == \old(*pos);
   behavior malformed:
      assumes *pos < oidLen && mibOidDecodeLength(oid,oidLen,*pos) == 0;
      assigns \result \from indirect:pos,indirect:*pos,indirect:oidLen,indirect:oid,indirect:oid[*pos..*pos+mibOidDecodeReadCount(oid,oidLen,*pos)-1];
      ensures \result == ERROR_INVALID_SYNTAX;
      ensures *pos == \old(*pos);
   behavior too_large:
      assumes mibOidDecodeLength(oid,oidLen,*pos) > 0 && mibOidDecodePrefix(oid,*pos,mibOidDecodeLength(oid,oidLen,*pos)) > 65535;
      assigns pos[0..(mibOidDecodeLength(oid,oidLen,*pos)>0 ? 0 : -1)] \from *pos,oid[*pos..*pos+mibOidDecodeReadCount(oid,oidLen,*pos)-1],indirect:pos,indirect:oid,indirect:oidLen,indirect:*pos,indirect:oid[*pos..*pos+mibOidDecodeReadCount(oid,oidLen,*pos)-1];
      assigns \result \from indirect:pos,indirect:*pos,indirect:oidLen,indirect:oid,indirect:oid[*pos..*pos+mibOidDecodeReadCount(oid,oidLen,*pos)-1];
      ensures \result == ERROR_INSTANCE_NOT_FOUND;
      ensures *pos == \old(*pos) + \old(mibOidDecodeLength(oid,oidLen,*pos));
      ensures \initialized(pos);
   behavior decoded:
      assumes mibOidDecodeLength(oid,oidLen,*pos) > 0 && mibOidDecodePrefix(oid,*pos,mibOidDecodeLength(oid,oidLen,*pos)) <= 65535;
      assigns pos[0..(mibOidDecodeLength(oid,oidLen,*pos)>0 ? 0 : -1)] \from *pos,oid[*pos..*pos+mibOidDecodeReadCount(oid,oidLen,*pos)-1],indirect:pos,indirect:oid,indirect:oidLen,indirect:*pos,indirect:oid[*pos..*pos+mibOidDecodeReadCount(oid,oidLen,*pos)-1];
      assigns port[0..((mibOidDecodeLength(oid,oidLen,*pos) > 0 && mibOidDecodePrefix(oid,*pos,mibOidDecodeLength(oid,oidLen,*pos)) <= 65535) ? 0 : -1)] \from oid[*pos..*pos+mibOidDecodeReadCount(oid,oidLen,*pos)-1],indirect:port,indirect:pos,indirect:*pos,indirect:oidLen,indirect:oid,indirect:oid[*pos..*pos+mibOidDecodeReadCount(oid,oidLen,*pos)-1];
      assigns \result \from indirect:pos,indirect:*pos,indirect:oidLen,indirect:oid,indirect:oid[*pos..*pos+mibOidDecodeReadCount(oid,oidLen,*pos)-1];
      ensures \result == NO_ERROR;
      ensures *pos == \old(*pos) + \old(mibOidDecodeLength(oid,oidLen,*pos));
      ensures \initialized(pos);
      ensures *port == \old(mibOidDecodePrefix(oid,*pos,mibOidDecodeLength(oid,oidLen,*pos)));
      ensures \initialized(port);
   complete behaviors;
   disjoint behaviors;
*/
error_t mibDecodePort(const uint8_t *oid, size_t oidLen, size_t *pos,
   uint16_t *port)
{
   error_t error;
   uint32_t value;

   //Decode instance identifier
   error = oidDecodeSubIdentifier(oid, oidLen, pos, &value);
   //Invalid sub-identifier?
   if(error)
   {
      return error;
   }

   //Port number must be in range 0-65535
   if(value > 65535)
   {
      return ERROR_INSTANCE_NOT_FOUND;
   }

   //Save port number
   *port = value;

   //Successful processing
   return NO_ERROR;
}


/**
 * @brief Encode instance identifier (MAC address)
 * @param[in] oid Pointer to the object identifier
 * @param[in] maxOidLen Maximum number of bytes the OID can hold
 * @param[in,out] pos Offset where to write the instance identifier
 * @param[in] macAddr MAC address
 * @return Error code
 **/

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t mibEncodeMacAddr(uint8_t *oid, size_t maxOidLen, size_t *pos,
   const MacAddr *macAddr)
{
   error_t error;
   uint_t i;

   //The address is encoded as 6 subsequent sub-identifiers
   for(i = 0; i < sizeof(MacAddr); i++)
   {
      //Encode the current byte
      error = oidEncodeSubIdentifier(oid, maxOidLen, pos, macAddr->b[i]);
      //Any error to report?
      if(error)
      {
         return error;
      }
   }

   //Successful processing
   return NO_ERROR;
}


/**
 * @brief Decode instance identifier (MAC address)
 * @param[in] oid Pointer to the object identifier
 * @param[in] oidLen Length of the OID, in bytes
 * @param[in,out] pos Offset where to read the instance identifier
 * @param[out] macAddr MAC address
 * @return Error code
 **/

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t mibDecodeMacAddr(const uint8_t *oid, size_t oidLen, size_t *pos,
   MacAddr *macAddr)
{
   error_t error;
   uint_t i;
   uint32_t value;

   //The address is encoded as 6 subsequent sub-identifiers
   for(i = 0; i < sizeof(MacAddr); i++)
   {
      //Decode the current sub-identifier
      error = oidDecodeSubIdentifier(oid, oidLen, pos, &value);
      //Invalid sub-identifier?
      if(error)
      {
         return error;
      }

      //Each byte of the MAC address must be in the range 0-255
      if(value > 255)
      {
         return ERROR_INSTANCE_NOT_FOUND;
      }

      //Save the current byte
      macAddr->b[i] = value & 0xFF;
   }

   //Successful processing
   return NO_ERROR;
}


/**
 * @brief Encode instance identifier (physical address)
 * @param[in] oid Pointer to the object identifier
 * @param[in] maxOidLen Maximum number of bytes the OID can hold
 * @param[in,out] pos Offset where to write the instance identifier
 * @param[in] macAddr MAC address
 * @return Error code
 **/

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t mibEncodePhysAddr(uint8_t *oid, size_t maxOidLen, size_t *pos,
   const MacAddr *macAddr)
{
   error_t error;

   //Encode the length of the octet string
   error = oidEncodeSubIdentifier(oid, maxOidLen, pos, sizeof(MacAddr));

   //Check status code
   if(!error)
   {
      //The address is encoded as 6 subsequent sub-identifiers
      error = mibEncodeMacAddr(oid, maxOidLen, pos, macAddr);
   }

   //Return status code
   return error;
}


/**
 * @brief Decode instance identifier (physical address)
 * @param[in] oid Pointer to the object identifier
 * @param[in] oidLen Length of the OID, in bytes
 * @param[in,out] pos Offset where to read the instance identifier
 * @param[out] macAddr MAC address
 * @return Error code
 **/

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t mibDecodePhysAddr(const uint8_t *oid, size_t oidLen, size_t *pos,
   MacAddr *macAddr)
{
   error_t error;
   uint32_t length;

   //Decode the length of the octet string
   error = oidDecodeSubIdentifier(oid, oidLen, pos, &length);

   //Check status code
   if(!error)
   {
      //Make sure the length of the octet string is valid
      if(length == sizeof(MacAddr))
      {
         //The address is encoded as 6 subsequent sub-identifiers
         error = mibDecodeMacAddr(oid, oidLen, pos, macAddr);
      }
      else
      {
         //Report an error
         error = ERROR_INSTANCE_NOT_FOUND;
      }
   }

   //Return status code
   return error;
}


/**
 * @brief Encode instance identifier (IPv4 address)
 * @param[in] oid Pointer to the object identifier
 * @param[in] maxOidLen Maximum number of bytes the OID can hold
 * @param[in,out] pos Offset where to write the instance identifier
 * @param[in] ipAddr IPv4 address
 * @return Error code
 **/

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t mibEncodeIpv4Addr(uint8_t *oid, size_t maxOidLen, size_t *pos,
   Ipv4Addr ipAddr)
{
   error_t error;
   uint_t i;
   uint8_t *p;

   //Cast the IPv4 address as a byte array
   p = (uint8_t *) &ipAddr;

   //The address is encoded as 4 subsequent sub-identifiers
   for(i = 0; i < sizeof(Ipv4Addr); i++)
   {
      //Encode the current byte
      error = oidEncodeSubIdentifier(oid, maxOidLen, pos, p[i]);
      //Any error to report?
      if(error)
      {
         return error;
      }
   }

   //Successful processing
   return NO_ERROR;
}


/**
 * @brief Decode instance identifier (IPv4 address)
 * @param[in] oid Pointer to the object identifier
 * @param[in] oidLen Length of the OID, in bytes
 * @param[in,out] pos Offset where to read the instance identifier
 * @param[out] ipAddr IPv4 address
 * @return Error code
 **/

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t mibDecodeIpv4Addr(const uint8_t *oid, size_t oidLen, size_t *pos,
   Ipv4Addr *ipAddr)
{
   error_t error;
   uint_t i;
   uint32_t value;
   uint8_t *p;

   //Cast the IPv4 address as a byte array
   p = (uint8_t *) ipAddr;

   //The address is encoded as 4 subsequent sub-identifiers
   for(i = 0; i < sizeof(Ipv4Addr); i++)
   {
      //Decode the current sub-identifier
      error = oidDecodeSubIdentifier(oid, oidLen, pos, &value);
      //Invalid sub-identifier?
      if(error)
      {
         return error;
      }

      //Each byte of the IPv4 address must be in the range 0-255
      if(value > 255)
      {
         return ERROR_INSTANCE_NOT_FOUND;
      }

      //Save the current byte
      p[i] = value & 0xFF;
   }

   //Successful processing
   return NO_ERROR;
}


/**
 * @brief Encode instance identifier (IPv6 address)
 * @param[in] oid Pointer to the object identifier
 * @param[in] maxOidLen Maximum number of bytes the OID can hold
 * @param[in,out] pos Offset where to write the instance identifier
 * @param[in] ipAddr IPv6 address
 * @return Error code
 **/

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t mibEncodeIpv6Addr(uint8_t *oid, size_t maxOidLen, size_t *pos,
   const Ipv6Addr *ipAddr)
{
   error_t error;
   uint_t i;

   //The address is encoded as 16 subsequent sub-identifiers
   for(i = 0; i < sizeof(Ipv6Addr); i++)
   {
      //Encode the current byte
      error = oidEncodeSubIdentifier(oid, maxOidLen, pos, ipAddr->b[i]);
      //Any error to report?
      if(error)
      {
         return error;
      }
   }

   //Successful processing
   return NO_ERROR;
}


/**
 * @brief Decode instance identifier (IPv6 address)
 * @param[in] oid Pointer to the object identifier
 * @param[in] oidLen Length of the OID, in bytes
 * @param[in,out] pos Offset where to read the instance identifier
 * @param[out] ipAddr IPv6 address
 * @return Error code
 **/

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t mibDecodeIpv6Addr(const uint8_t *oid, size_t oidLen, size_t *pos,
   Ipv6Addr *ipAddr)
{
   error_t error;
   uint_t i;
   uint32_t value;

   //The address is encoded as 16 subsequent sub-identifiers
   for(i = 0; i < sizeof(Ipv6Addr); i++)
   {
      //Decode the current sub-identifier
      error = oidDecodeSubIdentifier(oid, oidLen, pos, &value);
      //Invalid sub-identifier?
      if(error)
      {
         return error;
      }

      //Each byte of the IPv6 address must be in the range 0-255
      if(value > 255)
      {
         return ERROR_INSTANCE_NOT_FOUND;
      }

      //Save the current byte
      ipAddr->b[i] = value & 0xFF;
   }

   //Successful processing
   return NO_ERROR;
}


/**
 * @brief Encode instance identifier (IP address)
 * @param[in] oid Pointer to the object identifier
 * @param[in] maxOidLen Maximum number of bytes the OID can hold
 * @param[in,out] pos Offset where to write the instance identifier
 * @param[in] ipAddr IP address
 * @return Error code
 **/

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t mibEncodeIpAddr(uint8_t *oid, size_t maxOidLen, size_t *pos,
   const IpAddr *ipAddr)
{
   error_t error;

#if (IPV4_SUPPORT == ENABLED)
   //IPv4 address?
   if(ipAddr->length == sizeof(Ipv4Addr))
   {
      //Encode address type (IPv4)
      error = oidEncodeSubIdentifier(oid, maxOidLen, pos, INET_ADDR_TYPE_IPV4);

      //Check status code
      if(!error)
      {
         //Encode the length of the octet string
         error = oidEncodeSubIdentifier(oid, maxOidLen, pos, sizeof(Ipv4Addr));
      }

      //Check status code
      if(!error)
      {
         //Encode IPv4 address
         error = mibEncodeIpv4Addr(oid, maxOidLen, pos, ipAddr->ipv4Addr);
      }
   }
   else
#endif
#if (IPV6_SUPPORT == ENABLED)
   //IPv6 address?
   if(ipAddr->length == sizeof(Ipv6Addr))
   {
      //Encode address type (IPv6)
      error = oidEncodeSubIdentifier(oid, maxOidLen, pos, INET_ADDR_TYPE_IPV6);

      //Check status code
      if(!error)
      {
         //Encode the length of the octet string
         error = oidEncodeSubIdentifier(oid, maxOidLen, pos, sizeof(Ipv6Addr));
      }

      //Check status code
      if(!error)
      {
         //Encode IPv6 address
         error = mibEncodeIpv6Addr(oid, maxOidLen, pos, &ipAddr->ipv6Addr);
      }
   }
   else
#endif
   //Unknown address?
   {
      //Encode address type (unknown)
      error = oidEncodeSubIdentifier(oid, maxOidLen, pos, INET_ADDR_TYPE_UNKNOWN);

      //Check status code
      if(!error)
      {
         //The unknown address is a zero-length octet string
         error = oidEncodeSubIdentifier(oid, maxOidLen, pos, 0);
      }
   }

   //Return status code
   return error;
}


/**
 * @brief Decode instance identifier (IP address)
 * @param[in] oid Pointer to the object identifier
 * @param[in] oidLen Length of the OID, in bytes
 * @param[in,out] pos Offset where to read the instance identifier
 * @param[out] ipAddr IP address
 * @return Error code
 **/

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t mibDecodeIpAddr(const uint8_t *oid, size_t oidLen, size_t *pos,
   IpAddr *ipAddr)
{
   error_t error;
   uint32_t type;
   uint32_t length;

   //Decode address type
   error = oidDecodeSubIdentifier(oid, oidLen, pos, &type);

   //Check status code
   if(!error)
   {
      //Decode the length of the octet string
      error = oidDecodeSubIdentifier(oid, oidLen, pos, &length);
   }

   //Check status code
   if(!error)
   {
      //Unknown address?
      if(type == INET_ADDR_TYPE_UNKNOWN && length == 0)
      {
         //The unknown address is a zero-length octet string
         *ipAddr = IP_ADDR_ANY;
      }
#if (IPV4_SUPPORT == ENABLED)
      //IPv4 address?
      else if(type == INET_ADDR_TYPE_IPV4 && length == sizeof(Ipv4Addr))
      {
         //Save the length of the address
         ipAddr->length = sizeof(Ipv4Addr);

         //Decode IPv4 address
         error = mibDecodeIpv4Addr(oid, oidLen, pos, &ipAddr->ipv4Addr);
      }
#endif
#if (IPV6_SUPPORT == ENABLED)
      //IPv6 address?
      else if(type == INET_ADDR_TYPE_IPV6 && length == sizeof(Ipv6Addr))
      {
         //Save the length of the address
         ipAddr->length = sizeof(Ipv6Addr);

         //Decode IPv6 address
         error = mibDecodeIpv6Addr(oid, oidLen, pos, &ipAddr->ipv6Addr);
      }
#endif
      //Invalid address?
      else
      {
         //Report an error
         error = ERROR_INSTANCE_NOT_FOUND;
      }
   }

   //Return status code
   return error;
}


/**
 * @brief Compare MAC addresses
 * @param[in] macAddr1 First MAC address
 * @param[in] macAddr2 Second MAC address
 * @return Comparison result
 **/

/*@
   requires first_address: \valid_read(macAddr1);
   requires second_address: \valid_read(macAddr2);
   requires first_bytes: \initialized((const unsigned char *)macAddr1 + (0 .. sizeof(MacAddr) - 1));
   requires second_bytes: \initialized((const unsigned char *)macAddr2 + (0 .. sizeof(MacAddr) - 1));
   assigns \nothing;
*/
int_t mibCompMacAddr(const MacAddr *macAddr1, const MacAddr *macAddr2)
{
   //Return comparison result
   return osMemcmp(macAddr1, macAddr2, sizeof(MacAddr));
}


/**
 * @brief Compare IP addresses
 * @param[in] ipAddr1 First IP address
 * @param[in] ipAddr2 Second IP address
 * @return Comparison result
 **/

/*@
   requires \valid_read(&ipAddr1->length);
   requires \valid_read(&ipAddr2->length);
   requires \initialized(&ipAddr1->length);
   requires \initialized(&ipAddr2->length);
   requires ipAddr1->length == ipAddr2->length && ipAddr1->length > 0 ==> \valid_read((const char *)ipAddr1 + (sizeof(size_t) .. sizeof(size_t) + (integer)ipAddr1->length - 1));
   requires ipAddr1->length == ipAddr2->length && ipAddr1->length > 0 ==> \initialized((const char *)ipAddr1 + (sizeof(size_t) .. sizeof(size_t) + (integer)ipAddr1->length - 1));
   requires ipAddr1->length == ipAddr2->length && ipAddr1->length > 0 ==> \valid_read((const char *)ipAddr2 + (sizeof(size_t) .. sizeof(size_t) + (integer)ipAddr1->length - 1));
   requires ipAddr1->length == ipAddr2->length && ipAddr1->length > 0 ==> \initialized((const char *)ipAddr2 + (sizeof(size_t) .. sizeof(size_t) + (integer)ipAddr1->length - 1));
   terminates \true;
   exits \false;
   behavior less:
      assumes ipAddr1->length < ipAddr2->length;
      assigns \result \from indirect:ipAddr1,indirect:ipAddr2,indirect:ipAddr1->length,indirect:ipAddr2->length;
      ensures \result == -1;
   behavior greater:
      assumes ipAddr1->length > ipAddr2->length;
      assigns \result \from indirect:ipAddr1,indirect:ipAddr2,indirect:ipAddr1->length,indirect:ipAddr2->length;
      ensures \result == 1;
   behavior empty:
      assumes ipAddr1->length == 0 && ipAddr2->length == 0;
      assigns \result \from indirect:ipAddr1,indirect:ipAddr2,indirect:ipAddr1->length,indirect:ipAddr2->length;
      ensures \result == 0;
   behavior payload:
      assumes ipAddr1->length == ipAddr2->length && ipAddr1->length > 0;
      assigns \result \from indirect:ipAddr1,indirect:ipAddr2,indirect:ipAddr1->length,indirect:ipAddr2->length,
         ((const char *)ipAddr1)[sizeof(size_t) .. sizeof(size_t) + (integer)ipAddr1->length - 1],
         ((const char *)ipAddr2)[sizeof(size_t) .. sizeof(size_t) + (integer)ipAddr1->length - 1];
      ensures (\result == 0) <==> (\forall integer k; 0<=k<ipAddr1->length ==>
         ((const char *)ipAddr1)[sizeof(size_t)+k] == ((const char *)ipAddr2)[sizeof(size_t)+k]);
   complete behaviors;
   disjoint behaviors;
*/
int_t mibCompIpAddr(const IpAddr *ipAddr1, const IpAddr *ipAddr2)
{
   int_t res;

   //Compare length fields
   if(ipAddr1->length < ipAddr2->length)
   {
      res = -1;
   }
   else if(ipAddr1->length > ipAddr2->length)
   {
      res = 1;
   }
   else if(ipAddr1->length == 0)
   {
      res = 0;
   }
   else
   {
      //Compare IP addresses
      res = osMemcmp((uint8_t *) ipAddr1 + sizeof(size_t),
         (uint8_t *) ipAddr2 + sizeof(size_t), ipAddr1->length);
   }

   //Return comparison result
   return res;
}


/**
 * @brief Test and increment spin lock
 * @param[in,out] spinLock Pointer to the spin lock
 * @param[in] value New value supplied via the management protocol
 * @param[in] commit This flag indicates the current phase (validation phase
 *   or write phase if the validation was successful)
 * @return Comparison result
 **/

/*@
   requires writable_counter: \valid(spinLock);
   requires initialized_counter: \initialized(spinLock);
   terminates \true;
   exits \false;
   assigns *spinLock \from *spinLock,indirect:*spinLock,indirect:spinLock,indirect:value,indirect:commit;
   assigns \result \from indirect:spinLock,indirect:*spinLock,indirect:value;
   ensures \initialized(spinLock);
   ensures result: \result == (value == \old(*spinLock) ? NO_ERROR : ERROR_INCONSISTENT_VALUE);
   ensures unchanged: !commit || value != \old(*spinLock) ==> *spinLock == \old(*spinLock);
   ensures incremented: commit && value == \old(*spinLock) ==>
      *spinLock == (\old(*spinLock) < 0 || \old(*spinLock) == INT32_MAX ? 0 : \old(*spinLock) + 1);
*/
error_t mibTestAndIncSpinLock(int32_t *spinLock, int32_t value, bool_t commit)
{
   error_t error;

   //The new value supplied via the management protocol must precisely match
   //the value presently held by the instance
   if(value == *spinLock)
   {
      //Write phase?
      if(commit)
      {
         //Wrap the maximum value before incrementing to avoid signed overflow.
         //Negative values are normalized to zero, as before.
         if(*spinLock < 0 || *spinLock == INT32_MAX)
         {
            *spinLock = 0;
         }
         else
         {
            (*spinLock)++;
         }
      }

      //Successful operation
      error = NO_ERROR;
   }
   else
   {
      //The management protocol set operation fails with an error of
      //inconsistentValue
      error = ERROR_INCONSISTENT_VALUE;
   }

   //Return status code
   return error;
}
