/**
 * @file snmp_vacm_mib_impl.h
 * @brief SNMP VACM MIB module implementation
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

#ifndef _SNMP_VACM_MIB_IMPL_H
#define _SNMP_VACM_MIB_IMPL_H

//Dependencies
#include "mibs/mib_common.h"

//C++ guard
#ifdef __cplusplus
extern "C" {
#endif

//SNMP VACM MIB related functions
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t snmpVacmMibInit(void);
/*@
   requires context == \null || \object_pointer((char *)context);
   terminates \true;
   exits \false;
   assigns snmpVacmMibBase.context \from context;
   assigns \result \from \nothing;
   ensures snmpVacmMibBase.context == (SnmpAgentContext *)context;
   ensures \initialized(&snmpVacmMibBase.context);
   ensures \result == NO_ERROR;
*/
error_t snmpVacmMibLoad(void *context);
/*@
   terminates \true;
   exits \false;
   assigns snmpVacmMibBase.context \from \nothing;
   ensures snmpVacmMibBase.context == \null;
   ensures \initialized(&snmpVacmMibBase.context);
*/
void snmpVacmMibUnload(void *context);
/*@ terminates \true; exits \false; */
void snmpVacmMibLock(void);
/*@ terminates \true; exits \false; */
void snmpVacmMibUnlock(void);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t snmpVacmMibGetContextEntry(const MibObject *object,
   const uint8_t *oid, size_t oidLen, MibVariant *value, size_t *valueLen);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t snmpVacmMibGetNextContextEntry(const MibObject *object,
   const uint8_t *oid, size_t oidLen, uint8_t *nextOid, size_t *nextOidLen);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t snmpVacmMibSetSecurityToGroupEntry(const MibObject *object, const uint8_t *oid,
   size_t oidLen, const MibVariant *value, size_t valueLen, bool_t commit);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t snmpVacmMibGetSecurityToGroupEntry(const MibObject *object,
   const uint8_t *oid, size_t oidLen, MibVariant *value, size_t *valueLen);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t snmpVacmMibGetNextSecurityToGroupEntry(const MibObject *object,
   const uint8_t *oid, size_t oidLen, uint8_t *nextOid, size_t *nextOidLen);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t snmpVacmMibSetAccessEntry(const MibObject *object, const uint8_t *oid,
   size_t oidLen, const MibVariant *value, size_t valueLen, bool_t commit);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t snmpVacmMibGetAccessEntry(const MibObject *object,
   const uint8_t *oid, size_t oidLen, MibVariant *value, size_t *valueLen);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t snmpVacmMibGetNextAccessEntry(const MibObject *object,
   const uint8_t *oid, size_t oidLen, uint8_t *nextOid, size_t *nextOidLen);

/*@
   requires \valid_read(value);
   requires \initialized(&value->integer);
   requires \initialized(&snmpVacmMibBase.vacmViewSpinLock);
   terminates \true;
   exits \false;
   assigns snmpVacmMibBase.vacmViewSpinLock \from snmpVacmMibBase.vacmViewSpinLock,indirect:snmpVacmMibBase.vacmViewSpinLock,indirect:value,indirect:value->integer,indirect:commit;
   assigns \result \from indirect:snmpVacmMibBase.vacmViewSpinLock,indirect:value,indirect:value->integer;
   ensures \result == (\old(value->integer) == \old(snmpVacmMibBase.vacmViewSpinLock) ? NO_ERROR : ERROR_INCONSISTENT_VALUE);
   ensures !commit || \old(value->integer) != \old(snmpVacmMibBase.vacmViewSpinLock) ==> snmpVacmMibBase.vacmViewSpinLock == \old(snmpVacmMibBase.vacmViewSpinLock);
   ensures commit && \old(value->integer) == \old(snmpVacmMibBase.vacmViewSpinLock) ==>
      snmpVacmMibBase.vacmViewSpinLock == (\old(snmpVacmMibBase.vacmViewSpinLock) < 0 || \old(snmpVacmMibBase.vacmViewSpinLock) == INT32_MAX ? 0 : \old(snmpVacmMibBase.vacmViewSpinLock)+1);
   ensures \initialized(&snmpVacmMibBase.vacmViewSpinLock);
*/
error_t snmpVacmMibSetViewSpinLock(const MibObject *object, const uint8_t *oid,
   size_t oidLen, const MibVariant *value, size_t valueLen, bool_t commit);

/*@
   requires \valid(&value->integer);
   requires \initialized(&snmpVacmMibBase.vacmViewSpinLock);
   terminates \true;
   exits \false;
   assigns value->integer \from snmpVacmMibBase.vacmViewSpinLock,indirect:value;
   assigns \result \from \nothing;
   ensures \result == NO_ERROR;
   ensures value->integer == \old(snmpVacmMibBase.vacmViewSpinLock);
   ensures \initialized(&value->integer);
*/
error_t snmpVacmMibGetViewSpinLock(const MibObject *object,
   const uint8_t *oid, size_t oidLen, MibVariant *value, size_t *valueLen);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t snmpVacmMibSetViewTreeFamilyEntry(const MibObject *object, const uint8_t *oid,
   size_t oidLen, const MibVariant *value, size_t valueLen, bool_t commit);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t snmpVacmMibGetViewTreeFamilyEntry(const MibObject *object,
   const uint8_t *oid, size_t oidLen, MibVariant *value, size_t *valueLen);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t snmpVacmMibGetNextViewTreeFamilyEntry(const MibObject *object,
   const uint8_t *oid, size_t oidLen, uint8_t *nextOid, size_t *nextOidLen);

//C++ guard
#ifdef __cplusplus
}
#endif

#endif
