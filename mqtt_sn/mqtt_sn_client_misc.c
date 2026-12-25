/**
 * @file mqtt_sn_client_misc.c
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

//Switch to the appropriate trace level
#define TRACE_LEVEL MQTT_SN_TRACE_LEVEL

//Dependencies
#include "core/net.h"
#include "mqtt_sn/mqtt_sn_client.h"
#include "mqtt_sn/mqtt_sn_client_message.h"
#include "mqtt_sn/mqtt_sn_client_transport.h"
#include "mqtt_sn/mqtt_sn_client_misc.h"
#include "debug.h"

//Check TCP/IP stack configuration
#if (MQTT_SN_CLIENT_SUPPORT == ENABLED)


/**
 * @brief Process MQTT-SN client events
 * @param[in] context Pointer to the MQTT-SN client context
 * @param[in] timeout Maximum time to wait before returning
 * @return Error code
 **/

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t mqttSnClientProcessEvents(MqttSnClientContext *context,
   systime_t timeout)
{
   error_t error;
   systime_t d;
   systime_t startTime;
   systime_t currentTime;
   IpAddr ipAddr;
   uint16_t port;

   //Flush buffer
   context->message.length = 0;

   //Save current time
   currentTime = osGetSystemTime();
   startTime = currentTime;

   //Initialize status code
   error = NO_ERROR;

   //Process events
   do
   {
      //Maximum time to wait for an incoming datagram
      if(timeCompare(startTime + timeout, currentTime) > 0)
      {
         d = startTime + timeout - currentTime;
      }
      else
      {
         d = 0;
      }

      //Limit the delay
      d = MIN(d, MQTT_SN_CLIENT_TICK_INTERVAL);

      //Wait for an incoming datagram
      error = mqttSnClientReceiveDatagram(context, &ipAddr, &port,
         context->message.buffer, MQTT_SN_MAX_MSG_SIZE,
         &context->message.length, d);

      //Get current time
      currentTime = osGetSystemTime();

      //Any datagram received?
      if(error == NO_ERROR)
      {
         //GWINFO messages may be received from any gateway or client during
         //the gateway discovery process. Otherwise, only accept datagrams from
         //the MQTT-SN gateway
         if(context->state == MQTT_SN_CLIENT_STATE_SEARCHING ||
            (ipCompAddr(&ipAddr, &context->gwIpAddr) &&
            port == context->gwPort))
         {
            //Terminate the payload with a NULL character
            context->message.buffer[context->message.length] = '\0';

            //Process the received MQTT-SN message
            mqttSnClientProcessMessage(context, &context->message, &ipAddr,
               port);
         }
      }
      else if(error == ERROR_WOULD_BLOCK || error == ERROR_TIMEOUT)
      {
         //No datagram has been received
         error = NO_ERROR;
      }
      else
      {
         //A communication error has occurred
      }

      //Check status code
      if(!error)
      {
         //A keep-alive value of zero has the effect of turning off the keep
         //alive mechanism
         if(context->keepAlive != 0)
         {
            //Make sure the MQTT-SN client is connected
            if(context->state == MQTT_SN_CLIENT_STATE_ACTIVE ||
               context->state == MQTT_SN_CLIENT_STATE_SENDING_REQ ||
               context->state == MQTT_SN_CLIENT_STATE_RESP_RECEIVED)
            {
               //Check whether the keep-alive timer has expired
               if(timeCompare(currentTime, context->keepAliveTimestamp +
                  context->keepAlive) >= 0)
               {
                  //Check retransmission counter
                  if(context->keepAliveCounter < MQTT_SN_CLIENT_MAX_KEEP_ALIVE_PROBES)
                  {
                     //Send a PINGREQ message to the gateway
                     error = mqttSnClientSendPingReq(context);

                     //Increment retransmission counter
                     context->keepAliveCounter++;
                  }
                  else
                  {
                     //If a client does not receive a PINGRESP from the gateway
                     //even after multiple retransmissions of the PINGREQ message,
                     //then the gateway is considered offline
                     context->state = MQTT_SN_CLIENT_STATE_DISCONNECTING;

                     //The connection is lost
                     error = ERROR_NOT_CONNECTED;
                  }
               }
            }
         }
      }

      //Check whether the timeout has elapsed
   } while(error == NO_ERROR && context->message.length == 0 && d > 0);

   //Return status code
   return error;
}


/**
 * @brief Deliver a PUBLISH message to the application
 * @param[in] context Pointer to the MQTT-SN client context
 * @param[in] flags Flags
 * @param[in] topicId Topic identifier
 * @param[in] data Message payload
 * @param[in] dataLen Length of the message payload
 * @return Error code
 **/

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
MqttSnReturnCode mqttSnDeliverPublishMessage(MqttSnClientContext *context,
   MqttSnFlags flags, uint16_t topicId, const uint8_t *data, size_t dataLen)
{
   const char_t *topicName;
   char_t shortTopicName[3];
   MqttSnReturnCode returnCode;

   //Check the type of topic identifier
   if(flags.topicIdType == MQTT_SN_NORMAL_TOPIC_ID)
   {
      //Retrieve the topic name associated with the normal topic ID
      topicName = mqttSnClientFindTopicId(context, topicId);
   }
   else if(flags.topicIdType == MQTT_SN_PREDEFINED_TOPIC_ID)
   {
      //Retrieve the topic name associated with the predefined topic ID
      topicName = mqttSnClientFindPredefTopicId(context, topicId);
   }
   else if(flags.topicIdType == MQTT_SN_SHORT_TOPIC_NAME)
   {
      //Short topic names are topic names that have a fixed length of two
      //octets. They are short enough for being carried together with the
      //data within PUBLISH messages
      shortTopicName[0] = MSB(topicId);
      shortTopicName[1] = LSB(topicId);
      shortTopicName[2] = '\0';

      //Point to the resulting topic name
      topicName = shortTopicName;
   }
   else
   {
      //The value of the TopicIdType flag is not valid
      topicName = NULL;
   }

   //Check whether the topic name has been successfully resolved
   if(topicName != NULL)
   {
      //Any registered callback?
      if(context->publishCallback != NULL)
      {
         //Deliver the message to the application
         context->publishCallback(context, topicName, data, dataLen,
            (MqttSnQosLevel) flags.qos, flags.retain);
      }

      //Successfull processing
      returnCode = MQTT_SN_RETURN_CODE_ACCEPTED;
   }
   else
   {
      //The client has received a PUBLISH message with an unknown topic ID
      returnCode = MQTT_SN_RETURN_CODE_REJECTED_INVALID_TOPIC_ID;
   }

   //The return code indicates whether the PUBLISH message has been accepted
   //or rejected
   return returnCode;
}


/**
 * @brief Add a new entry to the topic table
 * @param[in] context Pointer to the MQTT-SN client context
 * @param[in] topicName Topic name
 * @param[in] topicId Topic identifier
 * @return Error code
 **/

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \false;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t mqttSnClientAddTopic(MqttSnClientContext *context,
   const char_t *topicName, uint16_t topicId)
{
   uint_t i;

   //Make sure the name of the topic name is acceptable
   if(osStrlen(topicName) > MQTT_SN_CLIENT_MAX_TOPIC_NAME_LEN)
   {
      return ERROR_INVALID_LENGTH;
   }

   //Loop through the topic table
   for(i = 0; i < MQTT_SN_CLIENT_TOPIC_TABLE_SIZE; i++)
   {
      //Check whether the topic name has already been registered
      if(osStrcmp(context->topicTable[i].topicName, topicName) == 0)
      {
         //Update topic identifier
         context->topicTable[i].topicId = topicId;

         //We are done
         return NO_ERROR;
      }
   }

   //Loop through the topic table
   for(i = 0; i < MQTT_SN_CLIENT_TOPIC_TABLE_SIZE; i++)
   {
      //Check whether the current entry is free
      if(context->topicTable[i].topicName[0] == '\0')
      {
         //Save mapping between topic name and topic ID
         osStrcpy(context->topicTable[i].topicName, topicName);
         context->topicTable[i].topicId = topicId;

         //A new entry has been successfully created
         return NO_ERROR;
      }
   }

   //The table runs out of entries
   return ERROR_OUT_OF_RESOURCES;
}


/**
 * @brief Remove an entry in the topic table
 * @param[in] context Pointer to the MQTT-SN client context
 * @param[in] topicName Topic name
 * @return Error code
 **/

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
   const char_t *topicName)
{
   uint_t i;

   //Loop through the list of topics that have been registered
   /*@
      loop invariant 0 <= i <= MQTT_SN_CLIENT_TOPIC_TABLE_SIZE;
      loop invariant \forall integer j; 0 <= j < i ==> strcmp(&context->topicTable[j].topicName[0],topicName) != 0;
      loop assigns i;
      loop variant MQTT_SN_CLIENT_TOPIC_TABLE_SIZE-i;
   */
   for(i = 0; i < MQTT_SN_CLIENT_TOPIC_TABLE_SIZE; i++)
   {
      //Matching topic name?
      if(osStrcmp(context->topicTable[i].topicName, topicName) == 0)
      {
         //Release current entry
         context->topicTable[i].topicName[0] = '\0';

         //We are done
         return NO_ERROR;
      }
   }

   //The specified topic name does not exist
   return ERROR_NOT_FOUND;
}


/**
 * @brief Retrieve the topic name associated with a given topic ID
 * @param[in] context Pointer to the MQTT-SN client context
 * @param[in] topicId Topic identifier
 * @return Topic name
 **/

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
   uint16_t topicId)
{
   uint_t i;
   const char_t *topicName;

   //Initialize topic name
   topicName = NULL;

   //Valid topic identifier?
   if(topicId != MQTT_SN_INVALID_TOPIC_ID)
   {
      //Loop through the list of topics that have been registered
      /*@
         loop invariant 0 <= i <= MQTT_SN_CLIENT_TOPIC_TABLE_SIZE;
         loop invariant topicName == \null;
         loop invariant \forall integer j; 0 <= j < i ==> context->topicTable[j].topicId != topicId;
         loop assigns i,topicName;
         loop variant MQTT_SN_CLIENT_TOPIC_TABLE_SIZE-i;
      */
      for(i = 0; i < MQTT_SN_CLIENT_TOPIC_TABLE_SIZE; i++)
      {
         //Matching topic identifier?
         if(context->topicTable[i].topicId == topicId)
         {
            //Retrieve the corresponding topic name
            topicName = context->topicTable[i].topicName;
            break;
         }
      }
   }

   //Return the corresponding topic name
   return topicName;
}


/**
 * @brief Retrieve the topic ID associated with a given topic name
 * @param[in] context Pointer to the MQTT-SN client context
 * @param[in] topicName Topic name
 * @return Topic identifier
 **/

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
   const char_t *topicName)
{
   uint_t i;
   uint16_t topicId;

   //Initialize topic identifier
   topicId = MQTT_SN_INVALID_TOPIC_ID;

   //Valid topic name?
   if(topicName != NULL)
   {
      //Loop through the list of registered topics that have been registered
      /*@
         loop invariant 0 <= i <= MQTT_SN_CLIENT_TOPIC_TABLE_SIZE;
         loop invariant topicId == MQTT_SN_INVALID_TOPIC_ID;
         loop invariant \forall integer j; 0 <= j < i ==> strcmp(&context->topicTable[j].topicName[0],topicName) != 0;
         loop assigns i,topicId;
         loop variant MQTT_SN_CLIENT_TOPIC_TABLE_SIZE-i;
      */
      for(i = 0; i < MQTT_SN_CLIENT_TOPIC_TABLE_SIZE; i++)
      {
         //Matching topic name?
         if(osStrcmp(context->topicTable[i].topicName, topicName) == 0)
         {
            //Retrieve the corresponding topic identifier
            topicId = context->topicTable[i].topicId;
            break;
         }
      }
   }

   //Return the corresponding topic identifier
   return topicId;
}


/**
 * @brief Retrieve the topic name associated with a predefined topic ID
 * @param[in] context Pointer to the MQTT-SN client context
 * @param[in] topicId Predefined topic identifier
 * @return Topic name
 **/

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
   uint16_t topicId)
{
   uint_t i;
   const char_t *topicName;

   //Initialize topic name
   topicName = NULL;

   //Valid topic identifier?
   if(topicId != MQTT_SN_INVALID_TOPIC_ID)
   {
      //Loop through the list of predefined topics
      /*@
         loop invariant 0 <= i <= context->predefinedTopicTableSize;
         loop invariant topicName == \null;
         loop invariant \forall integer j; 0 <= j < i ==> context->predefinedTopicTable[j].topicId != topicId;
         loop assigns i,topicName;
         loop variant context->predefinedTopicTableSize-i;
      */
      for(i = 0; i < context->predefinedTopicTableSize; i++)
      {
         //Matching topic identifier?
         if(context->predefinedTopicTable[i].topicId == topicId)
         {
            //Retrieve the corresponding topic name
            topicName = context->predefinedTopicTable[i].topicName;
            break;
         }
      }
   }

   //Return the corresponding topic name
   return topicName;
}


/**
 * @brief Retrieve the topic ID associated with a predefined topic name
 * @param[in] context Pointer to the MQTT-SN client context
 * @param[in] topicName Predefined topic name
 * @return Topic identifier
 **/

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
   const char_t *topicName)
{
   uint_t i;
   uint16_t topicId;

   //Initialize topic identifier
   topicId = MQTT_SN_INVALID_TOPIC_ID;

   //Valid topic name?
   if(topicName != NULL)
   {
      /*@ assert first_entry: context->predefinedTopicTableSize == 0 || \valid_read(context->predefinedTopicTable); */
      //Loop through the list of predefined topics
      /*@
         loop invariant 0 <= i <= context->predefinedTopicTableSize;
         loop invariant topicId == MQTT_SN_INVALID_TOPIC_ID;
         loop invariant \forall integer j; 0 <= j < i ==> strcmp(context->predefinedTopicTable[j].topicName,topicName) != 0;
         loop assigns i,topicId;
         loop variant context->predefinedTopicTableSize-i;
      */
      for(i = 0; i < context->predefinedTopicTableSize; i++)
      {
         //Matching topic name?
         if(osStrcmp(context->predefinedTopicTable[i].topicName, topicName) == 0)
         {
            //Retrieve the corresponding topic identifier
            topicId = context->predefinedTopicTable[i].topicId;
            break;
         }
      }
   }

   //Return the corresponding topic identifier
   return topicId;
}


/**
 * @brief Generate a new message identifier
 * @param[in] context Pointer to the MQTT-SN client context
 * @return 16-bit message identifier
 **/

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
uint16_t mqttSnClientGenerateMessageId(MqttSnClientContext *context)
{
   //Increment message identifier and wrap around if necessary
   if(context->msgId < UINT16_MAX)
   {
      context->msgId++;
   }
   else
   {
      context->msgId = 1;
   }

   //Return current value
   return context->msgId;
}


/**
 * @brief Store message ID (QoS 2 message processing)
 * @param[in] context Pointer to the MQTT-SN client context
 * @param[in] msgId Message identifier
 * @return Error code
 **/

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
   uint16_t msgId)
{
   uint_t i;

   //Loop through the list of message identifiers
   /*@
      loop invariant 0 <= i <= MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE;
      loop invariant \forall integer j; 0 <= j < i ==> !(context->msgIdTable[j].ownership != 0 && context->msgIdTable[j].msgId == msgId);
      loop assigns i;
      loop variant MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE-i;
   */
   for(i = 0; i < MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE; i++)
   {
      //Check whether the message ID has already been accepted by the client
      if(context->msgIdTable[i].ownership &&
         context->msgIdTable[i].msgId == msgId)
      {
         //We are done
         return NO_ERROR;
      }
   }

   //Loop through the list of message identifiers
   /*@
      loop invariant 0 <= i <= MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE;
      loop invariant \forall integer j; 0 <= j < i ==> context->msgIdTable[j].ownership != 0;
      loop invariant (\forall integer j; 0 <= j < MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE ==> \initialized(&context->msgIdTable[j].ownership) && context->msgIdTable[j].ownership == \at(context->msgIdTable[j].ownership,Pre));
      loop invariant (\forall integer j; 0 <= j < MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE ==> (\initialized(&context->msgIdTable[j].msgId) <==> \initialized{Pre}(\at(&context->msgIdTable[j].msgId,Pre))));
      loop invariant (\forall integer j; 0 <= j < MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE ==> \initialized{Pre}(\at(&context->msgIdTable[j].msgId,Pre)) ==> context->msgIdTable[j].msgId == \at(context->msgIdTable[j].msgId,Pre));
      loop invariant !(\exists integer k; 0 <= k < MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE && (context->msgIdTable[k].ownership != 0 && context->msgIdTable[k].msgId == msgId));
      loop assigns i;
      loop variant MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE-i;
   */
   for(i = 0; i < MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE; i++)
   {
      //Check whether the current entry is free
      if(!context->msgIdTable[i].ownership)
      {
         //Create a new entry
         context->msgIdTable[i].msgId = msgId;
         context->msgIdTable[i].ownership = TRUE;

         //We are done
         return NO_ERROR;
      }
   }

   //The table runs out of entries
   return ERROR_OUT_OF_RESOURCES;
}


/**
 * @brief Discard message ID (QoS 2 message processing)
 * @param[in] context Pointer to the MQTT-SN client context
 * @param[in] msgId Message identifier
 * @return Error code
 **/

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
   uint16_t msgId)
{
   uint_t i;

   //Loop through the list of message identifiers
   /*@
      loop invariant 0 <= i <= MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE;
      loop invariant \forall integer j; 0 <= j < i ==> !(context->msgIdTable[j].ownership != 0 && context->msgIdTable[j].msgId == msgId);
      loop invariant (\forall integer j; 0 <= j < MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE ==> \initialized(&context->msgIdTable[j].ownership) && context->msgIdTable[j].ownership == \at(context->msgIdTable[j].ownership,Pre));
      loop invariant (\forall integer j; 0 <= j < MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE ==> (\initialized(&context->msgIdTable[j].msgId) <==> \initialized{Pre}(\at(&context->msgIdTable[j].msgId,Pre))));
      loop invariant (\forall integer j; 0 <= j < MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE ==> \initialized{Pre}(\at(&context->msgIdTable[j].msgId,Pre)) ==> context->msgIdTable[j].msgId == \at(context->msgIdTable[j].msgId,Pre));
      loop assigns i;
      loop variant MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE-i;
   */
   for(i = 0; i < MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE; i++)
   {
      //Matching message identifier?
      if(context->msgIdTable[i].ownership &&
         context->msgIdTable[i].msgId == msgId)
      {
         //Release current entry
         context->msgIdTable[i].msgId = 0;
         context->msgIdTable[i].ownership = FALSE;

         //We are done
         return NO_ERROR;
      }
   }

   //The specified message identifier does not exist
   return ERROR_NOT_FOUND;
}


/**
 * @brief Check whether the message ID is a duplicate (QoS 2 message processing)
 * @param[in] context Pointer to the MQTT-SN client context
 * @param[in] msgId Message identifier
 * @return TRUE if the message ID is a duplicate, else FALSE
 **/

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
   uint16_t msgId)
{
   uint_t i;
   bool_t duplicate;

   //Initialize flag
   duplicate = FALSE;

   //Loop through the list of message identifiers
   /*@
      loop invariant 0 <= i <= MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE;
      loop invariant duplicate == FALSE;
      loop invariant \forall integer j; 0 <= j < i ==> (context->msgIdTable[j].ownership == 0 || context->msgIdTable[j].msgId != msgId);
      loop assigns i,duplicate;
      loop variant MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE-i;
   */
   for(i = 0; i < MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE; i++)
   {
      //Check whether the message ID has already been accepted by the client
      if(context->msgIdTable[i].ownership &&
         context->msgIdTable[i].msgId == msgId)
      {
         //The message ID is a duplicate
         duplicate = TRUE;
         break;
      }
   }

   //Return TRUE if the message ID is a duplicate
   return duplicate;
}


/**
 * @brief Check whether a topic name is a short topic name
 * @param[in] topicName Topic name
 * @return TRUE if the specified topic name is a short topic name, else FALSE
 **/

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
bool_t mqttSnClientIsShortTopicName(const char_t *topicName)
{
   bool_t res;

   //Initialize variable
   res = FALSE;

   //A short topic name is a topic name that has a fixed length of two octets
   if(osStrlen(topicName) == 2)
   {
      //Ensure the topic name does not contains wildcard characters
      if(osStrchr(topicName, '#') == NULL && osStrchr(topicName, '+') == NULL)
      {
         //The short topic name is a valid
         res = TRUE;
      }
   }

   //Return TRUE if the specified topic name is a short topic name
   return res;
}

#endif
