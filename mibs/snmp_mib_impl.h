/**
 * @file snmp_mib_impl.h
 * @brief SNMP MIB module implementation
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

#ifndef _SNMP_MIB_IMPL_H
#define _SNMP_MIB_IMPL_H

//Dependencies
#include "mibs/mib_common.h"

//C++ guard
#ifdef __cplusplus
extern "C" {
#endif

//SNMP MIB related functions
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t snmpMibInit(void);
/*@
   requires context == \null || \object_pointer((char *)context);
   terminates \true;
   exits \false;
   assigns snmpMibBase.context \from context;
   assigns \result \from \nothing;
   ensures snmpMibBase.context == (SnmpAgentContext *)context;
   ensures \initialized(&snmpMibBase.context);
   ensures \result == NO_ERROR;
*/
error_t snmpMibLoad(void *context);
/*@
   terminates \true;
   exits \false;
   assigns snmpMibBase.context \from \nothing;
   ensures snmpMibBase.context == \null;
   ensures \initialized(&snmpMibBase.context);
*/
void snmpMibUnload(void *context);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \true;
   exits \false;
   assigns \nothing;
*/
void snmpMibLock(void);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \true;
   exits \false;
   assigns \nothing;
*/
void snmpMibUnlock(void);

error_t snmpMibGetSysDescr(const MibObject *object, const uint8_t *oid,
   size_t oidLen, MibVariant *value, size_t *valueLen);

error_t snmpMibGetSysObjectID(const MibObject *object, const uint8_t *oid,
   size_t oidLen, MibVariant *value, size_t *valueLen);

/*@
#if defined(_OS_PORT_NONE_H)
   requires writable_ticks: \valid(&value->timeTicks);
   requires clock_initialized: \initialized(&systemTicks);
   terminates \true;
   exits \false;
   assigns value->timeTicks \from systemTicks,indirect:value;
   assigns \result \from \nothing;
   ensures \result == NO_ERROR;
   ensures \initialized(&value->timeTicks);
   ensures value->timeTicks <= 429496729;
#else
   terminates \false;
   exits \true;
#endif
*/
error_t snmpMibGetSysUpTime(const MibObject *object, const uint8_t *oid,
   size_t oidLen, MibVariant *value, size_t *valueLen);

error_t snmpMibSetSysContact(const MibObject *object, const uint8_t *oid,
   size_t oidLen, const MibVariant *value, size_t valueLen, bool_t commit);

error_t snmpMibGetSysContact(const MibObject *object, const uint8_t *oid,
   size_t oidLen, MibVariant *value, size_t *valueLen);

error_t snmpMibSetSysName(const MibObject *object, const uint8_t *oid,
   size_t oidLen, const MibVariant *value, size_t valueLen, bool_t commit);

error_t snmpMibGetSysName(const MibObject *object, const uint8_t *oid,
   size_t oidLen, MibVariant *value, size_t *valueLen);

error_t snmpMibSetSysLocation(const MibObject *object, const uint8_t *oid,
   size_t oidLen, const MibVariant *value, size_t valueLen, bool_t commit);

error_t snmpMibGetSysLocation(const MibObject *object, const uint8_t *oid,
   size_t oidLen, MibVariant *value, size_t *valueLen);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t snmpMibGetSysOREntry(const MibObject *object, const uint8_t *oid,
   size_t oidLen, MibVariant *value, size_t *valueLen);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t snmpMibGetNextSysOREntry(const MibObject *object, const uint8_t *oid,
   size_t oidLen, uint8_t *nextOid, size_t *nextOidLen);

error_t snmpv2MibGetSnmpTrapOID(const MibObject *object, const uint8_t *oid,
   size_t oidLen, MibVariant *value, size_t *valueLen);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \true;
   exits \false;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t snmpv2MibGetSnmpTrapEnterprise(const MibObject *object, const uint8_t *oid,
   size_t oidLen, MibVariant *value, size_t *valueLen);

/*@
   requires \valid_read(value);
   requires \initialized(&value->integer);
   requires \initialized(&snmpMibBase.setGroup.snmpSetSerialNo);
   terminates \true;
   exits \false;
   assigns snmpMibBase.setGroup.snmpSetSerialNo \from snmpMibBase.setGroup.snmpSetSerialNo,indirect:snmpMibBase.setGroup.snmpSetSerialNo,indirect:value,indirect:value->integer,indirect:commit;
   assigns \result \from indirect:snmpMibBase.setGroup.snmpSetSerialNo,indirect:value,indirect:value->integer;
   ensures \result == (\old(value->integer) == \old(snmpMibBase.setGroup.snmpSetSerialNo) ? NO_ERROR : ERROR_INCONSISTENT_VALUE);
   ensures !commit || \old(value->integer) != \old(snmpMibBase.setGroup.snmpSetSerialNo) ==> snmpMibBase.setGroup.snmpSetSerialNo == \old(snmpMibBase.setGroup.snmpSetSerialNo);
   ensures commit && \old(value->integer) == \old(snmpMibBase.setGroup.snmpSetSerialNo) ==>
      snmpMibBase.setGroup.snmpSetSerialNo == (\old(snmpMibBase.setGroup.snmpSetSerialNo) < 0 || \old(snmpMibBase.setGroup.snmpSetSerialNo) == INT32_MAX ? 0 : \old(snmpMibBase.setGroup.snmpSetSerialNo)+1);
   ensures \initialized(&snmpMibBase.setGroup.snmpSetSerialNo);
*/
error_t snmpMibSetSnmpSetSerialNo(const MibObject *object, const uint8_t *oid,
   size_t oidLen, const MibVariant *value, size_t valueLen, bool_t commit);

/*@
   requires \valid(&value->integer);
   requires \initialized(&snmpMibBase.setGroup.snmpSetSerialNo);
   terminates \true;
   exits \false;
   assigns value->integer \from snmpMibBase.setGroup.snmpSetSerialNo,indirect:value;
   assigns \result \from \nothing;
   ensures \result == NO_ERROR;
   ensures value->integer == \old(snmpMibBase.setGroup.snmpSetSerialNo);
   ensures \initialized(&value->integer);
*/
error_t snmpMibGetSnmpSetSerialNo(const MibObject *object, const uint8_t *oid,
   size_t oidLen, MibVariant *value, size_t *valueLen);

//C++ guard
#ifdef __cplusplus
}
#endif

#endif
