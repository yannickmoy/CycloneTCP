/**
 * @file mqtt_sn_client_message.h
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

#ifndef _MQTT_SN_CLIENT_MESSAGE_H
#define _MQTT_SN_CLIENT_MESSAGE_H

//Dependencies
#include "core/net.h"
#include "mqtt_sn/mqtt_sn_client.h"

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
error_t mqttSnClientProcessMessage(MqttSnClientContext *context,
   MqttSnMessage *message, const IpAddr *ipAddr, uint16_t port);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \true;
   exits \false;
   assigns ((char *)context)[..];
*/
error_t mqttSnClientProcessGwInfo(MqttSnClientContext *context,
   const MqttSnMessage *message, const IpAddr *ipAddr, uint16_t port);

/*@
   requires \valid(context);
   requires \initialized(&context->state) && \initialized(&context->msgType);
   requires \valid_read(message);
   requires \initialized(&message->pos) && \initialized(&message->length);
   requires message->pos <= message->length <= sizeof(message->buffer);
   requires \initialized(message->buffer + (0 .. message->length-1));
   requires \separated(context, message);
   terminates \true;
   exits \false;
   assigns context->state, context->msgType, context->returnCode, context->keepAliveCounter;
*/
error_t mqttSnClientProcessConnAck(MqttSnClientContext *context,
   const MqttSnMessage *message);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t mqttSnClientProcessWillTopicReq(MqttSnClientContext *context,
   const MqttSnMessage *message);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t mqttSnClientProcessWillMsgReq(MqttSnClientContext *context,
   const MqttSnMessage *message);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t mqttSnClientProcessRegister(MqttSnClientContext *context,
   const MqttSnMessage *message);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t mqttSnClientProcessRegAck(MqttSnClientContext *context,
   const MqttSnMessage *message);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t mqttSnClientProcessPublish(MqttSnClientContext *context,
   const MqttSnMessage *message);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t mqttSnClientProcessPubAck(MqttSnClientContext *context,
   const MqttSnMessage *message);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t mqttSnClientProcessPubRec(MqttSnClientContext *context,
   const MqttSnMessage *message);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t mqttSnClientProcessPubRel(MqttSnClientContext *context,
   const MqttSnMessage *message);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t mqttSnClientProcessPubComp(MqttSnClientContext *context,
   const MqttSnMessage *message);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t mqttSnClientProcessSubAck(MqttSnClientContext *context,
   const MqttSnMessage *message);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t mqttSnClientProcessUnsubAck(MqttSnClientContext *context,
   const MqttSnMessage *message);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t mqttSnClientProcessPingReq(MqttSnClientContext *context,
   const MqttSnMessage *message);

/*@
   requires \valid(context);
   requires \initialized(&context->state) && \initialized(&context->msgType);
   terminates \true;
   exits \false;
   assigns context->state, context->msgType, context->keepAliveCounter;
*/
error_t mqttSnClientProcessPingResp(MqttSnClientContext *context,
   const MqttSnMessage *message);

/*@
   requires \valid_read(message);
   requires \initialized(&message->pos) && \initialized(&message->length);
   requires message->pos <= sizeof(message->buffer);
   requires (size_t)(message->length-message->pos) >= 2 ==> message->pos+2 <= sizeof(message->buffer);
   requires (size_t)(message->length-message->pos) >= 2 ==> \initialized(message->buffer+(message->pos .. message->pos+1));
   requires (size_t)(message->length-message->pos) != 1 ==> \valid(context);
   terminates \true;
   exits \false;
   behavior truncated:
      assumes (size_t)(message->length-message->pos) == 1;
      assigns \result \from indirect:message,indirect:message->length,indirect:message->pos;
      ensures \result==ERROR_INVALID_LENGTH;
   behavior accepted:
      assumes (size_t)(message->length-message->pos) != 1;
      assigns (&context->state)[0 .. ((size_t)(message->length-message->pos) != 1 ? 0 : -1)] \from indirect:context,indirect:message,indirect:message->length,indirect:message->pos;
      assigns \result \from indirect:message,indirect:message->length,indirect:message->pos;
      ensures \result==NO_ERROR;
      ensures context->state==MQTT_SN_CLIENT_STATE_DISCONNECTING;
      ensures \initialized(&context->state);
   complete behaviors;
   disjoint behaviors;
*/
error_t mqttSnClientProcessDisconnect(MqttSnClientContext *context,
   const MqttSnMessage *message);

/*@
   requires \valid_read(message);
   requires \initialized(&message->pos) && \initialized(&message->length);
   requires message->pos <= sizeof(message->buffer);
   requires message->length != message->pos ==> message->pos < sizeof(message->buffer);
   requires message->length != message->pos ==> \initialized(&message->buffer[message->pos]);
   requires message->length != message->pos ==> \valid_read(context);
   requires message->length != message->pos ==> \initialized(&context->state);
   requires message->length != message->pos && context->state == MQTT_SN_CLIENT_STATE_SENDING_REQ ==> \initialized(&context->msgType);
   requires message->length != message->pos && context->state == MQTT_SN_CLIENT_STATE_SENDING_REQ && context->msgType == MQTT_SN_MSG_TYPE_WILLTOPICUPD ==> \valid(context);
   terminates \true;
   exits \false;
   assigns \result,
      (&context->state)[0 .. (message->length != message->pos && context->state == MQTT_SN_CLIENT_STATE_SENDING_REQ && context->msgType == MQTT_SN_MSG_TYPE_WILLTOPICUPD ? 0 : -1)],
      (&context->msgType)[0 .. (message->length != message->pos && context->state == MQTT_SN_CLIENT_STATE_SENDING_REQ && context->msgType == MQTT_SN_MSG_TYPE_WILLTOPICUPD ? 0 : -1)],
      (&context->returnCode)[0 .. (message->length != message->pos && context->state == MQTT_SN_CLIENT_STATE_SENDING_REQ && context->msgType == MQTT_SN_MSG_TYPE_WILLTOPICUPD ? 0 : -1)],
      (&context->keepAliveCounter)[0 .. (message->length != message->pos && context->state == MQTT_SN_CLIENT_STATE_SENDING_REQ && context->msgType == MQTT_SN_MSG_TYPE_WILLTOPICUPD ? 0 : -1)];
   behavior empty:
      assumes message->length == message->pos;
      assigns \result \from indirect:message,indirect:message->length,indirect:message->pos;
      ensures \result == ERROR_INVALID_LENGTH;
   behavior other_state:
      assumes message->length != message->pos && context->state != MQTT_SN_CLIENT_STATE_SENDING_REQ;
      assigns \result \from indirect:message,indirect:message->length,indirect:message->pos;
      ensures \result == NO_ERROR;
   behavior other_message:
      assumes message->length != message->pos && context->state == MQTT_SN_CLIENT_STATE_SENDING_REQ && context->msgType != MQTT_SN_MSG_TYPE_WILLTOPICUPD;
      assigns \result \from indirect:message,indirect:message->length,indirect:message->pos;
      ensures \result == NO_ERROR;
   behavior update:
      assumes message->length != message->pos && context->state == MQTT_SN_CLIENT_STATE_SENDING_REQ && context->msgType == MQTT_SN_MSG_TYPE_WILLTOPICUPD;
      assigns context->state,context->msgType,context->keepAliveCounter
         \from indirect:context,indirect:context->state,indirect:context->msgType,indirect:message,indirect:message->length,indirect:message->pos;
      assigns context->returnCode \from message->buffer[message->pos],indirect:context,indirect:context->state,indirect:context->msgType,indirect:message,indirect:message->length,indirect:message->pos;
      assigns \result \from indirect:message,indirect:message->length,indirect:message->pos;
      ensures \result == NO_ERROR;
      ensures context->state == MQTT_SN_CLIENT_STATE_RESP_RECEIVED;
      ensures context->msgType == MQTT_SN_MSG_TYPE_WILLTOPICRESP;
      ensures context->keepAliveCounter == 0;
      ensures context->returnCode == \old(message->buffer[message->pos]);
      ensures \initialized(&context->state) && \initialized(&context->msgType) && \initialized(&context->keepAliveCounter) && \initialized(&context->returnCode);
   complete behaviors;
   disjoint behaviors;
*/
error_t mqttSnClientProcessWillTopicResp(MqttSnClientContext *context,
   const MqttSnMessage *message);

/*@
   requires \valid_read(message);
   requires \initialized(&message->pos) && \initialized(&message->length);
   requires message->pos <= sizeof(message->buffer);
   requires message->length != message->pos ==> message->pos < sizeof(message->buffer);
   requires message->length != message->pos ==> \initialized(&message->buffer[message->pos]);
   requires message->length != message->pos ==> \valid_read(context);
   requires message->length != message->pos ==> \initialized(&context->state);
   requires message->length != message->pos && context->state == MQTT_SN_CLIENT_STATE_SENDING_REQ ==> \initialized(&context->msgType);
   requires message->length != message->pos && context->state == MQTT_SN_CLIENT_STATE_SENDING_REQ && context->msgType == MQTT_SN_MSG_TYPE_WILLMSGUPD ==> \valid(context);
   terminates \true;
   exits \false;
   assigns \result,
      (&context->state)[0 .. (message->length != message->pos && context->state == MQTT_SN_CLIENT_STATE_SENDING_REQ && context->msgType == MQTT_SN_MSG_TYPE_WILLMSGUPD ? 0 : -1)],
      (&context->msgType)[0 .. (message->length != message->pos && context->state == MQTT_SN_CLIENT_STATE_SENDING_REQ && context->msgType == MQTT_SN_MSG_TYPE_WILLMSGUPD ? 0 : -1)],
      (&context->returnCode)[0 .. (message->length != message->pos && context->state == MQTT_SN_CLIENT_STATE_SENDING_REQ && context->msgType == MQTT_SN_MSG_TYPE_WILLMSGUPD ? 0 : -1)],
      (&context->keepAliveCounter)[0 .. (message->length != message->pos && context->state == MQTT_SN_CLIENT_STATE_SENDING_REQ && context->msgType == MQTT_SN_MSG_TYPE_WILLMSGUPD ? 0 : -1)];
   behavior empty:
      assumes message->length == message->pos;
      assigns \result \from indirect:message,indirect:message->length,indirect:message->pos;
      ensures \result == ERROR_INVALID_LENGTH;
   behavior other_state:
      assumes message->length != message->pos && context->state != MQTT_SN_CLIENT_STATE_SENDING_REQ;
      assigns \result \from indirect:message,indirect:message->length,indirect:message->pos;
      ensures \result == NO_ERROR;
   behavior other_message:
      assumes message->length != message->pos && context->state == MQTT_SN_CLIENT_STATE_SENDING_REQ && context->msgType != MQTT_SN_MSG_TYPE_WILLMSGUPD;
      assigns \result \from indirect:message,indirect:message->length,indirect:message->pos;
      ensures \result == NO_ERROR;
   behavior update:
      assumes message->length != message->pos && context->state == MQTT_SN_CLIENT_STATE_SENDING_REQ && context->msgType == MQTT_SN_MSG_TYPE_WILLMSGUPD;
      assigns context->state,context->msgType,context->keepAliveCounter
         \from indirect:context,indirect:context->state,indirect:context->msgType,indirect:message,indirect:message->length,indirect:message->pos;
      assigns context->returnCode \from message->buffer[message->pos],indirect:context,indirect:context->state,indirect:context->msgType,indirect:message,indirect:message->length,indirect:message->pos;
      assigns \result \from indirect:message,indirect:message->length,indirect:message->pos;
      ensures \result == NO_ERROR;
      ensures context->state == MQTT_SN_CLIENT_STATE_RESP_RECEIVED;
      ensures context->msgType == MQTT_SN_MSG_TYPE_WILLMSGRESP;
      ensures context->keepAliveCounter == 0;
      ensures context->returnCode == \old(message->buffer[message->pos]);
      ensures \initialized(&context->state) && \initialized(&context->msgType) && \initialized(&context->keepAliveCounter) && \initialized(&context->returnCode);
   complete behaviors;
   disjoint behaviors;
*/
error_t mqttSnClientProcessWillMsgResp(MqttSnClientContext *context,
   const MqttSnMessage *message);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t mqttSnClientSendSearchGw(MqttSnClientContext *context, uint8_t radius,
   const IpAddr *destIpAddr, uint16_t destPort);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t mqttSnClientSendConnect(MqttSnClientContext *context,
   bool_t cleanSession);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t mqttSnClientSendWillTopic(MqttSnClientContext *context);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t mqttSnClientSendWillMsg(MqttSnClientContext *context);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t mqttSnClientSendRegister(MqttSnClientContext *context,
   const char_t *topicName);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t mqttSnClientSendRegAck(MqttSnClientContext *context, uint16_t msgId,
   uint16_t topicId, MqttSnReturnCode returnCode);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t mqttSnClientSendPublish(MqttSnClientContext *context,
   uint16_t msgId, const char_t *topicName, const uint8_t *data,
   size_t length, MqttSnQosLevel qos, bool_t retain, bool_t dup);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t mqttSnClientSendPubAck(MqttSnClientContext *context, uint16_t msgId,
   uint16_t topicId, MqttSnReturnCode returnCode);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t mqttSnClientSendPubRec(MqttSnClientContext *context, uint16_t msgId);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t mqttSnClientSendPubRel(MqttSnClientContext *context, uint16_t msgId);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t mqttSnClientSendPubComp(MqttSnClientContext *context, uint16_t msgId);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t mqttSnClientSendSubscribe(MqttSnClientContext *context,
   const char_t *topicName, MqttSnQosLevel qos);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t mqttSnClientSendUnsubscribe(MqttSnClientContext *context,
   const char_t *topicName);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t mqttSnClientSendPingReq(MqttSnClientContext *context);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t mqttSnClientSendPingResp(MqttSnClientContext *context);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t mqttSnClientSendDisconnect(MqttSnClientContext *context,
   uint16_t duration);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t mqttSnClientSendWillTopicUpd(MqttSnClientContext *context);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t mqttSnClientSendWillMsgUpd(MqttSnClientContext *context);

//C++ guard
#ifdef __cplusplus
}
#endif

#endif
