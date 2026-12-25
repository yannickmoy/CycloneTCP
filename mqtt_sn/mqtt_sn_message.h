/**
 * @file mqtt_sn_message.h
 * @brief MQTT-SN message formatting and parsing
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

#ifndef _MQTT_SN_MESSAGE_H
#define _MQTT_SN_MESSAGE_H

//Dependencies
#include "core/net.h"
#include "mqtt_sn/mqtt_sn_common.h"

//Maximum size of MQTT-SN messages
#ifndef MQTT_SN_MAX_MSG_SIZE
   #define MQTT_SN_MAX_MSG_SIZE 1024
#elif (MQTT_SN_MAX_MSG_SIZE < 16)
   #error MQTT_SN_MAX_MSG_SIZE parameter is not valid
#endif

//C++ guard
#ifdef __cplusplus
extern "C" {
#endif


/**
 * @brief MQTT-SN message
 **/

typedef struct
{
   uint8_t buffer[MQTT_SN_MAX_MSG_SIZE + 1];
   size_t length;
   size_t pos;
} MqttSnMessage;


//MQTT-SN related functions
/*@
   requires \valid(message);
   requires length <= MQTT_SN_MAX_MSG_SIZE - sizeof(MqttSnExtHeader);
   requires \initialized(message->buffer + (0 .. length-1));
   terminates \true;
   exits \false;
   assigns message->buffer[0 .. length +
      (length + sizeof(MqttSnHeader) < UINT8_MAX ? sizeof(MqttSnHeader) : sizeof(MqttSnExtHeader))],
      message->length
      \from length, type, message->buffer[0 .. length-1],
      indirect:message, indirect:length;
   assigns \result \from \nothing;
   ensures \result == NO_ERROR;
   ensures message->length <= MQTT_SN_MAX_MSG_SIZE;
   ensures \initialized(&message->length);
   ensures \initialized(message->buffer + (0 .. message->length));
*/
error_t mqttSnFormatHeader(MqttSnMessage *message, MqttSnMsgType type,
   size_t length);

/*@
   requires \valid(message);
   terminates \true;
   exits \false;
   assigns message->buffer[0 .. sizeof(MqttSnSearchGw) + sizeof(MqttSnHeader)],
      message->length \from indirect:message;
   assigns \result \from \nothing;
   ensures \result == NO_ERROR;
   ensures message->length <= MQTT_SN_MAX_MSG_SIZE;
   ensures \initialized(&message->length);
   ensures \initialized(message->buffer + (0 .. message->length));
*/
error_t mqttSnFormatSearchGw(MqttSnMessage *message,
   uint8_t radius);

/*@
requires \valid(message);
   requires valid_read_string(clientId);
   requires \initialized(clientId + (0 .. strlen(clientId)));
   requires \initialized(&flags);
   requires strlen(clientId) <= MQTT_SN_MAX_MSG_SIZE - sizeof(MqttSnConnect) - sizeof(MqttSnExtHeader);
   requires \separated(message, clientId + (0 .. strlen(clientId)));
   terminates \false;
   exits \true;
   //Effects remain open; this pass checks RTE and callee requirements.
*/
error_t mqttSnFormatConnect(MqttSnMessage *message, MqttSnFlags flags,
   uint16_t duration, const char_t *clientId);

/*@
   requires \valid(message);
   requires valid_read_string(topicName);
   requires \initialized(topicName + (0 .. strlen(topicName)));
   requires topicName[0] != '\0' ==> \initialized(&flags);
   //Reserve the flags byte and the largest header; buffer has an extra NUL byte.
   requires strlen(topicName) <= MQTT_SN_MAX_MSG_SIZE -
      sizeof(MqttSnWillTopic) - sizeof(MqttSnExtHeader);
   //The flags/string writes must preserve the nonempty source until strlen.
   requires topicName[0] != '\0' ==>
      \separated(message, topicName + (0 .. strlen(topicName)));
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t mqttSnFormatWillTopic(MqttSnMessage *message, MqttSnFlags flags,
   const char_t *topicName);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t mqttSnFormatWillMsg(MqttSnMessage *message, const void *data,
   size_t dataLen);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t mqttSnFormatRegister(MqttSnMessage *message,
   uint16_t msgId, uint16_t topicId, const char_t *topicName);

/*@
   requires \valid(message);
   terminates \true;
   exits \false;
   assigns message->buffer[0 .. sizeof(MqttSnRegAck) + sizeof(MqttSnHeader)],
      message->length \from msgId, topicId, returnCode, indirect:message;
   assigns \result \from \nothing;
   ensures \result == NO_ERROR;
   ensures message->length <= MQTT_SN_MAX_MSG_SIZE;
   ensures \initialized(&message->length);
   ensures \initialized(message->buffer + (0 .. message->length));
*/
error_t mqttSnFormatRegAck(MqttSnMessage *message, uint16_t msgId,
   uint16_t topicId, MqttSnReturnCode returnCode);

/*@
requires \valid(message);
   requires \initialized(&flags);
   requires flags.topicIdType == MQTT_SN_SHORT_TOPIC_NAME && topicName != \null ==> valid_read_string(topicName);
   requires flags.topicIdType == MQTT_SN_SHORT_TOPIC_NAME && topicName != \null ==> \initialized(topicName + (0 .. strlen(topicName)));
   requires flags.topicIdType == MQTT_SN_SHORT_TOPIC_NAME && topicName != \null ==> \separated(message,topicName + (0 .. strlen(topicName)));
   requires (flags.topicIdType == MQTT_SN_NORMAL_TOPIC_ID || flags.topicIdType == MQTT_SN_PREDEFINED_TOPIC_ID || (flags.topicIdType == MQTT_SN_SHORT_TOPIC_NAME && topicName != \null && strlen(topicName) == 2)) ==> dataLen <= MQTT_SN_MAX_MSG_SIZE-sizeof(MqttSnPublish)-sizeof(MqttSnExtHeader);
   requires (flags.topicIdType == MQTT_SN_NORMAL_TOPIC_ID || flags.topicIdType == MQTT_SN_PREDEFINED_TOPIC_ID || (flags.topicIdType == MQTT_SN_SHORT_TOPIC_NAME && topicName != \null && strlen(topicName) == 2)) ==> valid_read_or_empty(data,dataLen);
   requires (flags.topicIdType == MQTT_SN_NORMAL_TOPIC_ID || flags.topicIdType == MQTT_SN_PREDEFINED_TOPIC_ID || (flags.topicIdType == MQTT_SN_SHORT_TOPIC_NAME && topicName != \null && strlen(topicName) == 2)) ==> \initialized(data + (0 .. dataLen-1));
   requires (flags.topicIdType == MQTT_SN_NORMAL_TOPIC_ID || flags.topicIdType == MQTT_SN_PREDEFINED_TOPIC_ID || (flags.topicIdType == MQTT_SN_SHORT_TOPIC_NAME && topicName != \null && strlen(topicName) == 2)) ==> \separated(message,data + (0 .. dataLen-1));
   terminates \false;
   exits \true;
   //Effects remain open; this pass checks RTE and callee requirements.
*/
error_t mqttSnFormatPublish(MqttSnMessage *message, MqttSnFlags flags,
   uint16_t msgId, uint16_t topicId, const char_t *topicName,
   const uint8_t *data, size_t dataLen);

/*@
   requires \valid(message);
   terminates \true;
   exits \false;
   assigns message->buffer[0 .. sizeof(MqttSnPubAck) + sizeof(MqttSnHeader)],
      message->length \from msgId, topicId, returnCode, indirect:message;
   assigns \result \from \nothing;
   ensures \result == NO_ERROR;
   ensures message->length <= MQTT_SN_MAX_MSG_SIZE;
   ensures \initialized(&message->length);
   ensures \initialized(message->buffer + (0 .. message->length));
*/
error_t mqttSnFormatPubAck(MqttSnMessage *message, uint16_t msgId,
   uint16_t topicId, MqttSnReturnCode returnCode);

/*@
   requires \valid(message);
   terminates \true;
   exits \false;
   assigns message->buffer[0 .. sizeof(MqttSnPubRec) + sizeof(MqttSnHeader)],
      message->length \from msgId, indirect:message;
   assigns \result \from \nothing;
   ensures \result == NO_ERROR;
   ensures message->length <= MQTT_SN_MAX_MSG_SIZE;
   ensures \initialized(&message->length);
   ensures \initialized(message->buffer + (0 .. message->length));
*/
error_t mqttSnFormatPubRec(MqttSnMessage *message, uint16_t msgId);
/*@
   requires \valid(message);
   terminates \true;
   exits \false;
   assigns message->buffer[0 .. sizeof(MqttSnPubRel) + sizeof(MqttSnHeader)],
      message->length \from msgId, indirect:message;
   assigns \result \from \nothing;
   ensures \result == NO_ERROR;
   ensures message->length <= MQTT_SN_MAX_MSG_SIZE;
   ensures \initialized(&message->length);
   ensures \initialized(message->buffer + (0 .. message->length));
*/
error_t mqttSnFormatPubRel(MqttSnMessage *message, uint16_t msgId);
/*@
   requires \valid(message);
   terminates \true;
   exits \false;
   assigns message->buffer[0 .. sizeof(MqttSnPubComp) + sizeof(MqttSnHeader)],
      message->length \from msgId, indirect:message;
   assigns \result \from \nothing;
   ensures \result == NO_ERROR;
   ensures message->length <= MQTT_SN_MAX_MSG_SIZE;
   ensures \initialized(&message->length);
   ensures \initialized(message->buffer + (0 .. message->length));
*/
error_t mqttSnFormatPubComp(MqttSnMessage *message, uint16_t msgId);

/*@
requires \valid(message);
   requires \initialized(&flags);
   requires (flags.topicIdType == MQTT_SN_NORMAL_TOPIC_NAME || flags.topicIdType == MQTT_SN_SHORT_TOPIC_NAME) && topicName != \null ==> valid_read_string(topicName);
   requires (flags.topicIdType == MQTT_SN_NORMAL_TOPIC_NAME || flags.topicIdType == MQTT_SN_SHORT_TOPIC_NAME) && topicName != \null ==> \initialized(topicName + (0 .. strlen(topicName)));
   requires flags.topicIdType == MQTT_SN_NORMAL_TOPIC_NAME && topicName != \null ==>
      strlen(topicName) <= MQTT_SN_MAX_MSG_SIZE-sizeof(MqttSnSubscribe)-sizeof(MqttSnExtHeader);
   requires (flags.topicIdType == MQTT_SN_NORMAL_TOPIC_NAME || flags.topicIdType == MQTT_SN_SHORT_TOPIC_NAME) && topicName != \null ==> \separated(message,topicName + (0 .. strlen(topicName)));
   terminates \false;
   exits \true;
   //Effects remain open; this pass checks RTE and callee requirements.
*/
error_t mqttSnFormatSubscribe(MqttSnMessage *message, MqttSnFlags flags,
   uint16_t msgId, uint16_t topicId, const char_t *topicName);

/*@
requires \valid(message);
   requires \initialized(&flags);
   requires (flags.topicIdType == MQTT_SN_NORMAL_TOPIC_NAME || flags.topicIdType == MQTT_SN_SHORT_TOPIC_NAME) && topicName != \null ==> valid_read_string(topicName);
   requires (flags.topicIdType == MQTT_SN_NORMAL_TOPIC_NAME || flags.topicIdType == MQTT_SN_SHORT_TOPIC_NAME) && topicName != \null ==> \initialized(topicName + (0 .. strlen(topicName)));
   requires flags.topicIdType == MQTT_SN_NORMAL_TOPIC_NAME && topicName != \null ==>
      strlen(topicName) <= MQTT_SN_MAX_MSG_SIZE-sizeof(MqttSnUnsubscribe)-sizeof(MqttSnExtHeader);
   requires (flags.topicIdType == MQTT_SN_NORMAL_TOPIC_NAME || flags.topicIdType == MQTT_SN_SHORT_TOPIC_NAME) && topicName != \null ==> \separated(message,topicName + (0 .. strlen(topicName)));
   terminates \false;
   exits \true;
   //Effects remain open; this pass checks RTE and callee requirements.
*/
error_t mqttSnFormatUnsubscribe(MqttSnMessage *message, MqttSnFlags flags,
   uint16_t msgId, uint16_t topicId, const char_t *topicName);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t mqttSnFormatPingReq(MqttSnMessage *message, const char_t *clientId);
/*@
   requires \valid(message);
   terminates \true;
   exits \false;
   assigns message->buffer[0 .. sizeof(MqttSnHeader)], message->length
      \from indirect:message;
   assigns \result \from \nothing;
   ensures \result == NO_ERROR;
   ensures \initialized(&message->length);
   ensures message->length <= MQTT_SN_MAX_MSG_SIZE;
   ensures \initialized(message->buffer + (0 .. message->length));
*/
error_t mqttSnFormatPingResp(MqttSnMessage *message);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t mqttSnFormatDisconnect(MqttSnMessage *message,
   uint16_t duration);

/*@
requires \valid(message);
   requires valid_read_string(topicName);
   requires \initialized(topicName + (0 .. strlen(topicName)));
   requires topicName[0] != '\0' ==> \initialized(&flags);
   requires strlen(topicName) <= MQTT_SN_MAX_MSG_SIZE - sizeof(MqttSnWillTopicUpd) - sizeof(MqttSnExtHeader);
   requires topicName[0] != '\0' ==> \separated(message, topicName + (0 .. strlen(topicName)));
   terminates \false;
   exits \true;
   //Effects remain open; this pass checks RTE and callee requirements.
*/
error_t mqttSnFormatWillTopicUpd(MqttSnMessage *message, MqttSnFlags flags,
   const char_t *topicName);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t mqttSnFormatWillMsgUpd(MqttSnMessage *message, const void *data,
   size_t dataLen);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t mqttSnParseHeader(MqttSnMessage *message, MqttSnMsgType *type);

/*@
   requires \valid_read(message);
   requires \initialized(&message->pos) && \initialized(&message->length);
   requires message->pos <= sizeof(message->buffer);
   requires message->length != message->pos ==> message->pos < sizeof(message->buffer);
   requires message->length != message->pos ==> \initialized(&message->buffer[message->pos]);
   requires message->length != message->pos ==> \valid(gwId) && \valid(gwAdd) && \valid(gwAddLen);
   requires message->length != message->pos ==> \separated(gwId,gwAdd,gwAddLen);
   terminates \true;
   exits \false;
   behavior empty:
      assumes message->length == message->pos;
      assigns \result \from indirect:message,indirect:message->length,indirect:message->pos;
      ensures \result == ERROR_INVALID_LENGTH;
   behavior available:
      assumes message->length != message->pos;
      assigns *gwId \from message->buffer[message->pos],indirect:message,indirect:message->length,indirect:message->pos,indirect:gwId;
      assigns *gwAdd \from message,message->pos,indirect:message,indirect:message->length,indirect:message->pos,indirect:gwAdd;
      assigns *gwAddLen \from message->length,message->pos,indirect:message,indirect:gwAddLen;
      assigns \result \from indirect:message,indirect:message->length,indirect:message->pos;
      ensures \result == NO_ERROR;
      ensures *gwId == \old(message->buffer[message->pos]);
      ensures *gwAdd == \old(&message->buffer[0]) + \old(message->pos) + 1;
      ensures *gwAddLen == (size_t)(\old(message->length)-\old(message->pos)-1);
      ensures \initialized(gwId);
      ensures \initialized(gwAdd);
      ensures \initialized(gwAddLen);
   complete behaviors;
   disjoint behaviors;
*/
error_t mqttSnParseGwInfo(const MqttSnMessage *message, uint8_t *gwId,
   const uint8_t **gwAdd, size_t *gwAddLen);

/*@
   requires \valid_read(message);
   requires \initialized(&message->pos) && \initialized(&message->length);
   requires message->pos <= sizeof(message->buffer);
   requires message->length != message->pos ==> message->pos < sizeof(message->buffer);
   requires message->length != message->pos ==> \initialized(&message->buffer[message->pos]);
   requires message->length != message->pos ==> \valid(returnCode);
   terminates \true;
   exits \false;
   behavior empty:
      assumes message->length == message->pos;
      assigns \result \from indirect:message,indirect:message->length,indirect:message->pos;
      ensures \result == ERROR_INVALID_LENGTH;
   behavior byte_available:
      assumes message->length != message->pos;
      assigns *returnCode \from message->buffer[message->pos],indirect:message,indirect:message->length,indirect:message->pos,indirect:returnCode;
      assigns \result \from indirect:message,indirect:message->length,indirect:message->pos;
      ensures \result == NO_ERROR;
      ensures *returnCode == \old(message->buffer[message->pos]);
      ensures \initialized(returnCode);
   complete behaviors;
   disjoint behaviors;
*/
error_t mqttSnParseConnAck(const MqttSnMessage *message,
   MqttSnReturnCode *returnCode);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \true;
   exits \false;
   assigns \nothing;
*/
error_t mqttSnParseWillTopicReq(const MqttSnMessage *message);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \true;
   exits \false;
   assigns \nothing;
*/
error_t mqttSnParseWillMsgReq(const MqttSnMessage *message);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t mqttSnParseRegister(const MqttSnMessage *message, uint16_t *msgId,
   uint16_t *topicId, const char_t **topicName);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t mqttSnParseRegAck(const MqttSnMessage *message, uint16_t *msgId,
   uint16_t *topicId, MqttSnReturnCode *returnCode);

/*@
requires \valid_read(message);
   requires \initialized(&message->pos) && \initialized(&message->length);
   requires message->pos <= message->length <= MQTT_SN_MAX_MSG_SIZE;
   requires \initialized(message->buffer + (message->pos .. message->length-1));
   requires message->length-message->pos >= sizeof(MqttSnPublish) ==> \valid(flags);
   requires message->length-message->pos >= sizeof(MqttSnPublish) ==> \valid(msgId);
   requires message->length-message->pos >= sizeof(MqttSnPublish) ==> \valid(topicId);
   requires message->length-message->pos >= sizeof(MqttSnPublish) ==> \valid(data);
   requires message->length-message->pos >= sizeof(MqttSnPublish) ==> \valid(dataLen);
   requires message->length-message->pos >= sizeof(MqttSnPublish) ==> \separated(message,flags,msgId,topicId,data,dataLen);
   terminates \false;
   exits \true;
   //Effects remain open; this pass checks RTE and callee requirements.
*/
error_t mqttSnParsePublish(const MqttSnMessage *message, MqttSnFlags *flags,
   uint16_t *msgId, uint16_t *topicId, const uint8_t **data, size_t *dataLen);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t mqttSnParsePubAck(const MqttSnMessage *message, uint16_t *msgId,
   uint16_t *topicId, MqttSnReturnCode *returnCode);

/*@
   requires \valid_read(message);
   requires \initialized(&message->pos) && \initialized(&message->length);
   requires message->pos <= sizeof(message->buffer);
   requires (size_t)(message->length-message->pos) >= 2 ==> message->pos+2 <= sizeof(message->buffer);
   requires (size_t)(message->length-message->pos) >= 2 ==> \initialized(message->buffer+(message->pos .. message->pos+1));
   requires (size_t)(message->length-message->pos) >= 2 ==> \valid(msgId);
   terminates \true;
   exits \false;
   behavior short_message:
      assumes (size_t)(message->length-message->pos) < 2;
      assigns \result \from indirect:message,indirect:message->length,indirect:message->pos;
      ensures \result==ERROR_INVALID_LENGTH;
   behavior pair_available:
      assumes (size_t)(message->length-message->pos) >= 2;
      assigns *msgId \from message->buffer[message->pos .. message->pos+1],indirect:message,indirect:message->length,indirect:message->pos,indirect:msgId;
      assigns \result \from indirect:message,indirect:message->length,indirect:message->pos;
      ensures \result==NO_ERROR;
      ensures *msgId==256*\old(message->buffer[message->pos])+\old(message->buffer[message->pos+1]);
      ensures \initialized(msgId);
   complete behaviors;
   disjoint behaviors;
*/
error_t mqttSnParsePubRec(const MqttSnMessage *message, uint16_t *msgId);
/*@
   requires \valid_read(message);
   requires \initialized(&message->pos) && \initialized(&message->length);
   requires message->pos <= sizeof(message->buffer);
   requires (size_t)(message->length-message->pos) >= 2 ==> message->pos+2 <= sizeof(message->buffer);
   requires (size_t)(message->length-message->pos) >= 2 ==> \initialized(message->buffer+(message->pos .. message->pos+1));
   requires (size_t)(message->length-message->pos) >= 2 ==> \valid(msgId);
   terminates \true;
   exits \false;
   behavior short_message:
      assumes (size_t)(message->length-message->pos) < 2;
      assigns \result \from indirect:message,indirect:message->length,indirect:message->pos;
      ensures \result==ERROR_INVALID_LENGTH;
   behavior pair_available:
      assumes (size_t)(message->length-message->pos) >= 2;
      assigns *msgId \from message->buffer[message->pos .. message->pos+1],indirect:message,indirect:message->length,indirect:message->pos,indirect:msgId;
      assigns \result \from indirect:message,indirect:message->length,indirect:message->pos;
      ensures \result==NO_ERROR;
      ensures *msgId==256*\old(message->buffer[message->pos])+\old(message->buffer[message->pos+1]);
      ensures \initialized(msgId);
   complete behaviors;
   disjoint behaviors;
*/
error_t mqttSnParsePubRel(const MqttSnMessage *message, uint16_t *msgId);
/*@
   requires \valid_read(message);
   requires \initialized(&message->pos) && \initialized(&message->length);
   requires message->pos <= sizeof(message->buffer);
   requires (size_t)(message->length-message->pos) >= 2 ==> message->pos+2 <= sizeof(message->buffer);
   requires (size_t)(message->length-message->pos) >= 2 ==> \initialized(message->buffer+(message->pos .. message->pos+1));
   requires (size_t)(message->length-message->pos) >= 2 ==> \valid(msgId);
   terminates \true;
   exits \false;
   behavior short_message:
      assumes (size_t)(message->length-message->pos) < 2;
      assigns \result \from indirect:message,indirect:message->length,indirect:message->pos;
      ensures \result==ERROR_INVALID_LENGTH;
   behavior pair_available:
      assumes (size_t)(message->length-message->pos) >= 2;
      assigns *msgId \from message->buffer[message->pos .. message->pos+1],indirect:message,indirect:message->length,indirect:message->pos,indirect:msgId;
      assigns \result \from indirect:message,indirect:message->length,indirect:message->pos;
      ensures \result==NO_ERROR;
      ensures *msgId==256*\old(message->buffer[message->pos])+\old(message->buffer[message->pos+1]);
      ensures \initialized(msgId);
   complete behaviors;
   disjoint behaviors;
*/
error_t mqttSnParsePubComp(const MqttSnMessage *message, uint16_t *msgId);

/*@
requires \valid_read(message);
   requires \initialized(&message->pos) && \initialized(&message->length);
   requires message->pos <= message->length <= MQTT_SN_MAX_MSG_SIZE;
   requires \initialized(message->buffer + (message->pos .. message->length-1));
   requires message->length-message->pos >= sizeof(MqttSnSubAck) ==> \valid(flags);
   requires message->length-message->pos >= sizeof(MqttSnSubAck) ==> \valid(msgId);
   requires message->length-message->pos >= sizeof(MqttSnSubAck) ==> \valid(topicId);
   requires message->length-message->pos >= sizeof(MqttSnSubAck) ==> \valid(returnCode);
   requires message->length-message->pos >= sizeof(MqttSnSubAck) ==> \separated(message,flags,msgId,topicId,returnCode);
   terminates \false;
   exits \true;
   //Effects remain open; this pass checks RTE and callee requirements.
*/
error_t mqttSnParseSubAck(const MqttSnMessage *message, MqttSnFlags *flags,
   uint16_t *msgId, uint16_t *topicId, MqttSnReturnCode *returnCode);

/*@
   requires \valid_read(message);
   requires \initialized(&message->pos) && \initialized(&message->length);
   requires message->pos <= sizeof(message->buffer);
   requires (size_t)(message->length-message->pos) >= 2 ==> message->pos+2 <= sizeof(message->buffer);
   requires (size_t)(message->length-message->pos) >= 2 ==> \initialized(message->buffer+(message->pos .. message->pos+1));
   requires (size_t)(message->length-message->pos) >= 2 ==> \valid(msgId);
   terminates \true;
   exits \false;
   behavior short_message:
      assumes (size_t)(message->length-message->pos) < 2;
      assigns \result \from indirect:message,indirect:message->length,indirect:message->pos;
      ensures \result==ERROR_INVALID_LENGTH;
   behavior pair_available:
      assumes (size_t)(message->length-message->pos) >= 2;
      assigns *msgId \from message->buffer[message->pos .. message->pos+1],indirect:message,indirect:message->length,indirect:message->pos,indirect:msgId;
      assigns \result \from indirect:message,indirect:message->length,indirect:message->pos;
      ensures \result==NO_ERROR;
      ensures *msgId==256*\old(message->buffer[message->pos])+\old(message->buffer[message->pos+1]);
      ensures \initialized(msgId);
   complete behaviors;
   disjoint behaviors;
*/
error_t mqttSnParseUnsubAck(const MqttSnMessage *message, uint16_t *msgId);

/*@
   requires \valid_read(message);
   requires \initialized(&message->pos);
   requires message->pos <= sizeof(message->buffer);
   requires \valid(clientId);
   terminates \true;
   exits \false;
   assigns *clientId \from message,message->pos,indirect:message,indirect:message->pos,indirect:clientId;
   assigns \result \from \nothing;
   ensures \result == NO_ERROR;
   ensures *clientId == (const char_t *)(\old(&message->buffer[0]) + \old(message->pos));
   ensures \initialized(clientId);
*/
error_t mqttSnParsePingReq(const MqttSnMessage *message,
   const char_t **clientId);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \true;
   exits \false;
   assigns \nothing;
*/
error_t mqttSnParsePingResp(const MqttSnMessage *message);

/*@
   requires \valid_read(message);
   requires \initialized(&message->pos) && \initialized(&message->length);
   requires message->pos <= sizeof(message->buffer);
   requires (size_t)(message->length-message->pos) >= 2 ==> message->pos+2 <= sizeof(message->buffer);
   requires (size_t)(message->length-message->pos) >= 2 ==> \initialized(message->buffer+(message->pos .. message->pos+1));
   requires (size_t)(message->length-message->pos) != 1 ==> \valid(duration);
   terminates \true;
   exits \false;
   behavior absent:
      assumes (size_t)(message->length-message->pos) == 0;
      assigns *duration \from indirect:message,indirect:message->length,indirect:message->pos,indirect:duration;
      assigns \result \from indirect:message,indirect:message->length,indirect:message->pos;
      ensures \result==NO_ERROR;
      ensures *duration==0;
      ensures \initialized(duration);
   behavior truncated:
      assumes (size_t)(message->length-message->pos) == 1;
      assigns \result \from indirect:message,indirect:message->length,indirect:message->pos;
      ensures \result==ERROR_INVALID_LENGTH;
   behavior present:
      assumes (size_t)(message->length-message->pos) >= 2;
      assigns *duration \from message->buffer[message->pos .. message->pos+1],indirect:message,indirect:message->length,indirect:message->pos,indirect:duration;
      assigns \result \from indirect:message,indirect:message->length,indirect:message->pos;
      ensures \result==NO_ERROR;
      ensures *duration==256*\old(message->buffer[message->pos])+\old(message->buffer[message->pos+1]);
      ensures \initialized(duration);
   complete behaviors;
   disjoint behaviors;
*/
error_t mqttSnParseDisconnect(const MqttSnMessage *message,
   uint16_t *duration);

/*@
   requires \valid_read(message);
   requires \initialized(&message->pos) && \initialized(&message->length);
   requires message->pos <= sizeof(message->buffer);
   requires message->length != message->pos ==> message->pos < sizeof(message->buffer);
   requires message->length != message->pos ==> \initialized(&message->buffer[message->pos]);
   requires message->length != message->pos ==> \valid(returnCode);
   terminates \true;
   exits \false;
   behavior empty:
      assumes message->length == message->pos;
      assigns \result \from indirect:message,indirect:message->length,indirect:message->pos;
      ensures \result == ERROR_INVALID_LENGTH;
   behavior byte_available:
      assumes message->length != message->pos;
      assigns *returnCode \from message->buffer[message->pos],indirect:message,indirect:message->length,indirect:message->pos,indirect:returnCode;
      assigns \result \from indirect:message,indirect:message->length,indirect:message->pos;
      ensures \result == NO_ERROR;
      ensures *returnCode == \old(message->buffer[message->pos]);
      ensures \initialized(returnCode);
   complete behaviors;
   disjoint behaviors;
*/
error_t mqttSnParseWillTopicResp(const MqttSnMessage *message,
   MqttSnReturnCode *returnCode);

/*@
   requires \valid_read(message);
   requires \initialized(&message->pos) && \initialized(&message->length);
   requires message->pos <= sizeof(message->buffer);
   requires message->length != message->pos ==> message->pos < sizeof(message->buffer);
   requires message->length != message->pos ==> \initialized(&message->buffer[message->pos]);
   requires message->length != message->pos ==> \valid(returnCode);
   terminates \true;
   exits \false;
   behavior empty:
      assumes message->length == message->pos;
      assigns \result \from indirect:message,indirect:message->length,indirect:message->pos;
      ensures \result == ERROR_INVALID_LENGTH;
   behavior byte_available:
      assumes message->length != message->pos;
      assigns *returnCode \from message->buffer[message->pos],indirect:message,indirect:message->length,indirect:message->pos,indirect:returnCode;
      assigns \result \from indirect:message,indirect:message->length,indirect:message->pos;
      ensures \result == NO_ERROR;
      ensures *returnCode == \old(message->buffer[message->pos]);
      ensures \initialized(returnCode);
   complete behaviors;
   disjoint behaviors;
*/
error_t mqttSnParseWillMsgResp(const MqttSnMessage *message,
   MqttSnReturnCode *returnCode);

//C++ guard
#ifdef __cplusplus
}
#endif

#endif
