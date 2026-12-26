/**
 * @file mib_common.h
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

#ifndef _MIB_COMMON_H
#define _MIB_COMMON_H

//Dependencies
#include "core/net.h"

//Maximum OID size
#ifndef MIB_MAX_OID_SIZE
   #define MIB_MAX_OID_SIZE 16
#elif (MIB_MAX_OID_SIZE < 1)
   #error MIB_MAX_OID_SIZE parameter is not valid
#endif

//Forward declaration of MibObject structure
struct _MibObject;
#define MibObject struct _MibObject

//C++ guard
#ifdef __cplusplus
extern "C" {
#endif


/**
 * @brief MIB object types
 **/

typedef enum
{
   MIB_TYPE_IP_ADDRESS        = 0,
   MIB_TYPE_COUNTER32         = 1,
   MIB_TYPE_GAUGE32           = 2,
   MIB_TYPE_UNSIGNED32        = 2,
   MIB_TYPE_TIME_TICKS        = 3,
   MIB_TYPE_OPAQUE            = 4,
   MIB_TYPE_COUNTER64         = 6
} MibType;


/**
 * @brief Access modes
 **/

typedef enum
{
   MIB_ACCESS_NONE        = 0,
   MIB_ACCESS_FOR_NOTIFY  = 1,
   MIB_ACCESS_WRITE_ONLY  = 2,
   MIB_ACCESS_READ_ONLY   = 3,
   MIB_ACCESS_READ_WRITE  = 4,
   MIB_ACCESS_READ_CREATE = 5
} MibAccess;


/**
 * @brief Truth value
 **/

typedef enum
{
   MIB_TRUTH_VALUE_TRUE  = 1,
   MIB_TRUTH_VALUE_FALSE = 2
} MibTruthValue;


/**
 * @brief Row status
 **/

typedef enum
{
   MIB_ROW_STATUS_UNUSED          = 0,
   MIB_ROW_STATUS_ACTIVE          = 1,
   MIB_ROW_STATUS_NOT_IN_SERVICE  = 2,
   MIB_ROW_STATUS_NOT_READY       = 3,
   MIB_ROW_STATUS_CREATE_AND_GO   = 4,
   MIB_ROW_STATUS_CREATE_AND_WAIT = 5,
   MIB_ROW_STATUS_DESTROY         = 6
} MibRowStatus;


/**
 * @brief Storage type
 **/

typedef enum
{
   MIB_STORAGE_TYPE_OTHER        = 1,
   MIB_STORAGE_TYPE_VOLATILE     = 2,
   MIB_STORAGE_TYPE_NON_VOLATILE = 3,
   MIB_STORAGE_TYPE_PERMANENT    = 4,
   MIB_STORAGE_TYPE_READ_ONLY    = 5
} MibStorageType;


/**
 * @brief Internet address types
 **/

typedef enum
{
   INET_ADDR_TYPE_UNKNOWN = 0,
   INET_ADDR_TYPE_IPV4    = 1,
   INET_ADDR_TYPE_IPV6    = 2,
   INET_ADDR_TYPE_IPV4Z   = 3,
   INET_ADDR_TYPE_IPV6Z   = 4,
   INET_ADDR_TYPE_DNS     = 16
} InetAddrType;


/**
 * @brief Internet address scope
 **/

typedef enum
{
   INET_SCOPE_TYPE_RESERVED           = 0,
   INET_SCOPE_TYPE_INTERFACE_LOCAL    = 1,
   INET_SCOPE_TYPE_LINK_LOCAL         = 2,
   INET_SCOPE_TYPE_SUBNET_LOCAL       = 3,
   INET_SCOPE_TYPE_ADMIN_LOCAL        = 4,
   INET_SCOPE_TYPE_SITE_LOCAL         = 5,
   INET_SCOPE_TYPE_ORGANIZATION_LOCAL = 8,
   INET_SCOPE_TYPE_GLOBAL             = 14
} InetScopeType;


/**
 * @brief IP protocol version
 **/

typedef enum
{
   INET_VERSION_UNKNOWN = 0,
   INET_VERSION_IPV4    = 1,
   INET_VERSION_IPV6    = 2
} InetVersion;


//CC-RX, CodeWarrior or Win32 compiler?
#if defined(__CCRX__)
   #pragma pack
#elif defined(__CWCC__) || defined(_WIN32)
   #pragma pack(push, 1)
#endif


/**
 * @brief Variant data type
 **/

typedef __packed_struct
{
   __packed_union
   {
      int32_t integer;
      uint8_t octetString[1];
      uint8_t oid[1];
      uint8_t ipAddr[4];
      uint32_t counter32;
      uint32_t gauge32;
      uint32_t unsigned32;
      uint32_t timeTicks;
      uint64_t counter64;
   };
} MibVariant;


//CC-RX, CodeWarrior or Win32 compiler?
#if defined(__CCRX__)
   #pragma unpack
#elif defined(__CWCC__) || defined(_WIN32)
   #pragma pack(pop)
#endif


/**
 * @brief Set object value
 **/

typedef error_t (*MibSetValue)(const MibObject *object, const uint8_t *oid,
   size_t oidLen, const MibVariant *value, size_t valueLen, bool_t commit);


/**
 * @brief Get object value
 **/

typedef error_t (*MibGetValue)(const MibObject *object, const uint8_t *oid,
   size_t oidLen, MibVariant *value, size_t *valueLen);


/**
 * @brief Get next object
 **/

typedef error_t (*MibGetNext)(const MibObject *object, const uint8_t *oid,
   size_t oidLen, uint8_t *nextOid, size_t *nextOidLen);


/**
 * @brief MIB object descriptor
 **/

struct _MibObject
{
   const char_t *name;
   uint8_t oid[MIB_MAX_OID_SIZE];
   size_t oidLen;
   uint_t objClass;
   uint_t objType;
   MibAccess access;
   void *value;
   size_t *valueLen;
   size_t valueSize;
   MibSetValue setValue;
   MibGetValue getValue;
   MibGetNext getNext;
};


/**
 * @brief MIB initialization
 **/

typedef error_t (*MibInit)(void);


/**
 * @brief Load MIB
 **/

typedef error_t (*MibLoad)(void *context);


/**
 * @brief Unload MIB
 **/

typedef void (*MibUnload)(void *context);


/**
 * @brief Lock MIB
 **/

typedef void (*MibLock)(void);


/**
 * @brief Unlock MIB
 **/

typedef void (*MibUnlock)(void);


/**
 * @brief MIB module
 **/

typedef struct
{
   const char_t *name;
   uint8_t oid[MIB_MAX_OID_SIZE];
   size_t oidLen;
   const MibObject *objects;
   uint_t numObjects;
   MibInit init;
   MibLoad load;
   MibUnload unload;
   MibLock lock;
   MibUnlock unlock;
} MibModule;


/*@
 logic integer mibOidDecodeReadCount{L}(uint8_t *o, integer len, integer s) =
   s >= len ? 0 : o[s] <= 128 ? 1 : s+1 >= len ? 1 : o[s+1] < 128 ? 2 :
   s+2 >= len ? 2 : o[s+2] < 128 ? 3 : s+3 >= len ? 3 : o[s+3] < 128 ? 4 :
   o[s] > 143 ? 4 : s+4 >= len ? 4 : 5;
 logic integer mibOidDecodeLength{L}(uint8_t *o, integer len, integer s) =
   mibOidDecodeReadCount(o,len,s)==0 ? 0 : o[s]==128 ? 0 :
   o[s+mibOidDecodeReadCount(o,len,s)-1] < 128 ? mibOidDecodeReadCount(o,len,s) : 0;
 logic integer mibOidDecodePrefix{L}(uint8_t *o, integer s, integer n) =
   n==1 ? (1 * (o[s+0] & 127)) :
   n==2 ? (128 * (o[s+0] & 127) + 1 * (o[s+1] & 127)) :
   n==3 ? (16384 * (o[s+0] & 127) + 128 * (o[s+1] & 127) + 1 * (o[s+2] & 127)) :
   n==4 ? (2097152 * (o[s+0] & 127) + 16384 * (o[s+1] & 127) + 128 * (o[s+2] & 127) + 1 * (o[s+3] & 127)) :
   n==5 ? (268435456 * (o[s+0] & 127) + 2097152 * (o[s+1] & 127) + 16384 * (o[s+2] & 127) + 128 * (o[s+3] & 127) + 1 * (o[s+4] & 127)) :
   0;
*/

/*@ logic integer mibOidSubIdLength(integer v) = v < 128 ? 1 : v < 16384 ? 2 : v < 2097152 ? 3 : v < 268435456 ? 4 : 5; */

//MIB related functions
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
   uint_t index);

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
   uint_t *index);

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
   uint32_t value);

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
   uint32_t *value);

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
   const char_t *string, bool_t implied);

/*@
   requires \valid_read(pos);
   requires \initialized(pos);
   terminates !implied || maxStringLen <= UINT_MAX || *pos >= oidLen;
   exits \false;
   assigns \result, *pos, string[0..(maxStringLen < UINT_MAX ? maxStringLen : UINT_MAX)];
   ensures \result == NO_ERROR ==> \exists integer k; 0<=k<=maxStringLen && k<=UINT_MAX && string[k]==0;
*/
error_t mibDecodeString(const uint8_t *oid, size_t oidLen, size_t *pos,
   char_t *string, size_t maxStringLen, bool_t implied);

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
   const uint8_t *data, size_t dataLen, bool_t implied);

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
   uint8_t *data, size_t maxDataLen, size_t *dataLen, bool_t implied);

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
   const uint8_t *objectId, size_t objectIdLen, bool_t implied);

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
   uint8_t *objectId, size_t maxObjectIdLen, size_t *objectIdLen, bool_t implied);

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
   uint16_t port);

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
   uint16_t *port);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t mibEncodeMacAddr(uint8_t *oid, size_t maxOidLen, size_t *pos,
   const MacAddr *macAddr);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t mibDecodeMacAddr(const uint8_t *oid, size_t oidLen, size_t *pos,
   MacAddr *macAddr);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t mibEncodePhysAddr(uint8_t *oid, size_t maxOidLen, size_t *pos,
   const MacAddr *macAddr);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t mibDecodePhysAddr(const uint8_t *oid, size_t oidLen, size_t *pos,
   MacAddr *macAddr);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t mibEncodeIpv4Addr(uint8_t *oid, size_t maxOidLen, size_t *pos,
   Ipv4Addr ipAddr);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t mibDecodeIpv4Addr(const uint8_t *oid, size_t oidLen, size_t *pos,
   Ipv4Addr *ipAddr);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t mibEncodeIpv6Addr(uint8_t *oid, size_t maxOidLen, size_t *pos,
   const Ipv6Addr *ipAddr);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t mibDecodeIpv6Addr(const uint8_t *oid, size_t oidLen, size_t *pos,
   Ipv6Addr *ipAddr);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t mibEncodeIpAddr(uint8_t *oid, size_t maxOidLen, size_t *pos,
   const IpAddr *ipAddr);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t mibDecodeIpAddr(const uint8_t *oid, size_t oidLen, size_t *pos,
   IpAddr *ipAddr);

int_t mibCompMacAddr(const MacAddr *macAddr1, const MacAddr *macAddr2);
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
int_t mibCompIpAddr(const IpAddr *ipAddr1, const IpAddr *ipAddr2);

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
error_t mibTestAndIncSpinLock(int32_t *spinLock, int32_t value, bool_t commit);

//C++ guard
#ifdef __cplusplus
}
#endif

#endif
