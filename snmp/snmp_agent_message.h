/**
 * @file snmp_message.h
 * @brief SNMP message formatting and parsing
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

#ifndef _SNMP_AGENT_MESSAGE_H
#define _SNMP_AGENT_MESSAGE_H

//Dependencies
#include "core/net.h"
#include "snmp/snmp_agent.h"

//SNMPv1 message header overhead
#define SNMP_V1_MSG_HEADER_OVERHEAD 48
//SNMPv2c message header overhead
#define SNMP_V2C_MSG_HEADER_OVERHEAD 37
//SNMPv3 message header overhead
#define SNMP_V3_MSG_HEADER_OVERHEAD 105

//C++ guard
#ifdef __cplusplus
extern "C" {
#endif


/**
 * @brief SNMP message
 **/

typedef struct
{
   uint8_t buffer[SNMP_MAX_MSG_SIZE]; ///<Buffer that holds the message
   size_t bufferLen;                  ///<Original length of the message
   uint8_t *pos;                      ///<Current position
   size_t length;                     ///<Length of the message
   int32_t version;                   ///<SNMP version identifier
#if (SNMP_V1_SUPPORT == ENABLED || SNMP_V2C_SUPPORT == ENABLED)
   const char_t *community;           ///<Community name
   size_t communityLen;               ///<Length of the community name
#endif
#if (SNMP_V3_SUPPORT == ENABLED)
   int32_t msgId;                     ///<Message identifier
   int32_t msgMaxSize;                ///<Maximum message size supported by the sender
   uint8_t msgFlags;                  ///<Bit fields which control processing of the message
   int32_t msgSecurityModel;          ///<Security model used by the sender
   const uint8_t *msgAuthEngineId;    ///<Authoritative engine identifier
   size_t msgAuthEngineIdLen;         ///<Length of the authoritative engine identifier
   int32_t msgAuthEngineBoots;        ///<Number of times the SNMP engine has rebooted
   int32_t msgAuthEngineTime;         ///<Number of seconds since last reboot
   const char_t *msgUserName;         ///<User name
   size_t msgUserNameLen;             ///<Length of the user name
   uint8_t *msgAuthParameters;        ///<Authentication parameters
   size_t msgAuthParametersLen;       ///<Length of the authentication parameters
   const uint8_t *msgPrivParameters;  ///<Privacy parameters
   size_t msgPrivParametersLen;       ///<Length of the privacy parameters
   const uint8_t *contextEngineId;    ///<Context engine identifier
   size_t contextEngineIdLen;         ///<Length of the context engine identifier
   const char_t *contextName;         ///<Context name
   size_t contextNameLen;             ///<Length of the context name
#endif
   SnmpPduType pduType;               ///<PDU type
   int32_t requestId;                 ///<Request identifier
   int32_t errorStatus;               ///<Error status
   int32_t errorIndex;                ///<Error index
#if (SNMP_V1_SUPPORT == ENABLED)
   const uint8_t *enterpriseOid;      ///<Type of object generating trap
   size_t enterpriseOidLen;           ///<Length of the enterprise OID
   Ipv4Addr agentAddr;                ///<Address of object generating trap
   int32_t genericTrapType;           ///<Generic trap type
   int32_t specificTrapCode;          ///<Specific trap code
   uint32_t timestamp;                ///<Timestamp
#endif
#if (SNMP_V2C_SUPPORT == ENABLED || SNMP_V3_SUPPORT == ENABLED)
   int32_t nonRepeaters;              ///<GetBulkRequest-PDU specific parameter
   int32_t maxRepetitions;            ///<GetBulkRequest-PDU specific parameter
#endif
   uint8_t *varBindList;              ///<List of variable bindings
   size_t varBindListLen;             ///<Length of the list in bytes
   size_t varBindListMaxLen;          ///<Maximum length of the list in bytes
   size_t oidLen;                     ///<Length of the object identifier
} SnmpMessage;


/**
 * @brief Variable binding
 **/

typedef struct
{
   const uint8_t *oid;
   size_t oidLen;
   uint_t objClass;
   uint_t objType;
   const uint8_t *value;
   size_t valueLen;
} SnmpVarBind;


//SNMP related functions
/*@
   requires \valid(message);
   terminates \true;
   exits \false;
   //Only metadata is written; buffer contents and bufferLen are preserved.
   assigns
      message->pos,
      message->length,
      message->version,
#if (SNMP_V1_SUPPORT == ENABLED || SNMP_V2C_SUPPORT == ENABLED)
      message->community,
      message->communityLen,
#endif
#if (SNMP_V3_SUPPORT == ENABLED)
      message->msgId,
      message->msgMaxSize,
      message->msgFlags,
      message->msgSecurityModel,
      message->msgAuthEngineId,
      message->msgAuthEngineIdLen,
      message->msgAuthEngineBoots,
      message->msgAuthEngineTime,
      message->msgUserName,
      message->msgUserNameLen,
      message->msgAuthParameters,
      message->msgAuthParametersLen,
      message->msgPrivParameters,
      message->msgPrivParametersLen,
      message->contextEngineId,
      message->contextEngineIdLen,
      message->contextName,
      message->contextNameLen,
#endif
      message->pduType,
      message->requestId,
      message->errorStatus,
      message->errorIndex,
#if (SNMP_V1_SUPPORT == ENABLED)
      message->enterpriseOid,
      message->enterpriseOidLen,
      message->agentAddr,
      message->genericTrapType,
      message->specificTrapCode,
      message->timestamp,
#endif
#if (SNMP_V2C_SUPPORT == ENABLED || SNMP_V3_SUPPORT == ENABLED)
      message->nonRepeaters,
      message->maxRepetitions,
#endif
      message->varBindList,
      message->varBindListLen,
      message->varBindListMaxLen,
      message->oidLen \from indirect:message;
   ensures message->pos == \null;
   ensures \initialized(&message->pos);
   ensures message->length == 0;
   ensures \initialized(&message->length);
   ensures message->version == SNMP_VERSION_1;
   ensures \initialized(&message->version);
#if (SNMP_V1_SUPPORT == ENABLED || SNMP_V2C_SUPPORT == ENABLED)
   ensures message->community == \null;
   ensures \initialized(&message->community);
   ensures message->communityLen == 0;
   ensures \initialized(&message->communityLen);
#endif
#if (SNMP_V3_SUPPORT == ENABLED)
   ensures message->msgId == 0;
   ensures \initialized(&message->msgId);
   ensures message->msgMaxSize == 0;
   ensures \initialized(&message->msgMaxSize);
   ensures message->msgFlags == 0;
   ensures \initialized(&message->msgFlags);
   ensures message->msgSecurityModel == 0;
   ensures \initialized(&message->msgSecurityModel);
   ensures message->msgAuthEngineId == \null;
   ensures \initialized(&message->msgAuthEngineId);
   ensures message->msgAuthEngineIdLen == 0;
   ensures \initialized(&message->msgAuthEngineIdLen);
   ensures message->msgAuthEngineBoots == 0;
   ensures \initialized(&message->msgAuthEngineBoots);
   ensures message->msgAuthEngineTime == 0;
   ensures \initialized(&message->msgAuthEngineTime);
   ensures message->msgUserName == \null;
   ensures \initialized(&message->msgUserName);
   ensures message->msgUserNameLen == 0;
   ensures \initialized(&message->msgUserNameLen);
   ensures message->msgAuthParameters == \null;
   ensures \initialized(&message->msgAuthParameters);
   ensures message->msgAuthParametersLen == 0;
   ensures \initialized(&message->msgAuthParametersLen);
   ensures message->msgPrivParameters == \null;
   ensures \initialized(&message->msgPrivParameters);
   ensures message->msgPrivParametersLen == 0;
   ensures \initialized(&message->msgPrivParametersLen);
   ensures message->contextEngineId == \null;
   ensures \initialized(&message->contextEngineId);
   ensures message->contextEngineIdLen == 0;
   ensures \initialized(&message->contextEngineIdLen);
   ensures message->contextName == \null;
   ensures \initialized(&message->contextName);
   ensures message->contextNameLen == 0;
   ensures \initialized(&message->contextNameLen);
#endif
   ensures message->pduType == SNMP_PDU_GET_REQUEST;
   ensures \initialized(&message->pduType);
   ensures message->requestId == 0;
   ensures \initialized(&message->requestId);
   ensures message->errorStatus == SNMP_ERROR_NONE;
   ensures \initialized(&message->errorStatus);
   ensures message->errorIndex == 0;
   ensures \initialized(&message->errorIndex);
#if (SNMP_V1_SUPPORT == ENABLED)
   ensures message->enterpriseOid == \null;
   ensures \initialized(&message->enterpriseOid);
   ensures message->enterpriseOidLen == 0;
   ensures \initialized(&message->enterpriseOidLen);
   ensures message->agentAddr == IPV4_UNSPECIFIED_ADDR;
   ensures \initialized(&message->agentAddr);
   ensures message->genericTrapType == 0;
   ensures \initialized(&message->genericTrapType);
   ensures message->specificTrapCode == 0;
   ensures \initialized(&message->specificTrapCode);
   ensures message->timestamp == 0;
   ensures \initialized(&message->timestamp);
#endif
#if (SNMP_V2C_SUPPORT == ENABLED || SNMP_V3_SUPPORT == ENABLED)
   ensures message->nonRepeaters == 0;
   ensures \initialized(&message->nonRepeaters);
   ensures message->maxRepetitions == 0;
   ensures \initialized(&message->maxRepetitions);
#endif
   ensures message->varBindList == \null;
   ensures \initialized(&message->varBindList);
   ensures message->varBindListLen == 0;
   ensures \initialized(&message->varBindListLen);
   ensures message->varBindListMaxLen == 0;
   ensures \initialized(&message->varBindListMaxLen);
   ensures message->oidLen == 0;
   ensures \initialized(&message->oidLen);
*/
void snmpInitMessage(SnmpMessage *message);
/* Field contract is on the definition, after SnmpAgentContext is complete. */
error_t snmpInitResponse(SnmpAgentContext *context);

/*@
   requires \valid(message);
   requires \initialized(&message->version);
#if (SNMP_V1_SUPPORT == ENABLED)
   requires message->version == SNMP_VERSION_1 ==>
      \initialized(&message->communityLen) &&
      \initialized(&message->enterpriseOidLen);
#endif
#if (SNMP_V2C_SUPPORT == ENABLED)
   requires message->version == SNMP_VERSION_2C ==>
      \initialized(&message->communityLen);
#endif
#if (SNMP_V3_SUPPORT == ENABLED)
   requires message->version == SNMP_VERSION_3 ==>
      \initialized(&message->msgAuthEngineIdLen) &&
      \initialized(&message->msgUserNameLen) &&
      \initialized(&message->msgAuthParametersLen) &&
      \initialized(&message->msgPrivParametersLen) &&
      \initialized(&message->contextEngineIdLen) &&
      \initialized(&message->contextNameLen);
#endif
   terminates \true;
   exits \false;
   //Error paths preserve the previous output fields.
   assigns message->varBindList \from message->varBindList, message,
      message->version,
#if (SNMP_V1_SUPPORT == ENABLED || SNMP_V2C_SUPPORT == ENABLED)
      message->communityLen,
#endif
#if (SNMP_V1_SUPPORT == ENABLED)
      message->enterpriseOidLen,
#endif
#if (SNMP_V3_SUPPORT == ENABLED)
      message->msgAuthEngineIdLen, message->msgUserNameLen,
      message->msgAuthParametersLen, message->msgPrivParametersLen,
      message->contextEngineIdLen, message->contextNameLen,
#endif
      indirect:message,
#if (SNMP_V1_SUPPORT == ENABLED || SNMP_V2C_SUPPORT == ENABLED)
      indirect:message->communityLen,
#endif
#if (SNMP_V1_SUPPORT == ENABLED)
      indirect:message->enterpriseOidLen,
#endif
#if (SNMP_V3_SUPPORT == ENABLED)
      indirect:message->msgAuthEngineIdLen, indirect:message->msgUserNameLen,
      indirect:message->msgAuthParametersLen, indirect:message->msgPrivParametersLen,
      indirect:message->contextEngineIdLen, indirect:message->contextNameLen,
#endif
      indirect:message->version;
   assigns message->varBindListMaxLen \from message->varBindListMaxLen,
      message->version,
#if (SNMP_V1_SUPPORT == ENABLED || SNMP_V2C_SUPPORT == ENABLED)
      message->communityLen,
#endif
#if (SNMP_V1_SUPPORT == ENABLED)
      message->enterpriseOidLen,
#endif
#if (SNMP_V3_SUPPORT == ENABLED)
      message->msgAuthEngineIdLen, message->msgUserNameLen,
      message->msgAuthParametersLen, message->msgPrivParametersLen,
      message->contextEngineIdLen, message->contextNameLen,
#endif
      indirect:message,
#if (SNMP_V1_SUPPORT == ENABLED || SNMP_V2C_SUPPORT == ENABLED)
      indirect:message->communityLen,
#endif
#if (SNMP_V1_SUPPORT == ENABLED)
      indirect:message->enterpriseOidLen,
#endif
#if (SNMP_V3_SUPPORT == ENABLED)
      indirect:message->msgAuthEngineIdLen, indirect:message->msgUserNameLen,
      indirect:message->msgAuthParametersLen, indirect:message->msgPrivParametersLen,
      indirect:message->contextEngineIdLen, indirect:message->contextNameLen,
#endif
      indirect:message->version;
   assigns \result \from message->version,
#if (SNMP_V1_SUPPORT == ENABLED || SNMP_V2C_SUPPORT == ENABLED)
      message->communityLen,
#endif
#if (SNMP_V1_SUPPORT == ENABLED)
      message->enterpriseOidLen,
#endif
#if (SNMP_V3_SUPPORT == ENABLED)
      message->msgAuthEngineIdLen, message->msgUserNameLen,
      message->msgAuthParametersLen, message->msgPrivParametersLen,
      message->contextEngineIdLen, message->contextNameLen,
#endif
      indirect:message,
#if (SNMP_V1_SUPPORT == ENABLED || SNMP_V2C_SUPPORT == ENABLED)
      indirect:message->communityLen,
#endif
#if (SNMP_V1_SUPPORT == ENABLED)
      indirect:message->enterpriseOidLen,
#endif
#if (SNMP_V3_SUPPORT == ENABLED)
      indirect:message->msgAuthEngineIdLen, indirect:message->msgUserNameLen,
      indirect:message->msgAuthParametersLen, indirect:message->msgPrivParametersLen,
      indirect:message->contextEngineIdLen, indirect:message->contextNameLen,
#endif
      indirect:message->version;
   ensures \result == NO_ERROR || \result == ERROR_FAILURE ||
      \result == ERROR_INVALID_VERSION;
   ensures \result == NO_ERROR ==>
      \initialized(&message->varBindList) &&
      \initialized(&message->varBindListMaxLen);
   ensures \result == NO_ERROR ==>
      message->varBindListMaxLen <= SNMP_MAX_MSG_SIZE;
   ensures \result == NO_ERROR ==>
      (\exists integer offset;
         0 <= offset <= SNMP_MAX_MSG_SIZE-message->varBindListMaxLen &&
         message->varBindList == message->buffer+offset);
   ensures \result == NO_ERROR ==>
      \valid(message->varBindList + (0 .. message->varBindListMaxLen-1));
*/
error_t snmpComputeMessageOverhead(SnmpMessage *message);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t snmpParseMessageHeader(SnmpMessage *message);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t snmpWriteMessageHeader(SnmpMessage *message);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t snmpParseCommunity(SnmpMessage *message);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t snmpWriteCommunity(SnmpMessage *message);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t snmpParseGlobalData(SnmpMessage *message);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t snmpWriteGlobalData(SnmpMessage *message);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t snmpParseSecurityParameters(SnmpMessage *message);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t snmpWriteSecurityParameters(SnmpMessage *message);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t snmpParseScopedPdu(SnmpMessage *message);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t snmpWriteScopedPdu(SnmpMessage *message);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t snmpParsePduHeader(SnmpMessage *message);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t snmpWritePduHeader(SnmpMessage *message);

/*@
   requires dest != \null && length != \null ==>
      \valid(dest + (0 .. 3)) && \valid(length);
   terminates \true;
   exits \false;
   behavior invalid:
      assumes dest == \null || length == \null;
      assigns \nothing;
      ensures \result == ERROR_INVALID_PARAMETER;
   behavior encode:
      assumes dest != \null && length != \null;
      assigns dest[0 .. 3], *length;
      ensures \result == NO_ERROR;
      ensures \initialized(length);
      ensures 1 <= *length <= 4;
      ensures \initialized(dest + (0 .. *length-1));
   complete behaviors;
   disjoint behaviors;
*/
error_t snmpEncodeInt32(int32_t value, uint8_t *dest, size_t *length);
/*@
   requires dest != \null && length != \null ==>
      \valid(dest + (0 .. 4)) && \valid(length);
   terminates \true;
   exits \false;
   behavior invalid:
      assumes dest == \null || length == \null;
      assigns \nothing;
      ensures \result == ERROR_INVALID_PARAMETER;
   behavior encode:
      assumes dest != \null && length != \null;
      assigns dest[0 .. 4], *length;
      ensures \result == NO_ERROR;
      ensures \initialized(length);
      ensures 1 <= *length <= 4+1;
      ensures \initialized(dest + (0 .. *length-1));
   complete behaviors;
   disjoint behaviors;
*/
error_t snmpEncodeUnsignedInt32(uint32_t value, uint8_t *dest, size_t *length);
/*@
   requires dest != \null && length != \null ==>
      \valid(dest + (0 .. 8)) && \valid(length);
   terminates \true;
   exits \false;
   behavior invalid:
      assumes dest == \null || length == \null;
      assigns \nothing;
      ensures \result == ERROR_INVALID_PARAMETER;
   behavior encode:
      assumes dest != \null && length != \null;
      assigns dest[0 .. 8], *length;
      ensures \result == NO_ERROR;
      ensures \initialized(length);
      ensures 1 <= *length <= 8+1;
      ensures \initialized(dest + (0 .. *length-1));
   complete behaviors;
   disjoint behaviors;
*/
error_t snmpEncodeUnsignedInt64(uint64_t value, uint8_t *dest, size_t *length);

error_t snmpDecodeInt32(const uint8_t *src, size_t length, int32_t *value);
error_t snmpDecodeUnsignedInt32(const uint8_t *src, size_t length, uint32_t *value);
error_t snmpDecodeUnsignedInt64(const uint8_t *src, size_t length, uint64_t *value);

//C++ guard
#ifdef __cplusplus
}
#endif

#endif
