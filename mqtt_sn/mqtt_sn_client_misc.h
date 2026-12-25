/**
 * @file mqtt_sn_client_misc.h
 * @brief Helper functions for MQTT-SN client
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

#ifndef _MQTT_SN_CLIENT_MISC_H
#define _MQTT_SN_CLIENT_MISC_H

//Dependencies
#include "core/net.h"
#include "mqtt_sn/mqtt_sn_client.h"

/*@
   predicate proofMqttSnFirstTopicMatch{L}(MqttSnClientContext *context, char *name, integer j) =
      0 <= j < MQTT_SN_CLIENT_TOPIC_TABLE_SIZE && strcmp(&context->topicTable[j].topicName[0],name) == 0 &&
      (\forall integer k; 0 <= k < j ==> strcmp(&context->topicTable[k].topicName[0],name) != 0);
*/

/*@
   predicate proofMqttSnFirstPredefName{L}(MqttSnClientContext *context, char *name, integer j) =
      0 <= j < context->predefinedTopicTableSize && strcmp(context->predefinedTopicTable[j].topicName,name) == 0 &&
      (\forall integer k; 0 <= k < j ==> strcmp(context->predefinedTopicTable[k].topicName,name) != 0);
*/

//C++ guard
#ifdef __cplusplus
extern "C" {
#endif

//MQTT-SN client related functions
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t mqttSnClientProcessEvents(MqttSnClientContext *context,
   systime_t timeout);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
MqttSnReturnCode mqttSnDeliverPublishMessage(MqttSnClientContext *context,
   MqttSnFlags flags, uint16_t topicId, const uint8_t *data, size_t dataLen);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \false;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t mqttSnClientAddTopic(MqttSnClientContext *context,
   const char_t *topicName, uint16_t topicId);

/*@
#if (MQTT_SN_CLIENT_TOPIC_TABLE_SIZE > 0)
   requires MQTT_SN_CLIENT_TOPIC_TABLE_SIZE <= 0xFFFFFFFF;
   requires MQTT_SN_CLIENT_TOPIC_TABLE_SIZE > 0 ==> \valid_read(context);
   requires MQTT_SN_CLIENT_TOPIC_TABLE_SIZE > 0 ==> valid_read_string(topicName);
   requires MQTT_SN_CLIENT_TOPIC_TABLE_SIZE > 0 ==> \initialized(topicName+(0 .. strlen(topicName)));
   requires \forall integer j; 0 <= j < MQTT_SN_CLIENT_TOPIC_TABLE_SIZE && (\forall integer k; 0 <= k < j ==> strcmp(&context->topicTable[k].topicName[0],topicName) != 0) ==> valid_read_string(&context->topicTable[j].topicName[0]);
   requires \forall integer j; 0 <= j < MQTT_SN_CLIENT_TOPIC_TABLE_SIZE && (\forall integer k; 0 <= k < j ==> strcmp(&context->topicTable[k].topicName[0],topicName) != 0) ==> strlen(&context->topicTable[j].topicName[0]) <= MQTT_SN_CLIENT_MAX_TOPIC_NAME_LEN;
   requires \forall integer j; 0 <= j < MQTT_SN_CLIENT_TOPIC_TABLE_SIZE && (\forall integer k; 0 <= k < j ==> strcmp(&context->topicTable[k].topicName[0],topicName) != 0) ==> \initialized(&context->topicTable[j].topicName[0]+(0 .. strlen(&context->topicTable[j].topicName[0])));
   requires \forall integer j; proofMqttSnFirstTopicMatch(context,topicName,j) ==> \valid(&context->topicTable[j].topicName[0]);
   terminates \true;
   exits \false;
   assigns context->topicTable[0 .. MQTT_SN_CLIENT_TOPIC_TABLE_SIZE-1].topicName[0] \from context->topicTable[0 .. MQTT_SN_CLIENT_TOPIC_TABLE_SIZE-1].topicName[0],indirect:context,indirect:topicName,indirect:topicName[0 .. strlen(topicName)],indirect:context->topicTable[0 .. MQTT_SN_CLIENT_TOPIC_TABLE_SIZE-1].topicName[0 .. MQTT_SN_CLIENT_MAX_TOPIC_NAME_LEN];
   assigns \result \from indirect:context,indirect:topicName,indirect:topicName[0 .. strlen(topicName)],indirect:context->topicTable[0 .. MQTT_SN_CLIENT_TOPIC_TABLE_SIZE-1].topicName[0 .. MQTT_SN_CLIENT_MAX_TOPIC_NAME_LEN];
   ensures \result == NO_ERROR || \result == ERROR_NOT_FOUND;
   ensures (\result == NO_ERROR) <==> (\exists integer j; proofMqttSnFirstTopicMatch{Pre}(context,topicName,j));
   ensures \forall integer j; proofMqttSnFirstTopicMatch{Pre}(context,topicName,j) ==> context->topicTable[j].topicName[0] == 0 && \initialized(&context->topicTable[j].topicName[0]);
   ensures \forall integer j; 0 <= j < MQTT_SN_CLIENT_TOPIC_TABLE_SIZE && !proofMqttSnFirstTopicMatch{Pre}(context,topicName,j) ==> context->topicTable[j].topicName[0] == \old(context->topicTable[j].topicName[0]);
   ensures \forall integer j; 0 <= j < MQTT_SN_CLIENT_TOPIC_TABLE_SIZE && !proofMqttSnFirstTopicMatch{Pre}(context,topicName,j) ==> (\initialized(&context->topicTable[j].topicName[0]) <==> \at(\initialized(&context->topicTable[j].topicName[0]),Pre));
#else
   terminates \true;
   exits \false;
   assigns \result \from \nothing;
   ensures \result == ERROR_NOT_FOUND;
#endif
*/
error_t mqttSnClientDeleteTopic(MqttSnClientContext *context,
   const char_t *topicName);

/*@
   requires topicId != 0 ==> \valid_read(context);
   requires topicId != 0 ==> (\forall integer k; 0 <= k < MQTT_SN_CLIENT_TOPIC_TABLE_SIZE ==> \initialized(&context->topicTable[k].topicId));
   terminates \true;
   exits \false;
   behavior invalid:
      assumes topicId == 0;
      assigns \result \from indirect:topicId;
      ensures \result == \null;
   behavior search:
      assumes topicId != 0;
      assigns \result \from context,topicId,context->topicTable[0 .. MQTT_SN_CLIENT_TOPIC_TABLE_SIZE-1].topicId,indirect:context,indirect:topicId,indirect:context->topicTable[0 .. MQTT_SN_CLIENT_TOPIC_TABLE_SIZE-1].topicId;
      ensures (\forall integer k; 0 <= k < MQTT_SN_CLIENT_TOPIC_TABLE_SIZE ==> context->topicTable[k].topicId != topicId) ==> \result == \null;
      ensures !(\forall integer k; 0 <= k < MQTT_SN_CLIENT_TOPIC_TABLE_SIZE ==> context->topicTable[k].topicId != topicId) ==> (\exists integer k; 0 <= k < MQTT_SN_CLIENT_TOPIC_TABLE_SIZE && context->topicTable[k].topicId == topicId && (\forall integer j; 0 <= j < k ==> context->topicTable[j].topicId != topicId) && \result == &context->topicTable[k].topicName[0]);
   complete behaviors;
   disjoint behaviors;
*/
const char_t *mqttSnClientFindTopicId(MqttSnClientContext *context,
   uint16_t topicId);

/*@
#if (MQTT_SN_CLIENT_TOPIC_TABLE_SIZE > 0)
   requires MQTT_SN_CLIENT_TOPIC_TABLE_SIZE <= 0xFFFFFFFF;
   requires topicName != \null ==> \valid_read(context);
   requires topicName != \null && MQTT_SN_CLIENT_TOPIC_TABLE_SIZE > 0 ==> valid_read_string(topicName);
   requires topicName != \null && MQTT_SN_CLIENT_TOPIC_TABLE_SIZE > 0 ==> \initialized(topicName+(0 .. strlen(topicName)));
   requires \forall integer j; topicName != \null && 0 <= j < MQTT_SN_CLIENT_TOPIC_TABLE_SIZE && (\forall integer k; 0 <= k < j ==> strcmp(&context->topicTable[k].topicName[0],topicName) != 0) ==> valid_read_string(&context->topicTable[j].topicName[0]);
   requires \forall integer j; topicName != \null && 0 <= j < MQTT_SN_CLIENT_TOPIC_TABLE_SIZE && (\forall integer k; 0 <= k < j ==> strcmp(&context->topicTable[k].topicName[0],topicName) != 0) ==> \initialized((&context->topicTable[j].topicName[0])+(0 .. strlen(&context->topicTable[j].topicName[0])));
   requires \forall integer j; topicName != \null && 0 <= j < MQTT_SN_CLIENT_TOPIC_TABLE_SIZE && (\forall integer k; 0 <= k < j ==> strcmp(&context->topicTable[k].topicName[0],topicName) != 0) ==> strlen(&context->topicTable[j].topicName[0]) <= MQTT_SN_CLIENT_MAX_TOPIC_NAME_LEN;
   requires topicName != \null ==> (\forall integer j; proofMqttSnFirstTopicMatch(context,topicName,j) ==> \initialized(&context->topicTable[j].topicId));
   terminates \true;
   exits \false;
   behavior absent:
      assumes topicName == \null;
      assigns \result \from indirect:topicName;
      ensures \result == MQTT_SN_INVALID_TOPIC_ID;
   behavior search:
      assumes topicName != \null;
      assigns \result \from context->topicTable[0 .. MQTT_SN_CLIENT_TOPIC_TABLE_SIZE-1].topicId,indirect:context,indirect:topicName,indirect:topicName[0 .. strlen(topicName)],indirect:context->topicTable[0 .. MQTT_SN_CLIENT_TOPIC_TABLE_SIZE-1].topicName[0 .. MQTT_SN_CLIENT_MAX_TOPIC_NAME_LEN];
      ensures (\forall integer j; 0 <= j < MQTT_SN_CLIENT_TOPIC_TABLE_SIZE ==> strcmp(&context->topicTable[j].topicName[0],topicName) != 0) ==> \result == MQTT_SN_INVALID_TOPIC_ID;
      ensures \forall integer j; proofMqttSnFirstTopicMatch(context,topicName,j) ==> \result == context->topicTable[j].topicId;
   complete behaviors;
   disjoint behaviors;
#else
   terminates \true;
   exits \false;
   assigns \result \from \nothing;
   ensures \result == MQTT_SN_INVALID_TOPIC_ID;
#endif
*/
uint16_t mqttSnClientFindTopicName(MqttSnClientContext *context,
   const char_t *topicName);

/*@
   requires topicId != 0 ==> \valid_read(context);
   requires topicId != 0 ==> \initialized(&context->predefinedTopicTableSize);
   requires topicId != 0 && context->predefinedTopicTableSize > 0 ==> \initialized(&context->predefinedTopicTable);
   requires topicId != 0 && context->predefinedTopicTableSize > 0 ==> \valid_read(context->predefinedTopicTable + (0 .. context->predefinedTopicTableSize-1));
   requires topicId != 0 ==> (\forall integer k; 0 <= k < context->predefinedTopicTableSize ==> \initialized(&context->predefinedTopicTable[k].topicId));
   requires topicId != 0 ==> (\forall integer k; 0 <= k < context->predefinedTopicTableSize && context->predefinedTopicTable[k].topicId == topicId && (\forall integer j; 0 <= j < k ==> context->predefinedTopicTable[j].topicId != topicId) ==> \initialized(&context->predefinedTopicTable[k].topicName));
   requires topicId != 0 ==> (\forall integer k; 0 <= k < context->predefinedTopicTableSize && context->predefinedTopicTable[k].topicId == topicId && (\forall integer j; 0 <= j < k ==> context->predefinedTopicTable[j].topicId != topicId) ==> (context->predefinedTopicTable[k].topicName == \null || \object_pointer(context->predefinedTopicTable[k].topicName)));
   terminates \true;
   exits \false;
   behavior invalid:
      assumes topicId == 0;
      assigns \result \from indirect:topicId;
      ensures \result == \null;
   behavior empty:
      assumes topicId != 0 && context->predefinedTopicTableSize == 0;
      assigns \result \from indirect:topicId,indirect:context,indirect:context->predefinedTopicTableSize;
      ensures \result == \null;
   behavior search:
      assumes topicId != 0 && context->predefinedTopicTableSize > 0;
      assigns \result \from context,topicId,context->predefinedTopicTable[0 .. context->predefinedTopicTableSize-1].topicId,indirect:context,indirect:topicId,indirect:context->predefinedTopicTable[0 .. context->predefinedTopicTableSize-1].topicId,context->predefinedTopicTable[0 .. context->predefinedTopicTableSize-1].topicName,context->predefinedTopicTable,indirect:context->predefinedTopicTable,indirect:context->predefinedTopicTableSize;
      ensures (\forall integer k; 0 <= k < context->predefinedTopicTableSize ==> context->predefinedTopicTable[k].topicId != topicId) ==> \result == \null;
      ensures !(\forall integer k; 0 <= k < context->predefinedTopicTableSize ==> context->predefinedTopicTable[k].topicId != topicId) ==> (\exists integer k; 0 <= k < context->predefinedTopicTableSize && context->predefinedTopicTable[k].topicId == topicId && (\forall integer j; 0 <= j < k ==> context->predefinedTopicTable[j].topicId != topicId) && \result == context->predefinedTopicTable[k].topicName);
   complete behaviors;
   disjoint behaviors;
*/
const char_t *mqttSnClientFindPredefTopicId(MqttSnClientContext *context,
   uint16_t topicId);

/*@
   requires topicName != \null ==> \valid_read(context);
   requires topicName != \null ==> \initialized(&context->predefinedTopicTableSize);
   requires topicName != \null && context->predefinedTopicTableSize > 0 ==> \initialized(&context->predefinedTopicTable);
   requires topicName != \null && context->predefinedTopicTableSize > 0 ==> valid_read_string(topicName);
   requires topicName != \null && context->predefinedTopicTableSize > 0 ==> \initialized(topicName+(0 .. strlen(topicName)));
   requires \forall integer j; topicName != \null && 0 <= j < context->predefinedTopicTableSize && (\forall integer k; 0 <= k < j ==> strcmp(context->predefinedTopicTable[k].topicName,topicName) != 0) ==> \valid_read(context->predefinedTopicTable+j);
   requires \forall integer j; topicName != \null && 0 <= j < context->predefinedTopicTableSize && (\forall integer k; 0 <= k < j ==> strcmp(context->predefinedTopicTable[k].topicName,topicName) != 0) ==> \initialized(&context->predefinedTopicTable[j].topicName);
   requires \forall integer j; topicName != \null && 0 <= j < context->predefinedTopicTableSize && (\forall integer k; 0 <= k < j ==> strcmp(context->predefinedTopicTable[k].topicName,topicName) != 0) ==> valid_read_string(context->predefinedTopicTable[j].topicName);
   requires \forall integer j; topicName != \null && 0 <= j < context->predefinedTopicTableSize && (\forall integer k; 0 <= k < j ==> strcmp(context->predefinedTopicTable[k].topicName,topicName) != 0) ==> \initialized((context->predefinedTopicTable[j].topicName)+(0 .. strlen(context->predefinedTopicTable[j].topicName)));
   requires topicName != \null ==> (\forall integer j; proofMqttSnFirstPredefName(context,topicName,j) ==> \initialized(&context->predefinedTopicTable[j].topicId));
   terminates \true;
   exits \false;
   behavior absent:
      assumes topicName == \null;
      assigns \result \from indirect:topicName;
      ensures \result == MQTT_SN_INVALID_TOPIC_ID;
   behavior empty:
      assumes topicName != \null && context->predefinedTopicTableSize == 0;
      assigns \result \from indirect:topicName,indirect:context,indirect:context->predefinedTopicTableSize;
      ensures \result == MQTT_SN_INVALID_TOPIC_ID;
   behavior search:
      assumes topicName != \null && context->predefinedTopicTableSize > 0;
      assigns \result \from context->predefinedTopicTable[0 .. context->predefinedTopicTableSize-1].topicId,indirect:context,indirect:topicName,indirect:topicName[0 .. strlen(topicName)],indirect:context->predefinedTopicTable[0 .. context->predefinedTopicTableSize-1].topicName[0 .. ],indirect:context->predefinedTopicTableSize,indirect:context->predefinedTopicTable,indirect:context->predefinedTopicTable[0 .. context->predefinedTopicTableSize-1].topicName;
      ensures (\forall integer j; 0 <= j < context->predefinedTopicTableSize ==> strcmp(context->predefinedTopicTable[j].topicName,topicName) != 0) ==> \result == MQTT_SN_INVALID_TOPIC_ID;
      ensures \forall integer j; proofMqttSnFirstPredefName(context,topicName,j) ==> \result == context->predefinedTopicTable[j].topicId;
   complete behaviors;
   disjoint behaviors;
*/
uint16_t mqttSnClientFindPredefTopicName(MqttSnClientContext *context,
   const char_t *topicName);

/*@
   requires \valid(&context->msgId);
   requires \initialized(&context->msgId);
   terminates \true;
   exits \false;
   assigns context->msgId,\result \from context->msgId,indirect:context,indirect:context->msgId;
   ensures \result == (\old(context->msgId) < UINT16_MAX ? \old(context->msgId)+1 : 1);
   ensures context->msgId == \result;
   ensures 1 <= \result <= UINT16_MAX;
   ensures \initialized(&context->msgId);
*/
uint16_t mqttSnClientGenerateMessageId(MqttSnClientContext *context);

/*@
   requires \valid(context);
   requires \forall integer k; 0 <= k < MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE ==> \initialized(&context->msgIdTable[k].ownership);
   requires \forall integer k; 0 <= k < MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE && context->msgIdTable[k].ownership != 0 ==> \initialized(&context->msgIdTable[k].msgId);
   terminates \true;
   exits \false;
   assigns \result, context->msgIdTable[0 .. ((!(\exists integer k; 0 <= k < MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE && (context->msgIdTable[k].ownership != 0 && context->msgIdTable[k].msgId == msgId)) && !(\forall integer k; 0 <= k < MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE ==> context->msgIdTable[k].ownership != 0)) ? MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE-1 : -1)].ownership, context->msgIdTable[0 .. ((!(\exists integer k; 0 <= k < MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE && (context->msgIdTable[k].ownership != 0 && context->msgIdTable[k].msgId == msgId)) && !(\forall integer k; 0 <= k < MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE ==> context->msgIdTable[k].ownership != 0)) ? MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE-1 : -1)].msgId;
   behavior present:
      assumes (\exists integer k; 0 <= k < MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE && (context->msgIdTable[k].ownership != 0 && context->msgIdTable[k].msgId == msgId));
      assigns \result \from indirect:context,indirect:msgId,indirect:context->msgIdTable[0 .. MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE-1].ownership,indirect:context->msgIdTable[0 .. MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE-1].msgId;
      ensures \result == NO_ERROR;
   behavior full:
      assumes !(\exists integer k; 0 <= k < MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE && (context->msgIdTable[k].ownership != 0 && context->msgIdTable[k].msgId == msgId)) && (\forall integer k; 0 <= k < MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE ==> context->msgIdTable[k].ownership != 0);
      assigns \result \from indirect:context,indirect:msgId,indirect:context->msgIdTable[0 .. MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE-1].ownership,indirect:context->msgIdTable[0 .. MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE-1].msgId;
      ensures \result == ERROR_OUT_OF_RESOURCES;
   behavior update:
      assumes !(\exists integer k; 0 <= k < MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE && (context->msgIdTable[k].ownership != 0 && context->msgIdTable[k].msgId == msgId)) && !(\forall integer k; 0 <= k < MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE ==> context->msgIdTable[k].ownership != 0);
      assigns context->msgIdTable[0 .. MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE-1].ownership \from context->msgIdTable[0 .. MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE-1].ownership,indirect:context,indirect:msgId,indirect:context->msgIdTable[0 .. MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE-1].ownership,indirect:context->msgIdTable[0 .. MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE-1].msgId;
      assigns context->msgIdTable[0 .. MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE-1].msgId \from context->msgIdTable[0 .. MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE-1].msgId,msgId,indirect:context,indirect:msgId,indirect:context->msgIdTable[0 .. MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE-1].ownership,indirect:context->msgIdTable[0 .. MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE-1].msgId;
      assigns \result \from indirect:context,indirect:msgId,indirect:context->msgIdTable[0 .. MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE-1].ownership,indirect:context->msgIdTable[0 .. MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE-1].msgId;
      ensures \result == NO_ERROR;
      ensures (\exists integer k; 0 <= k < MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE && \old(context->msgIdTable[k].ownership) == 0 && (\forall integer j; 0 <= j < k ==> \old(context->msgIdTable[j].ownership) != 0) && context->msgIdTable[k].ownership == TRUE && context->msgIdTable[k].msgId == msgId && (\forall integer j; 0 <= j < MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE && j != k ==> context->msgIdTable[j].ownership == \old(context->msgIdTable[j].ownership)));
      ensures (\exists integer k; 0 <= k < MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE && \old(context->msgIdTable[k].ownership) == 0 && (\forall integer j; 0 <= j < k ==> \old(context->msgIdTable[j].ownership) != 0) && context->msgIdTable[k].ownership == TRUE && context->msgIdTable[k].msgId == msgId && \initialized(&context->msgIdTable[k].msgId) && (\forall integer j; 0 <= j < MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE && j != k ==> (context->msgIdTable[j].ownership == \old(context->msgIdTable[j].ownership) && (\initialized(&context->msgIdTable[j].msgId) <==> \initialized{Pre}(\at(&context->msgIdTable[j].msgId,Pre))) && (\initialized{Pre}(\at(&context->msgIdTable[j].msgId,Pre)) ==> context->msgIdTable[j].msgId == \old(context->msgIdTable[j].msgId)))));
      ensures (\forall integer k; 0 <= k < MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE ==> \initialized(&context->msgIdTable[k].ownership));
   complete behaviors;
   disjoint behaviors;
*/
error_t mqttSnClientStoreMessageId(MqttSnClientContext *context,
   uint16_t msgId);

/*@
   requires \valid(context);
   requires \forall integer k; 0 <= k < MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE ==> \initialized(&context->msgIdTable[k].ownership);
   requires \forall integer k; 0 <= k < MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE && context->msgIdTable[k].ownership != 0 ==> \initialized(&context->msgIdTable[k].msgId);
   terminates \true;
   exits \false;
   assigns \result, context->msgIdTable[0 .. (((\exists integer k; 0 <= k < MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE && (context->msgIdTable[k].ownership != 0 && context->msgIdTable[k].msgId == msgId))) ? MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE-1 : -1)].ownership, context->msgIdTable[0 .. (((\exists integer k; 0 <= k < MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE && (context->msgIdTable[k].ownership != 0 && context->msgIdTable[k].msgId == msgId))) ? MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE-1 : -1)].msgId;
   behavior absent:
      assumes !(\exists integer k; 0 <= k < MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE && (context->msgIdTable[k].ownership != 0 && context->msgIdTable[k].msgId == msgId));
      assigns \result \from indirect:context,indirect:msgId,indirect:context->msgIdTable[0 .. MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE-1].ownership,indirect:context->msgIdTable[0 .. MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE-1].msgId;
      ensures \result == ERROR_NOT_FOUND;
   behavior update:
      assumes (\exists integer k; 0 <= k < MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE && (context->msgIdTable[k].ownership != 0 && context->msgIdTable[k].msgId == msgId));
      assigns context->msgIdTable[0 .. MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE-1].ownership \from context->msgIdTable[0 .. MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE-1].ownership,indirect:context,indirect:msgId,indirect:context->msgIdTable[0 .. MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE-1].ownership,indirect:context->msgIdTable[0 .. MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE-1].msgId;
      assigns context->msgIdTable[0 .. MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE-1].msgId \from context->msgIdTable[0 .. MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE-1].msgId,msgId,indirect:context,indirect:msgId,indirect:context->msgIdTable[0 .. MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE-1].ownership,indirect:context->msgIdTable[0 .. MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE-1].msgId;
      assigns \result \from indirect:context,indirect:msgId,indirect:context->msgIdTable[0 .. MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE-1].ownership,indirect:context->msgIdTable[0 .. MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE-1].msgId;
      ensures \result == NO_ERROR;
      ensures (\exists integer k; 0 <= k < MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE && (\old(context->msgIdTable[k].ownership) != 0 && \old(context->msgIdTable[k].msgId) == msgId) && (\forall integer j; 0 <= j < k ==> !(\old(context->msgIdTable[j].ownership) != 0 && \old(context->msgIdTable[j].msgId) == msgId)) && context->msgIdTable[k].ownership == FALSE && context->msgIdTable[k].msgId == 0 && (\forall integer j; 0 <= j < MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE && j != k ==> (context->msgIdTable[j].ownership == \old(context->msgIdTable[j].ownership) && (\old(context->msgIdTable[j].ownership) != 0 ==> context->msgIdTable[j].msgId == \old(context->msgIdTable[j].msgId)))));
      ensures (\exists integer k; 0 <= k < MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE && (\old(context->msgIdTable[k].ownership) != 0 && \old(context->msgIdTable[k].msgId) == msgId) && (\forall integer j; 0 <= j < k ==> !(\old(context->msgIdTable[j].ownership) != 0 && \old(context->msgIdTable[j].msgId) == msgId)) && context->msgIdTable[k].ownership == FALSE && context->msgIdTable[k].msgId == 0 && \initialized(&context->msgIdTable[k].msgId) && (\forall integer j; 0 <= j < MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE && j != k ==> (context->msgIdTable[j].ownership == \old(context->msgIdTable[j].ownership) && (\initialized(&context->msgIdTable[j].msgId) <==> \initialized{Pre}(\at(&context->msgIdTable[j].msgId,Pre))) && (\initialized{Pre}(\at(&context->msgIdTable[j].msgId,Pre)) ==> context->msgIdTable[j].msgId == \old(context->msgIdTable[j].msgId)))));
      ensures (\forall integer k; 0 <= k < MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE ==> \initialized(&context->msgIdTable[k].ownership));
   complete behaviors;
   disjoint behaviors;
*/
error_t mqttSnClientDiscardMessageId(MqttSnClientContext *context,
   uint16_t msgId);

/*@
   requires \valid_read(context);
   requires \forall integer k; 0 <= k < MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE ==> \initialized(&context->msgIdTable[k].ownership);
   requires \forall integer k; 0 <= k < MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE && context->msgIdTable[k].ownership != 0 ==> \initialized(&context->msgIdTable[k].msgId);
   terminates \true;
   exits \false;
   assigns \result \from indirect:context,indirect:msgId,indirect:context->msgIdTable[0 .. MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE-1].ownership,indirect:context->msgIdTable[0 .. MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE-1].msgId;
   ensures \result == FALSE || \result == TRUE;
   ensures (\result == TRUE) <==> (\exists integer k; 0 <= k < MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE && context->msgIdTable[k].ownership != 0 && context->msgIdTable[k].msgId == msgId);
*/
bool_t mqttSnClientIsDuplicateMessageId(MqttSnClientContext *context,
   uint16_t msgId);

/*@
   requires valid_read_string(topicName);
   requires \initialized(topicName+(0 .. strlen(topicName)));
   terminates \true;
   exits \false;
   assigns \result \from indirect:topicName,indirect:topicName[0 .. strlen(topicName)];
   ensures \result == FALSE || \result == TRUE;
   ensures (\result == TRUE) <==> (strlen(topicName) == 2 && !strchr(topicName, '#') && !strchr(topicName, '+'));
   ensures strlen(topicName) == 2 ==> ((\result == TRUE) <==> (topicName[0] != '#' && topicName[0] != '+' && topicName[1] != '#' && topicName[1] != '+'));
*/
bool_t mqttSnClientIsShortTopicName(const char_t *topicName);

//C++ guard
#ifdef __cplusplus
}
#endif

#endif
