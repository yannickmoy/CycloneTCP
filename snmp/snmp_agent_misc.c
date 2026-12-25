/**
 * @file snmp_agent_misc.c
 * @brief Helper functions for SNMP agent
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

//Switch to the appropriate trace level
#define TRACE_LEVEL SNMP_TRACE_LEVEL

//Dependencies
#include <limits.h>
#include "core/net.h"
#include "snmp/snmp_agent.h"
#include "snmp/snmp_agent_misc.h"
#include "snmp/snmp_agent_object.h"
#include "mibs/mib2_module.h"
#include "core/crypto.h"
#include "core/crypto_mem.h"
#include "encoding/asn1.h"
#include "encoding/oid.h"
#include "debug.h"

//Check TCP/IP stack configuration
#if (SNMP_AGENT_SUPPORT == ENABLED)

//sysUpTime.0 object (1.3.6.1.2.1.1.3.0)
static const uint8_t sysUpTimeObject[] = {43, 6, 1, 2, 1, 1, 3, 0};
//snmpTrapOID.0 object (1.3.6.1.6.3.1.1.4.1.0)
static const uint8_t snmpTrapOidObject[] = {43, 6, 1, 6, 3, 1, 1, 4, 1, 0};
//snmpTraps object (1.3.6.1.6.3.1.1.5)
static const uint8_t snmpTrapsObject[] = {43, 6, 1, 6, 3, 1, 1, 5};


/**
 * @brief Lock MIB bases
 * @param[in] context Pointer to the SNMP agent context
 **/

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void snmpLockMib(SnmpAgentContext *context)
{
   uint_t i;
   bool_t flag;

   //Initialize flag
   flag = FALSE;

   //Loop through MIBs
   for(i = 0; i < SNMP_AGENT_MAX_MIBS; i++)
   {
      //Valid MIB?
      if(context->mibTable[i] != NULL)
      {
         //Any registered callback?
         if(context->mibTable[i]->lock != NULL)
         {
            //Lock access to the MIB
            context->mibTable[i]->lock();
         }
         else
         {
            //The MIB does not feature any lock/unlock mechanism
            flag = TRUE;
         }
      }
   }

   //Default lock/unlock sequence?
   if(flag)
   {
      //Get exclusive access
      netLock(context->netContext);
   }
}


/**
 * @brief Unlock MIB bases
 * @param[in] context Pointer to the SNMP agent context
 **/

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void snmpUnlockMib(SnmpAgentContext *context)
{
   uint_t i;
   bool_t flag;

   //Initialize flag
   flag = FALSE;

   //Loop through MIBs
   for(i = 0; i < SNMP_AGENT_MAX_MIBS; i++)
   {
      //Valid MIB?
      if(context->mibTable[i] != NULL)
      {
         //Any registered callback?
         if(context->mibTable[i]->unlock != NULL)
         {
            //Unlock access to the MIB
            context->mibTable[i]->unlock();
         }
         else
         {
            //The MIB does not feature any lock/unlock mechanism
            flag = TRUE;
         }
      }
   }

   //Default lock/unlock sequence?
   if(flag)
   {
      //Release exclusive access
      netUnlock(context->netContext);
   }
}


/**
 * @brief Create a new community entry
 * @param[in] context Pointer to the SNMP agent context
 * @return Pointer to the newly created entry
 **/

/*@
#if (SNMP_V1_SUPPORT == ENABLED || SNMP_V2C_SUPPORT == ENABLED)
   requires context != \null ==> \valid(context);
   requires context != \null ==> (\forall integer k; 0 <= k < SNMP_AGENT_MAX_COMMUNITIES ==> \initialized(&context->communityTable[k].status));
   terminates \true;
   exits \false;
   behavior null_context:
      assumes context == \null;
      assigns \nothing;
      ensures \result == \null;
   behavior scan:
      assumes context != \null;
      assigns \result \from context, indirect: context, indirect: context->communityTable[0 .. SNMP_AGENT_MAX_COMMUNITIES-1].status;
      ensures \result == \null || (\valid(\result) && \initialized(&\result->status));
      ensures (\result == \null) <==> (\forall integer k; 0 <= k < SNMP_AGENT_MAX_COMMUNITIES ==>
         context->communityTable[k].status != MIB_ROW_STATUS_UNUSED && context->communityTable[k].status != MIB_ROW_STATUS_NOT_READY);
      ensures \result != \null ==> (\exists integer k; 0 <= k < SNMP_AGENT_MAX_COMMUNITIES &&
         \result == &context->communityTable[k] &&
         ((context->communityTable[k].status == MIB_ROW_STATUS_UNUSED &&
           (\forall integer j; 0 <= j < k ==> context->communityTable[j].status != MIB_ROW_STATUS_UNUSED)) ||
          (context->communityTable[k].status == MIB_ROW_STATUS_NOT_READY &&
           (\forall integer j; 0 <= j < SNMP_AGENT_MAX_COMMUNITIES ==> context->communityTable[j].status != MIB_ROW_STATUS_UNUSED) &&
           (\forall integer j; 0 <= j < k ==> context->communityTable[j].status != MIB_ROW_STATUS_NOT_READY))));
   complete behaviors;
   disjoint behaviors;
#else
   terminates \true; exits \false; assigns \nothing;
   ensures \result == \null;
#endif
*/
SnmpUserEntry *snmpCreateCommunityEntry(SnmpAgentContext *context)
{
   SnmpUserEntry *entry;

   //Initialize pointer
   entry = NULL;

#if (SNMP_V1_SUPPORT == ENABLED || SNMP_V2C_SUPPORT == ENABLED)
   //Valid SNMP agent context?
   if(context != NULL)
   {
      uint_t i;

      //Loop through the list of community strings
      /*@
         loop invariant scan_bounds: 0 <= i <= SNMP_AGENT_MAX_COMMUNITIES;
         loop invariant no_selection: entry == \null;
         loop invariant scanned_prefix: \forall integer k; 0 <= k < i ==> context->communityTable[k].status != MIB_ROW_STATUS_UNUSED;
         loop assigns i, entry;
         loop variant SNMP_AGENT_MAX_COMMUNITIES - i;
      */
      for(i = 0; i < SNMP_AGENT_MAX_COMMUNITIES; i++)
      {
         //Check current status
         if(context->communityTable[i].status == MIB_ROW_STATUS_UNUSED)
         {
            //An unused entry has been found
            entry = &context->communityTable[i];
            //We are done
            break;
         }
      }

      //Check whether the table runs out of space
      /*@ assert first_pass_exhausted: entry == \null ==>
         (\forall integer k; 0 <= k < SNMP_AGENT_MAX_COMMUNITIES ==> context->communityTable[k].status != MIB_ROW_STATUS_UNUSED); */
      if(entry == NULL)
      {
         //Loop through the list of community strings
         /*@
            loop invariant scan_bounds: 0 <= i <= SNMP_AGENT_MAX_COMMUNITIES;
            loop invariant no_selection: entry == \null;
            loop invariant scanned_prefix: \forall integer k; 0 <= k < i ==> context->communityTable[k].status != MIB_ROW_STATUS_NOT_READY;
            loop invariant no_unused: \forall integer k; 0 <= k < SNMP_AGENT_MAX_COMMUNITIES ==> context->communityTable[k].status != MIB_ROW_STATUS_UNUSED;
            loop assigns i, entry;
            loop variant SNMP_AGENT_MAX_COMMUNITIES - i;
         */
         for(i = 0; i < SNMP_AGENT_MAX_COMMUNITIES; i++)
         {
            //Check current status
            if(context->communityTable[i].status == MIB_ROW_STATUS_NOT_READY)
            {
               //Reuse the current entry
               entry = &context->communityTable[i];
               //We are done
               break;
            }
         }
      }
   }
#endif

   //Return a pointer to the newly created entry
   return entry;
}


/**
 * @brief Search the community table for a given community string
 * @param[in] context Pointer to the SNMP agent context
 * @param[in] community Pointer to the community string
 * @param[in] length Length of the community string
 * @return Pointer to the matching entry
 **/

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
SnmpUserEntry *snmpFindCommunityEntry(SnmpAgentContext *context,
   const char_t *community, size_t length)
{
   SnmpUserEntry *entry;

   //Initialize pointer
   entry = NULL;

#if (SNMP_V1_SUPPORT == ENABLED || SNMP_V2C_SUPPORT == ENABLED)
   //Check parameters
   if(context != NULL && community != NULL)
   {
      //The community string can neither be longer than a name of the community
      //table, nor contain a NULL character
      if(length <= SNMP_MAX_USER_NAME_LEN &&
         osMemchr(community, '\0', length) == NULL)
      {
         uint_t i;
         char_t name[SNMP_MAX_USER_NAME_LEN + 1];

         //Copy the community string
         osMemset(name, 0, sizeof(name));
         osMemcpy(name, community, length);

         //Loop through the list of community string
         for(i = 0; i < SNMP_AGENT_MAX_COMMUNITIES; i++)
         {
            //Check current status
            if(context->communityTable[i].status != MIB_ROW_STATUS_UNUSED)
            {
               //Compare community strings in constant time
               if(cryptoCompMem(name, context->communityTable[i].name,
                  SNMP_MAX_USER_NAME_LEN) == 0)
               {
                  //A matching entry has been found
                  entry = &context->communityTable[i];
                  //We are done
                  break;
               }
            }
         }
      }
   }
#endif

   //Return a pointer to the matching entry
   return entry;
}


/**
 * @brief Parse variable binding
 * @param[in] p Input stream where to read the variable binding
 * @param[in] length Number of bytes available in the input stream
 * @param[out] var Variable binding
 * @param[out] consumed Total number of bytes that have been consumed
 * @return Error code
 **/

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t snmpParseVarBinding(const uint8_t *p,
   size_t length, SnmpVarBind *var, size_t *consumed)
{
   error_t error;
   Asn1Tag tag;

   //The variable binding is encapsulated within a sequence
   error = asn1ReadTag(p, length, &tag);
   //Failed to decode ASN.1 tag?
   if(error)
   {
      return error;
   }

   //Enforce encoding, class and type
   error = asn1CheckTag(&tag, TRUE, ASN1_CLASS_UNIVERSAL, ASN1_TYPE_SEQUENCE);
   //The tag does not match the criteria?
   if(error)
   {
      return error;
   }

   //Total number of bytes that have been consumed
   *consumed = tag.totalLength;

   //Point to the first item of the sequence
   p = tag.value;
   length = tag.length;

   //Read object name
   error = asn1ReadTag(p, length, &tag);
   //Failed to decode ASN.1 tag?
   if(error)
   {
      return error;
   }

   //Enforce encoding, class and type
   error = asn1CheckTag(&tag, FALSE, ASN1_CLASS_UNIVERSAL, ASN1_TYPE_OBJECT_IDENTIFIER);
   //The tag does not match the criteria?
   if(error)
   {
      return error;
   }

   //Save object identifier
   var->oid = tag.value;
   var->oidLen = tag.length;

   //Point to the next item
   p += tag.totalLength;
   length -= tag.totalLength;

   //Read object value
   error = asn1ReadTag(p, length, &tag);
   //Failed to decode ASN.1 tag?
   if(error)
   {
      return error;
   }

   //Make sure that the tag is valid
   if(tag.constructed)
   {
      return ERROR_INVALID_TAG;
   }

   //Save object class
   var->objClass = tag.objClass;
   //Save object type
   var->objType = tag.objType;
   //Save object value
   var->value = tag.value;
   var->valueLen = tag.length;

   //Successful processing
   return NO_ERROR;
}


/**
 * @brief Write variable binding
 * @param[in] context Pointer to the SNMP agent context
 * @param[in] var Variable binding
 * @return Error code
 **/

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t snmpWriteVarBinding(SnmpAgentContext *context, const SnmpVarBind *var)
{
   error_t error;
   size_t m;
   size_t n;
   uint8_t *p;
   Asn1Tag tag;

   //The object's name is encoded in ASN.1 format
   tag.constructed = FALSE;
   tag.objClass = ASN1_CLASS_UNIVERSAL;
   tag.objType = ASN1_TYPE_OBJECT_IDENTIFIER;
   tag.length = var->oidLen;
   tag.value = var->oid;

   //Calculate the total length of the ASN.1 tag
   error = asn1WriteTag(&tag, FALSE, NULL, &m);
   //Any error to report?
   if(error)
   {
      return error;
   }

   //The object's value is encoded in ASN.1 format
   tag.constructed = FALSE;
   tag.objClass = var->objClass;
   tag.objType = var->objType;
   tag.length = var->valueLen;
   tag.value = var->value;

   //Calculate the total length of the ASN.1 tag
   error = asn1WriteTag(&tag, FALSE, NULL, &n);
   //Any error to report?
   if(error)
   {
      return error;
   }

   //The variable binding is encapsulated within a sequence
   tag.constructed = TRUE;
   tag.objClass = ASN1_CLASS_UNIVERSAL;
   tag.objType = ASN1_TYPE_SEQUENCE;
   tag.length = m + n;
   tag.value = NULL;

   //The first pass computes the total length of the sequence
   error = asn1WriteTag(&tag, FALSE, NULL, NULL);
   //Any error to report?
   if(error)
   {
      return error;
   }

   //Make sure the buffer is large enough to hold the whole sequence
   if((context->response.varBindListLen + tag.totalLength) >
      context->response.varBindListMaxLen)
   {
      return ERROR_BUFFER_OVERFLOW;
   }

   //The second pass encodes the sequence in reverse order
   p = context->response.varBindList + context->response.varBindListLen +
      tag.totalLength;

   //Encode the object's value using ASN.1
   tag.constructed = FALSE;
   tag.objClass = var->objClass;
   tag.objType = var->objType;
   tag.length = var->valueLen;
   tag.value = var->value;

   //Write the corresponding ASN.1 tag
   error = asn1WriteTag(&tag, TRUE, p, &m);
   //Any error to report?
   if(error)
   {
      return error;
   }

   //Move backward
   p -= m;

   //Encode the object's name using ASN.1
   tag.constructed = FALSE;
   tag.objClass = ASN1_CLASS_UNIVERSAL;
   tag.objType = ASN1_TYPE_OBJECT_IDENTIFIER;
   tag.length = var->oidLen;
   tag.value = var->oid;

   //Write the corresponding ASN.1 tag
   error = asn1WriteTag(&tag, TRUE, p, &n);
   //Any error to report?
   if(error)
   {
      return error;
   }

   //Move backward
   p -= n;

   //The variable binding is encapsulated within a sequence
   tag.constructed = TRUE;
   tag.objClass = ASN1_CLASS_UNIVERSAL;
   tag.objType = ASN1_TYPE_SEQUENCE;
   tag.length = m + n;
   tag.value = NULL;

   //Write the corresponding ASN.1 tag
   error = asn1WriteTag(&tag, TRUE, p, NULL);
   //Any error to report?
   if(error)
   {
      return error;
   }

   //Update the length of the list
   context->response.varBindListLen += tag.totalLength;

   //Successful processing
   return NO_ERROR;
}


/**
 * @brief Copy the list of variable bindings
 * @param[in] context Pointer to the SNMP agent context
 * @return Error code
 **/

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \true;
   exits \false;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t snmpCopyVarBindingList(SnmpAgentContext *context)
{
   //Sanity check
   if(context->request.varBindListLen > context->response.varBindListMaxLen)
   {
      return ERROR_BUFFER_OVERFLOW;
   }

   //Copy the list of variable bindings to the response buffer
   osMemcpy(context->response.varBindList, context->request.varBindList,
      context->request.varBindListLen);

   //Save the length of the list
   context->response.varBindListLen = context->request.varBindListLen;

   //Successful processing
   return NO_ERROR;
}


/**
 * @brief Format the variable binding list for Trap-PDU or SNMPv2-Trap-PDU
 * @param[in] context Pointer to the SNMP agent context
 * @param[in] genericTrapType Generic trap type
 * @param[in] specificTrapCode Specific code
 * @param[in] objectList List of object names
 * @param[in] objectListSize Number of entries in the list
 * @return Error code
 **/

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t snmpWriteTrapVarBindingList(SnmpAgentContext *context,
   uint_t genericTrapType, uint_t specificTrapCode,
   const SnmpTrapObject *objectList, uint_t objectListSize)
{
   error_t error;
   uint_t i;
   size_t n;
   systime_t time;
   SnmpMessage *message;
   SnmpVarBind var;

   //Point to the SNMP message
   message = &context->response;

#if (SNMP_V2C_SUPPORT == ENABLED || SNMP_V3_SUPPORT == ENABLED)
   //SNMPv2c or SNMPv3 version?
   if(message->version == SNMP_VERSION_2C || message->version == SNMP_VERSION_3)
   {
      //Get current time
      time = osGetSystemTime64() / 10;

      //Encode the object value using ASN.1 rules
      error = snmpEncodeUnsignedInt32(time, message->buffer, &n);
      //Any error to report?
      if(error)
      {
         return error;
      }

      //The first two variable bindings in the variable binding list of an
      //SNMPv2-Trap-PDU are sysUpTime.0 and snmpTrapOID.0 respectively
      var.oid = sysUpTimeObject;
      var.oidLen = sizeof(sysUpTimeObject);
      var.objClass = ASN1_CLASS_APPLICATION;
      var.objType = MIB_TYPE_TIME_TICKS;
      var.value = message->buffer;
      var.valueLen = n;

      //Append sysUpTime.0 to the variable binding list
      error = snmpWriteVarBinding(context, &var);
      //Any error to report?
      if(error)
      {
         return error;
      }

      //Generic or enterprise-specific trap?
      if(genericTrapType < SNMP_TRAP_ENTERPRISE_SPECIFIC)
      {
         //Retrieve the length of the snmpTraps OID
         n = sizeof(snmpTrapsObject);
         //Copy the OID
         osMemcpy(message->buffer, snmpTrapsObject, n);

         //For generic traps, the SNMPv2 snmpTrapOID parameter shall be
         //the corresponding trap as defined in section 2 of RFC 3418
         message->buffer[n] = genericTrapType + 1;

         //Update the length of the snmpTrapOID parameter
         n++;
      }
      else
      {
         //Retrieve the length of the enterprise OID
         n = context->enterpriseOidLen;

         //For enterprise specific traps, the SNMPv2 snmpTrapOID parameter shall
         //be the concatenation of the SNMPv1 enterprise OID and two additional
         //sub-identifiers, '0' and the SNMPv1 specific trap parameter. Refer
         //to RFC 3584, section 3.1 and RFC 2578, section 8.5
         osMemcpy(message->buffer, context->enterpriseOid, n);

         //Concatenate the '0' sub-identifier
         message->buffer[n++] = 0;

         //Concatenate the specific trap parameter
         message->buffer[n] = specificTrapCode % 128;

         //Loop as long as necessary
         for(i = 1; specificTrapCode > 128; i++)
         {
            //Split the binary representation into 7 bit chunks
            specificTrapCode /= 128;
            //Make room for the new chunk
            osMemmove(message->buffer + n + 1, message->buffer + n, i);
            //Set the most significant bit in the current chunk
            message->buffer[n] = OID_MORE_FLAG | (specificTrapCode % 128);
         }

         //Update the length of the snmpTrapOID parameter
         n += i;
      }

      //The snmpTrapOID.0 variable occurs as the second variable
      //binding in every SNMPv2-Trap-PDU
      var.oid = snmpTrapOidObject;
      var.oidLen = sizeof(snmpTrapOidObject);
      var.objClass = ASN1_CLASS_UNIVERSAL;
      var.objType = ASN1_TYPE_OBJECT_IDENTIFIER;
      var.value = message->buffer;
      var.valueLen = n;

      //Append snmpTrapOID.0 to the variable binding list
      error = snmpWriteVarBinding(context, &var);
      //Any error to report?
      if(error)
      {
         return error;
      }
   }
#endif

   //Loop through the list of objects
   for(i = 0; i < objectListSize; i++)
   {
      //Get object identifier
      var.oid = objectList[i].oid;
      var.oidLen = objectList[i].oidLen;

      //Retrieve object value
      error = snmpGetObjectValue(context, message, &var);
      //Any error to report?
      if(error)
      {
         return error;
      }

      //Append variable binding to the list
      error = snmpWriteVarBinding(context, &var);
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
 * @brief Translate status code
 * @param[in,out] message Pointer to the outgoing SNMP message
 * @param[in] status Status code
 * @param[in] index Index of the variable binding in the list that caused an exception
 * @return error code
 **/

/*@
   requires \valid(message);
   requires \initialized(&message->version);
#if (MIB2_SUPPORT == ENABLED && MIB2_SNMP_GROUP_SUPPORT == ENABLED)
   //The WP model and application layout place message storage outside the global MIB allocation.
   requires \separated(message + (..), &mib2Base);
   requires (status == ERROR_BUFFER_OVERFLOW) ==> \initialized(&mib2Base.snmpGroup.snmpOutTooBigs);
   requires (message->version == SNMP_VERSION_1 && (status == ERROR_OBJECT_NOT_FOUND || status == ERROR_INSTANCE_NOT_FOUND || status == ERROR_ACCESS_DENIED || status == ERROR_AUTHORIZATION_FAILED)) ==> \initialized(&mib2Base.snmpGroup.snmpOutNoSuchNames);
   requires (message->version == SNMP_VERSION_1 && (status == ERROR_WRONG_TYPE || status == ERROR_WRONG_LENGTH || status == ERROR_WRONG_ENCODING || status == ERROR_WRONG_VALUE || status == ERROR_INCONSISTENT_VALUE)) ==> \initialized(&mib2Base.snmpGroup.snmpOutBadValues);
   requires (status == ERROR_READ_FAILED || status == ERROR_WRITE_FAILED || (message->version == SNMP_VERSION_1 && status == ERROR_NOT_WRITABLE)) ==> \initialized(&mib2Base.snmpGroup.snmpOutGenErrs);
#endif
   terminates \true;
   exits \false;
   behavior translate:
      assumes status == NO_ERROR ||
         status == ERROR_BUFFER_OVERFLOW ||
         status == ERROR_OBJECT_NOT_FOUND ||
         status == ERROR_INSTANCE_NOT_FOUND ||
         status == ERROR_ACCESS_DENIED ||
         status == ERROR_AUTHORIZATION_FAILED ||
         status == ERROR_WRONG_TYPE ||
         status == ERROR_WRONG_LENGTH ||
         status == ERROR_WRONG_ENCODING ||
         status == ERROR_WRONG_VALUE ||
         status == ERROR_INCONSISTENT_VALUE ||
         status == ERROR_READ_FAILED ||
         status == ERROR_WRITE_FAILED ||
         status == ERROR_NOT_WRITABLE;
      assigns message->errorStatus \from indirect: status, indirect: message, indirect: message->version;
      assigns message->errorIndex \from index, indirect: status, indirect: message, indirect: message->version;
#if (MIB2_SUPPORT == ENABLED && MIB2_SNMP_GROUP_SUPPORT == ENABLED)
      assigns mib2Base.snmpGroup.snmpOutTooBigs \from mib2Base.snmpGroup.snmpOutTooBigs, indirect: status, indirect: message, indirect: message->version;
      assigns mib2Base.snmpGroup.snmpOutNoSuchNames \from mib2Base.snmpGroup.snmpOutNoSuchNames, indirect: status, indirect: message, indirect: message->version;
      assigns mib2Base.snmpGroup.snmpOutBadValues \from mib2Base.snmpGroup.snmpOutBadValues, indirect: status, indirect: message, indirect: message->version;
      assigns mib2Base.snmpGroup.snmpOutGenErrs \from mib2Base.snmpGroup.snmpOutGenErrs, indirect: status, indirect: message, indirect: message->version;
#endif
      assigns \result \from indirect: status, indirect: message, indirect: message->version;
      ensures \result == NO_ERROR;
      ensures \initialized(&message->errorStatus);
      ensures \initialized(&message->errorIndex);
      ensures status == NO_ERROR ==> message->errorStatus == SNMP_ERROR_NONE;
      ensures status == ERROR_BUFFER_OVERFLOW ==> message->errorStatus == SNMP_ERROR_TOO_BIG;
      ensures status == ERROR_READ_FAILED ==> message->errorStatus == SNMP_ERROR_GENERIC;
      ensures status == ERROR_WRITE_FAILED ==> message->errorStatus == SNMP_ERROR_GENERIC;
      ensures status == ERROR_NOT_WRITABLE ==> message->errorStatus == (message->version == SNMP_VERSION_1 ? SNMP_ERROR_GENERIC : SNMP_ERROR_NOT_WRITABLE);
      ensures status == ERROR_AUTHORIZATION_FAILED ==> message->errorStatus == (message->version == SNMP_VERSION_1 ? SNMP_ERROR_NO_SUCH_NAME : SNMP_ERROR_AUTHORIZATION);
      ensures status == ERROR_OBJECT_NOT_FOUND ==> message->errorStatus == (message->version == SNMP_VERSION_1 ? SNMP_ERROR_NO_SUCH_NAME : SNMP_ERROR_NO_ACCESS);
      ensures status == ERROR_INSTANCE_NOT_FOUND ==> message->errorStatus == (message->version == SNMP_VERSION_1 ? SNMP_ERROR_NO_SUCH_NAME : SNMP_ERROR_NO_ACCESS);
      ensures status == ERROR_ACCESS_DENIED ==> message->errorStatus == (message->version == SNMP_VERSION_1 ? SNMP_ERROR_NO_SUCH_NAME : SNMP_ERROR_NO_ACCESS);
      ensures status == ERROR_WRONG_TYPE ==> message->errorStatus == (message->version == SNMP_VERSION_1 ? SNMP_ERROR_BAD_VALUE : SNMP_ERROR_WRONG_TYPE);
      ensures status == ERROR_WRONG_LENGTH ==> message->errorStatus == (message->version == SNMP_VERSION_1 ? SNMP_ERROR_BAD_VALUE : SNMP_ERROR_WRONG_LENGTH);
      ensures status == ERROR_WRONG_ENCODING ==> message->errorStatus == (message->version == SNMP_VERSION_1 ? SNMP_ERROR_BAD_VALUE : SNMP_ERROR_WRONG_ENCODING);
      ensures status == ERROR_WRONG_VALUE ==> message->errorStatus == (message->version == SNMP_VERSION_1 ? SNMP_ERROR_BAD_VALUE : SNMP_ERROR_WRONG_VALUE);
      ensures status == ERROR_INCONSISTENT_VALUE ==> message->errorStatus == (message->version == SNMP_VERSION_1 ? SNMP_ERROR_BAD_VALUE : SNMP_ERROR_INCONSISTENT_VALUE);
      ensures message->errorIndex == ((status == NO_ERROR || status == ERROR_BUFFER_OVERFLOW ||
         (status == ERROR_AUTHORIZATION_FAILED && message->version != SNMP_VERSION_1)) ? 0 : (int32_t) index);
#if (MIB2_SUPPORT == ENABLED && MIB2_SNMP_GROUP_SUPPORT == ENABLED)
      ensures (status == ERROR_BUFFER_OVERFLOW) ==> mib2Base.snmpGroup.snmpOutTooBigs == (uint32_t)(\old(mib2Base.snmpGroup.snmpOutTooBigs) + 1);
      ensures \initialized{Pre}(&mib2Base.snmpGroup.snmpOutTooBigs) && !(status == ERROR_BUFFER_OVERFLOW) ==> mib2Base.snmpGroup.snmpOutTooBigs == \old(mib2Base.snmpGroup.snmpOutTooBigs);
      ensures (message->version == SNMP_VERSION_1 && (status == ERROR_OBJECT_NOT_FOUND || status == ERROR_INSTANCE_NOT_FOUND || status == ERROR_ACCESS_DENIED || status == ERROR_AUTHORIZATION_FAILED)) ==> mib2Base.snmpGroup.snmpOutNoSuchNames == (uint32_t)(\old(mib2Base.snmpGroup.snmpOutNoSuchNames) + 1);
      ensures \initialized{Pre}(&mib2Base.snmpGroup.snmpOutNoSuchNames) && !(message->version == SNMP_VERSION_1 && (status == ERROR_OBJECT_NOT_FOUND || status == ERROR_INSTANCE_NOT_FOUND || status == ERROR_ACCESS_DENIED || status == ERROR_AUTHORIZATION_FAILED)) ==> mib2Base.snmpGroup.snmpOutNoSuchNames == \old(mib2Base.snmpGroup.snmpOutNoSuchNames);
      ensures (message->version == SNMP_VERSION_1 && (status == ERROR_WRONG_TYPE || status == ERROR_WRONG_LENGTH || status == ERROR_WRONG_ENCODING || status == ERROR_WRONG_VALUE || status == ERROR_INCONSISTENT_VALUE)) ==> mib2Base.snmpGroup.snmpOutBadValues == (uint32_t)(\old(mib2Base.snmpGroup.snmpOutBadValues) + 1);
      ensures \initialized{Pre}(&mib2Base.snmpGroup.snmpOutBadValues) && !(message->version == SNMP_VERSION_1 && (status == ERROR_WRONG_TYPE || status == ERROR_WRONG_LENGTH || status == ERROR_WRONG_ENCODING || status == ERROR_WRONG_VALUE || status == ERROR_INCONSISTENT_VALUE)) ==> mib2Base.snmpGroup.snmpOutBadValues == \old(mib2Base.snmpGroup.snmpOutBadValues);
      ensures (status == ERROR_READ_FAILED || status == ERROR_WRITE_FAILED || (message->version == SNMP_VERSION_1 && status == ERROR_NOT_WRITABLE)) ==> mib2Base.snmpGroup.snmpOutGenErrs == (uint32_t)(\old(mib2Base.snmpGroup.snmpOutGenErrs) + 1);
      ensures \initialized{Pre}(&mib2Base.snmpGroup.snmpOutGenErrs) && !(status == ERROR_READ_FAILED || status == ERROR_WRITE_FAILED || (message->version == SNMP_VERSION_1 && status == ERROR_NOT_WRITABLE)) ==> mib2Base.snmpGroup.snmpOutGenErrs == \old(mib2Base.snmpGroup.snmpOutGenErrs);
#endif
   behavior discard:
      assumes !(status == NO_ERROR ||
         status == ERROR_BUFFER_OVERFLOW ||
         status == ERROR_OBJECT_NOT_FOUND ||
         status == ERROR_INSTANCE_NOT_FOUND ||
         status == ERROR_ACCESS_DENIED ||
         status == ERROR_AUTHORIZATION_FAILED ||
         status == ERROR_WRONG_TYPE ||
         status == ERROR_WRONG_LENGTH ||
         status == ERROR_WRONG_ENCODING ||
         status == ERROR_WRONG_VALUE ||
         status == ERROR_INCONSISTENT_VALUE ||
         status == ERROR_READ_FAILED ||
         status == ERROR_WRITE_FAILED ||
         status == ERROR_NOT_WRITABLE);
      assigns \nothing;
      ensures \result == status;
   complete behaviors;
   disjoint behaviors;
*/
error_t snmpTranslateStatusCode(SnmpMessage *message, error_t status, uint_t index)
{
   //SNMPv1 version?
   if(message->version == SNMP_VERSION_1)
   {
      //Set error-status and error-index fields (refer to RFC 2576, section 4.3)
      switch(status)
      {
      case NO_ERROR:
         //Return noError status code
         message->errorStatus = SNMP_ERROR_NONE;
         message->errorIndex = 0;
         break;

      case ERROR_BUFFER_OVERFLOW:
         //Return tooBig status code
         message->errorStatus = SNMP_ERROR_TOO_BIG;
         message->errorIndex = 0;

         //Total number of SNMP PDUs which were generated by the SNMP protocol
         //entity and for which the value of the error-status field is tooBig
         MIB2_SNMP_INC_COUNTER32(snmpOutTooBigs, 1);
         break;

      case ERROR_OBJECT_NOT_FOUND:
      case ERROR_INSTANCE_NOT_FOUND:
      case ERROR_ACCESS_DENIED:
      case ERROR_AUTHORIZATION_FAILED:
         //Return noSuchName status code
         message->errorStatus = SNMP_ERROR_NO_SUCH_NAME;
         message->errorIndex = index;

         //Total number of SNMP PDUs which were generated by the SNMP protocol
         //entity and for which the value of the error-status field is noSuchName
         MIB2_SNMP_INC_COUNTER32(snmpOutNoSuchNames, 1);
         break;

      case ERROR_WRONG_TYPE:
      case ERROR_WRONG_LENGTH:
      case ERROR_WRONG_ENCODING:
      case ERROR_WRONG_VALUE:
      case ERROR_INCONSISTENT_VALUE:
         //Return badValue status code
         message->errorStatus = SNMP_ERROR_BAD_VALUE;
         message->errorIndex = index;

         //Total number of SNMP PDUs which were generated by the SNMP protocol
         //entity and for which the value of the error-status field is badValue
         MIB2_SNMP_INC_COUNTER32(snmpOutBadValues, 1);
         break;

      case ERROR_READ_FAILED:
      case ERROR_WRITE_FAILED:
      case ERROR_NOT_WRITABLE:
         //Return genError status code
         message->errorStatus = SNMP_ERROR_GENERIC;
         message->errorIndex = index;

         //Total number of SNMP PDUs which were generated by the SNMP protocol
         //entity and for which the value of the error-status field is genError
         MIB2_SNMP_INC_COUNTER32(snmpOutGenErrs, 1);
         break;

      default:
         //If the parsing of the request fails, the SNMP agent discards
         //the message and performs no further actions
         return status;
      }
   }
   //SNMPv2c or SNMPv3 version?
   else
   {
      //Set error-status and error-index fields
      switch(status)
      {
      case NO_ERROR:
         //Return noError status code
         message->errorStatus = SNMP_ERROR_NONE;
         message->errorIndex = 0;
         break;

      case ERROR_BUFFER_OVERFLOW:
         //Return tooBig status code
         message->errorStatus = SNMP_ERROR_TOO_BIG;
         message->errorIndex = 0;

         //Total number of SNMP PDUs which were generated by the SNMP protocol
         //entity and for which the value of the error-status field is tooBig
         MIB2_SNMP_INC_COUNTER32(snmpOutTooBigs, 1);
         break;

      case ERROR_READ_FAILED:
      case ERROR_WRITE_FAILED:
         //Return genError status code
         message->errorStatus = SNMP_ERROR_GENERIC;
         message->errorIndex = index;

         //Total number of SNMP PDUs which were generated by the SNMP protocol
         //entity and for which the value of the error-status field is genError
         MIB2_SNMP_INC_COUNTER32(snmpOutGenErrs, 1);
         break;

      case ERROR_OBJECT_NOT_FOUND:
      case ERROR_INSTANCE_NOT_FOUND:
      case ERROR_ACCESS_DENIED:
         //Return noAccess status code
         message->errorStatus = SNMP_ERROR_NO_ACCESS;
         message->errorIndex = index;
         break;

      case ERROR_WRONG_TYPE:
         //Return wrongType status code
         message->errorStatus = SNMP_ERROR_WRONG_TYPE;
         message->errorIndex = index;
         break;

      case ERROR_WRONG_LENGTH:
         //Return wrongLength status code
         message->errorStatus = SNMP_ERROR_WRONG_LENGTH;
         message->errorIndex = index;
         break;

      case ERROR_WRONG_ENCODING:
         //Return wrongEncoding status code
         message->errorStatus = SNMP_ERROR_WRONG_ENCODING;
         message->errorIndex = index;
         break;

      case ERROR_WRONG_VALUE:
         //Return wrongValue status code
         message->errorStatus = SNMP_ERROR_WRONG_VALUE;
         message->errorIndex = index;
         break;

      case ERROR_INCONSISTENT_VALUE:
         //Return inconsistentValue status code
         message->errorStatus = SNMP_ERROR_INCONSISTENT_VALUE;
         message->errorIndex = index;
         break;

      case ERROR_AUTHORIZATION_FAILED:
         //Return authorizationError status code
         message->errorStatus = SNMP_ERROR_AUTHORIZATION;
         message->errorIndex = 0;
         break;

      case ERROR_NOT_WRITABLE:
         //Return notWritable status code
         message->errorStatus = SNMP_ERROR_NOT_WRITABLE;
         message->errorIndex = index;
         break;

      default:
         //If the parsing of the request fails, the SNMP agent discards
         //the message and performs no further actions
         return status;
      }
   }

   //Successful processing
   return NO_ERROR;
}

#endif
