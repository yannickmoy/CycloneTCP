/**
 * @file mqtt_client_misc.c
 * @brief Helper functions for MQTT client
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
#define TRACE_LEVEL MQTT_TRACE_LEVEL

//Dependencies
#include "core/net.h"
#include "mqtt/mqtt_client.h"
#include "mqtt/mqtt_client_packet.h"
#include "mqtt/mqtt_client_transport.h"
#include "mqtt/mqtt_client_misc.h"
#include "debug.h"

//Check TCP/IP stack configuration
#if (MQTT_CLIENT_SUPPORT == ENABLED)


/**
 * @brief Update MQTT client state
 * @param[in] context Pointer to the MQTT client context
 * @param[in] newState New state to switch to
 **/

/*@
   requires \valid(context);
   terminates \true;
   exits \false;
   assigns context->state \from newState, indirect: context;
   ensures \initialized(&context->state);
   ensures context->state == newState;
*/
void mqttClientChangeState(MqttClientContext *context,
   MqttClientState newState)
{
   //Switch to the new state
   context->state = newState;
}


/**
 * @brief Process MQTT client events
 * @param[in] context Pointer to the MQTT client context
 * @param[in] timeout Maximum time to wait before returning
 * @return Error code
 **/

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t mqttClientProcessEvents(MqttClientContext *context, systime_t timeout)
{
   error_t error;
   size_t n;

   //It is the responsibility of the client to ensure that the interval
   //between control packets being sent does not exceed the keep-alive value
   error = mqttClientCheckKeepAlive(context);

   //Check status code
   if(!error)
   {
      //Check current state
      if(context->state == MQTT_CLIENT_STATE_IDLE ||
         context->state == MQTT_CLIENT_STATE_PACKET_SENT)
      {
         //Wait for incoming data
         error = mqttClientWaitForData(context, timeout);

         //Check status code
         if(!error)
         {
            //Initialize context
            context->packet = context->buffer;
            context->packetPos = 0;
            context->packetLen = 0;
            context->remainingLen = 0;

            //Start receiving the packet
            mqttClientChangeState(context, MQTT_CLIENT_STATE_RECEIVING_PACKET);
         }
      }
      else if(context->state == MQTT_CLIENT_STATE_RECEIVING_PACKET)
      {
         //Receive the incoming packet
         error = mqttClientReceivePacket(context);

         //Check status code
         if(!error)
         {
            //Process MQTT control packet
            error = mqttClientProcessPacket(context);

            //Update MQTT client state
            if(context->state == MQTT_CLIENT_STATE_RECEIVING_PACKET)
            {
               if(context->packetType == MQTT_PACKET_TYPE_INVALID)
               {
                  mqttClientChangeState(context, MQTT_CLIENT_STATE_IDLE);
               }
               else
               {
                  mqttClientChangeState(context, MQTT_CLIENT_STATE_PACKET_SENT);
               }
            }
         }
      }
      else if(context->state == MQTT_CLIENT_STATE_SENDING_PACKET)
      {
         //Any remaining data to be sent?
         if(context->packetPos < context->packetLen)
         {
            //Send more data
            error = mqttClientSendData(context, context->packet + context->packetPos,
               context->packetLen - context->packetPos, &n, 0);

            //Advance data pointer
            context->packetPos += n;
         }
         else
         {
            //Save the time at which the message was sent
            context->keepAliveTimestamp = osGetSystemTime();

            //Update MQTT client state
            if(context->packetType == MQTT_PACKET_TYPE_INVALID)
            {
               mqttClientChangeState(context, MQTT_CLIENT_STATE_IDLE);
            }
            else
            {
               mqttClientChangeState(context, MQTT_CLIENT_STATE_PACKET_SENT);
            }
         }
      }
   }

   //Return status code
   return error;
}


/**
 * @brief Check keep-alive time interval
 * @param[in] context Pointer to the MQTT client context
 * @return Error code
 **/

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t mqttClientCheckKeepAlive(MqttClientContext *context)
{
   error_t error;
   systime_t time;
   systime_t keepAlive;

   //Initialize status code
   error = NO_ERROR;

   //In the absence of sending any other control packets, the client must
   //send a PINGREQ packet
   if(context->state == MQTT_CLIENT_STATE_IDLE ||
      context->state == MQTT_CLIENT_STATE_PACKET_SENT)
   {
      //A keep-alive value of zero has the effect of turning off the keep
      //alive mechanism
      if(context->settings.keepAlive != 0)
      {
         //Get current time
         time = osGetSystemTime();

         //Convert the keep-alive value to milliseconds
         keepAlive = context->settings.keepAlive * 1000;

         //It is the responsibility of the client to ensure that the interval
         //between control packets being sent does not exceed the keep-alive value
         if(timeCompare(time, context->keepAliveTimestamp + keepAlive) >= 0)
         {
            //Format PINGREQ packet
            error = mqttClientFormatPingReq(context);

            //Check status code
            if(!error)
            {
               //Debug message
               TRACE_INFO("MQTT: Sending PINGREQ packet (%" PRIuSIZE " bytes)...\r\n", context->packetLen);
               TRACE_DEBUG_ARRAY("  ", context->packet, context->packetLen);

               //Point to the beginning of the packet
               context->packetPos = 0;

               //Send PINGREQ packet
               mqttClientChangeState(context, MQTT_CLIENT_STATE_SENDING_PACKET);
            }
         }
      }
   }

   //Return status code
   return error;
}


/**
 * @brief Serialize fixed header
 * @param[in] buffer Pointer to the output buffer
 * @param[in,out] pos Current position
 * @param[in] type MQTT control packet type
 * @param[in] dup DUP flag
 * @param[in] qos QoS field
 * @param[in] retain RETAIN flag
 * @param[in] remainingLen Length of the variable header and the payload
 * @return Error code
 **/

/*@
   requires \valid_read(pos);
   requires \initialized(pos);
   terminates \true;
   exits \false;
   behavior invalid_length:
      assumes remainingLen>=268435456;
      assigns \result \from indirect:remainingLen;
      ensures \result==ERROR_INVALID_LENGTH;
      ensures *pos==\old(*pos);
   behavior insufficient_prefix:
      assumes remainingLen<268435456 && *pos<1+mqttProofHeaderWidth(remainingLen);
      assigns \result \from indirect:pos,indirect:*pos,indirect:remainingLen;
      ensures \result==ERROR_BUFFER_OVERFLOW;
      ensures *pos==\old(*pos);
   behavior success:
      assumes remainingLen<268435456 && *pos>=1+mqttProofHeaderWidth(remainingLen);
      requires \valid(pos);
      requires \valid(buffer+(*pos-1-mqttProofHeaderWidth(remainingLen)..*pos-1));
      assigns *pos \from *pos,remainingLen,indirect:pos,indirect:*pos,indirect:remainingLen;
      assigns buffer[*pos-1-mqttProofHeaderWidth(remainingLen)..*pos-1] \from type,dup,qos,retain,remainingLen,*pos,indirect:buffer,indirect:pos,indirect:*pos,indirect:remainingLen;
      assigns \result \from indirect:pos,indirect:*pos,indirect:remainingLen;
      ensures \result==NO_ERROR;
      ensures *pos==\old(*pos)-1-mqttProofHeaderWidth(\old(remainingLen));
      ensures \initialized(pos);
      ensures \initialized(buffer+(\old(*pos)-1-mqttProofHeaderWidth(\old(remainingLen))..\old(*pos)-1));
      ensures \separated(pos,buffer+(\old(*pos)-1-mqttProofHeaderWidth(\old(remainingLen))..\old(*pos)-1)) ==>
         buffer[\old(*pos)-1-mqttProofHeaderWidth(\old(remainingLen))]==mqttProofHeaderFlags(type,dup,qos,retain);
      ensures \separated(pos,buffer+(\old(*pos)-1-mqttProofHeaderWidth(\old(remainingLen))..\old(*pos)-1)) ==>
         (\forall integer j;0<=j<mqttProofHeaderWidth(\old(remainingLen)) ==>
            buffer[\old(*pos)-mqttProofHeaderWidth(\old(remainingLen))+j]==mqttProofHeaderLengthByte(\old(remainingLen),mqttProofHeaderWidth(\old(remainingLen)),j));
   complete behaviors;
   disjoint behaviors;
*/
error_t mqttSerializeHeader(uint8_t *buffer, size_t *pos, MqttPacketType type,
   bool_t dup, MqttQosLevel qos, bool_t retain, size_t remainingLen)
{
   uint_t i;
   uint_t k;
   size_t n;
   MqttPacketHeader *header;

   //Point to the current position
   n = *pos;

   //The Remaining Length is encoded using a variable length encoding scheme
   if(remainingLen < 128)
   {
      k = 1;
   }
   else if(remainingLen < 16384)
   {
      k = 2;
   }
   else if(remainingLen < 2097152)
   {
      k = 3;
   }
   else if(remainingLen < 268435456)
   {
      k = 4;
   }
   else
   {
      return ERROR_INVALID_LENGTH;
   }

   //Sanity check
   if(n < (sizeof(MqttPacketHeader) + k))
   {
      return ERROR_BUFFER_OVERFLOW;
   }

   //Position where to format the header
   n -= sizeof(MqttPacketHeader) + k;

   //Point to the MQTT packet header
   header = (MqttPacketHeader *) (buffer + n);

   //Encode the first byte of the header
   header->type = type;
   header->dup = dup;
   header->qos = qos;
   header->retain = retain;

   //Encode the Remaining Length field
   /*@
      loop invariant 0<=i<=k && 1<=k<=4;
      loop invariant k==mqttProofHeaderWidth(\at(remainingLen,Pre));
      loop invariant n==\at(*pos,Pre)-1-k;
      loop invariant 0<=n && n+k<\at(*pos,Pre);
      loop invariant remaining_digits: remainingLen==(\at(remainingLen,Pre)>>(7*i));
      loop invariant remainingLen>=0;
      loop invariant \initialized(buffer+(n..n+i));
      loop invariant buffer[n]==mqttProofHeaderFlags(type,dup,qos,retain);
      loop invariant \forall integer j;0<=j<i ==> buffer[n+1+j]==mqttProofHeaderLengthByte(\at(remainingLen,Pre),k,j);
      loop assigns i,remainingLen,header->length[0..k-1];
      loop variant k-i;
   */
   for(i = 0; i < k; i++)
   {
      //The least significant seven bits of each byte encode the data
      header->length[i] = remainingLen & 0xFF;
      remainingLen >>= 7;

      //The most significant bit is used to indicate that there are
      //following bytes in the representation
      if(remainingLen > 0)
      {
         header->length[i] |= 0x80;
      }
   }

   //Update current position
   *pos = n;

   //Successful processing
   return NO_ERROR;
}


/**
 * @brief Write a 8-bit integer to the output buffer
 * @param[in] buffer Pointer to the output buffer
 * @param[in] bufferLen Maximum number of bytes the output buffer can hold
 * @param[in,out] pos Current position
 * @param[in] value 8-bit integer to be serialized
 * @return Error code
 **/

/*@
   requires \valid(pos) && \initialized(pos);
   requires *pos <= SIZE_MAX-1;
   requires *pos+1<=bufferLen ==> \valid(buffer+(*pos .. *pos+0));
   requires *pos+1<=bufferLen ==> \separated(pos,buffer+(*pos .. *pos+0));
   terminates \true;
   exits \false;
   behavior insufficient:
      assumes *pos+1>bufferLen;
      assigns \result \from indirect:*pos,indirect:pos,indirect:bufferLen;
      ensures \result==ERROR_BUFFER_OVERFLOW;
      ensures *pos==\old(*pos);
   behavior success:
      assumes *pos+1<=bufferLen;
      assigns \result \from indirect:*pos,indirect:pos,indirect:bufferLen;
      assigns *pos \from *pos,indirect:*pos,indirect:pos,indirect:bufferLen;
      assigns buffer[*pos .. *pos+0] \from value,indirect:buffer,indirect:pos,indirect:*pos,indirect:bufferLen;
      ensures \initialized(buffer+(\old(*pos) .. \old(*pos)+0));
      ensures buffer[\old(*pos)]==value;
      ensures \result==NO_ERROR;
      ensures \initialized(pos);
      ensures *pos==\old(*pos)+1;
   complete behaviors;
   disjoint behaviors;
*/
error_t mqttSerializeByte(uint8_t *buffer, size_t bufferLen,
   size_t *pos, uint8_t value)
{
   size_t n;

   //Point to the current position
   n = *pos;

   //Make sure the output buffer is large enough
   if(n > bufferLen || sizeof(uint8_t) > (bufferLen - n))
   {
      return ERROR_BUFFER_OVERFLOW;
   }

   //Write the byte to the output buffer
   buffer[n++] = value;

   //Advance current position
   *pos = n;

   //Successful processing
   return NO_ERROR;
}


/**
 * @brief Write a 16-bit integer to the output buffer
 * @param[in] buffer Pointer to the output buffer
 * @param[in] bufferLen Maximum number of bytes the output buffer can hold
 * @param[in,out] pos Current position
 * @param[in] value 16-bit integer to be serialized
 * @return Error code
 **/

/*@
   requires \valid(pos) && \initialized(pos);
   requires *pos <= SIZE_MAX-2;
   requires *pos+2<=bufferLen ==> \valid(buffer+(*pos .. *pos+1));
   requires *pos+2<=bufferLen ==> \separated(pos,buffer+(*pos .. *pos+1));
   terminates \true;
   exits \false;
   behavior insufficient:
      assumes *pos+2>bufferLen;
      assigns \result \from indirect:*pos,indirect:pos,indirect:bufferLen;
      ensures \result==ERROR_BUFFER_OVERFLOW;
      ensures *pos==\old(*pos);
   behavior success:
      assumes *pos+2<=bufferLen;
      assigns \result \from indirect:*pos,indirect:pos,indirect:bufferLen;
      assigns *pos \from *pos,indirect:*pos,indirect:pos,indirect:bufferLen;
      assigns buffer[*pos .. *pos+1] \from value,indirect:buffer,indirect:pos,indirect:*pos,indirect:bufferLen;
      ensures \initialized(buffer+(\old(*pos) .. \old(*pos)+1));
      ensures buffer[\old(*pos)]==((value>>8)&255) && buffer[\old(*pos)+1]==(value&255);
      ensures \result==NO_ERROR;
      ensures \initialized(pos);
      ensures *pos==\old(*pos)+2;
   complete behaviors;
   disjoint behaviors;
*/
error_t mqttSerializeShort(uint8_t *buffer, size_t bufferLen,
   size_t *pos, uint16_t value)
{
   size_t n;

   //Point to the current position
   n = *pos;

   //Make sure the output buffer is large enough
   if(n > bufferLen || sizeof(uint16_t) > (bufferLen - n))
   {
      return ERROR_BUFFER_OVERFLOW;
   }

   //Write the short integer to the output buffer
   buffer[n++] = MSB(value);
   buffer[n++] = LSB(value);

   //Advance current position
   *pos = n;

   //Successful processing
   return NO_ERROR;
}


/**
 * @brief Serialize string
 * @param[in] buffer Pointer to the output buffer
 * @param[in] bufferLen Maximum number of bytes the output buffer can hold
 * @param[in,out] pos Current position
 * @param[in] string Pointer to the string to be serialized
 * @param[in] stringLen Length of the string, in bytes
 * @return Error code
 **/

/*@
   requires \valid_read(pos);
   requires \initialized(pos);
   requires *pos+2+stringLen <= bufferLen ==> (\valid(pos));
   requires *pos+2+stringLen <= bufferLen ==> (\valid(buffer+*pos));
   requires *pos+2+stringLen <= bufferLen ==> (\valid(buffer+(size_t)(*pos+1)));
   requires *pos+2+stringLen <= bufferLen ==> (\object_pointer(buffer+(size_t)(*pos+2)));
   requires *pos+2+stringLen <= bufferLen ==> (valid_or_empty(buffer+(size_t)(*pos+2),stringLen));
   requires *pos+2+stringLen <= bufferLen ==> (valid_read_or_empty((void *)string,stringLen));
   requires *pos+2+stringLen <= bufferLen ==> ((stringLen==2 && (const char *)string==(char *)buffer+*pos &&
         (const char *)string+1==(char *)buffer+(size_t)(*pos+1)) ||
         (\forall integer k; 0<=k<stringLen &&
         (const char *)string+k != (char *)buffer+*pos &&
         (const char *)string+k != (char *)buffer+(size_t)(*pos+1) ==>
         \initialized((const char *)string+k)));
   requires *pos+2+stringLen <= bufferLen ==> (\separated(((char *)string)+(0 .. stringLen-1),
         buffer+((size_t)(*pos+2) .. (size_t)(*pos+2)+(integer)stringLen-1)));
   terminates \true;
   exits \false;
   behavior insufficient:
      assumes *pos+2+stringLen > bufferLen;
      assigns \result \from indirect:pos,indirect:*pos,indirect:stringLen,indirect:bufferLen;
      ensures \result == ERROR_BUFFER_OVERFLOW;
      ensures *pos == \old(*pos);
   behavior success:
      assumes *pos+2+stringLen <= bufferLen;
      assigns *pos \from *pos,stringLen,indirect:pos,indirect:*pos,indirect:stringLen,indirect:bufferLen;
      assigns buffer[*pos],buffer[(size_t)(*pos+1)],
         buffer[(size_t)(*pos+2) .. (size_t)(*pos+2)+(integer)stringLen-1]
         \from ((char *)string)[0 .. stringLen-1],*pos,stringLen,
         indirect:buffer,indirect:pos,indirect:*pos,indirect:string,indirect:stringLen,indirect:bufferLen;
      assigns \result \from indirect:pos,indirect:*pos,indirect:stringLen,indirect:bufferLen;
      ensures \result == NO_ERROR;
      ensures *pos == (size_t)(\old(*pos)+2+stringLen);
      ensures \initialized(pos);
      ensures \initialized(buffer+\old(*pos));
      ensures \initialized(buffer+(size_t)(\old(*pos)+1));
      ensures \initialized(buffer+((size_t)(\old(*pos)+2) .. (size_t)(\old(*pos)+2)+(integer)stringLen-1));
      ensures \separated(pos,buffer+\old(*pos)) &&
         \separated(buffer+\old(*pos),buffer+((size_t)(\old(*pos)+2) .. (size_t)(\old(*pos)+2)+(integer)stringLen-1)) ==>
         buffer[\old(*pos)] == ((stringLen>>8)&255);
      ensures \separated(pos,buffer+(size_t)(\old(*pos)+1)) &&
         \separated(buffer+(size_t)(\old(*pos)+1),buffer+((size_t)(\old(*pos)+2) .. (size_t)(\old(*pos)+2)+(integer)stringLen-1)) ==>
         buffer[(size_t)(\old(*pos)+1)] == (stringLen&255);
      ensures \separated(pos,buffer+((size_t)(\old(*pos)+2) .. (size_t)(\old(*pos)+2)+(integer)stringLen-1)) ==>
         (\forall integer k;0<=k<stringLen ==>
          buffer[(size_t)(\old(*pos)+2)+k] ==
          ((const char *)string+k == (char *)buffer+\old(*pos) ? ((stringLen>>8)&255) :
           (const char *)string+k == (char *)buffer+(size_t)(\old(*pos)+1) ? (stringLen&255) :
           \old(((const unsigned char *)string)[k])));
   complete behaviors;
   disjoint behaviors;
*/
error_t mqttSerializeString(uint8_t *buffer, size_t bufferLen,
   size_t *pos, const void *string, size_t stringLen)
{
   size_t n;

   //Point to the current position
   n = *pos;

   //Make sure the output buffer is large enough to hold the string
   if(n > bufferLen || sizeof(uint16_t) > (bufferLen - n) ||
      stringLen > (bufferLen - n - sizeof(uint16_t)))
   {
      return ERROR_BUFFER_OVERFLOW;
   }

   //Encode the length field
   buffer[n++] = MSB(stringLen);
   buffer[n++] = LSB(stringLen);

   //Write the string to the output buffer
   osMemcpy(buffer + n, string, stringLen);

   //Advance current position
   *pos = n + stringLen;

   //Successful processing
   return NO_ERROR;
}


/**
 * @brief Serialize raw data
 * @param[in] buffer Pointer to the output buffer
 * @param[in] bufferLen Maximum number of bytes the output buffer can hold
 * @param[in,out] pos Current position
 * @param[in] data Pointer to the raw data to be serialized
 * @param[in] dataLen Length of the raw data, in bytes
 * @return Error code
 **/

/*@
   requires \valid_read(pos);
   requires \initialized(pos);
   terminates \true;
   exits \false;
   behavior insufficient:
      assumes *pos+dataLen > bufferLen;
      assigns \result \from indirect:pos,indirect:*pos,indirect:dataLen,indirect:bufferLen;
      ensures \result == ERROR_BUFFER_OVERFLOW;
      ensures *pos == \old(*pos);
   behavior success:
      assumes *pos+dataLen <= bufferLen;
      requires \valid(pos);
      requires \object_pointer(buffer+*pos);
      requires valid_or_empty(buffer+*pos,dataLen);
      requires valid_read_or_empty((void *)data,dataLen);
      requires \initialized(((char *)data)+(0 .. dataLen-1));
      requires \separated(buffer+(*pos .. *pos+dataLen-1),((char *)data)+(0 .. dataLen-1));
      assigns *pos \from *pos,dataLen,indirect:pos,indirect:*pos,indirect:dataLen,indirect:bufferLen;
      assigns buffer[*pos .. *pos+dataLen-1] \from ((char *)data)[0 .. dataLen-1],*pos,dataLen,indirect:buffer,indirect:pos,indirect:*pos,indirect:data,indirect:dataLen,indirect:bufferLen;
      assigns \result \from indirect:pos,indirect:*pos,indirect:dataLen,indirect:bufferLen;
      ensures \result == NO_ERROR;
      ensures *pos == (size_t)(\old(*pos)+dataLen);
      ensures \initialized(pos);
      ensures \initialized(buffer+(\old(*pos) .. \old(*pos)+dataLen-1));
      ensures \separated(pos,buffer+(\old(*pos) .. \old(*pos)+dataLen-1)) ==> (\forall integer j; 0 <= j < dataLen ==> buffer[\old(*pos)+j] == \old(((unsigned char *)data)[j]));
   complete behaviors;
   disjoint behaviors;
*/
error_t mqttSerializeData(uint8_t *buffer, size_t bufferLen,
   size_t *pos, const void *data, size_t dataLen)
{
   size_t n;

   //Point to the current position
   n = *pos;

   //Make sure the output buffer is large enough to hold the data
   if(n > bufferLen || dataLen > (bufferLen - n))
   {
      return ERROR_BUFFER_OVERFLOW;
   }

   //Write the data to the output buffer
   osMemcpy(buffer + n, data, dataLen);

   //Advance current position
   *pos = n + dataLen;

   //Successful processing
   return NO_ERROR;
}


/**
 * @brief Deserialize fixed header
 * @param[in] buffer Pointer to the input buffer
 * @param[in] bufferLen Length of the input buffer
 * @param[in,out] pos Current position
 * @param[out] type MQTT control packet type
 * @param[out] dup DUP flag from the fixed header
 * @param[out] qos QoS field from the fixed header
 * @param[out] retain RETAIN flag from the fixed header
 * @param[out] remainingLen Length of the variable header and the payload
 * @return Error code
 **/

/*@
   //Bounded-loop candidate; memory validity, exact effects and dependencies remain unresolved.
   terminates \true;
   exits \false;
   assigns ((char *)pos)[..], ((char *)type)[..], ((char *)dup)[..], ((char *)qos)[..], ((char *)retain)[..], ((char *)remainingLen)[..];
*/
error_t mqttDeserializeHeader(uint8_t *buffer, size_t bufferLen, size_t *pos,
   MqttPacketType *type, bool_t *dup, MqttQosLevel *qos, bool_t *retain, size_t *remainingLen)
{
   uint_t i;
   size_t n;
   MqttPacketHeader *header;

   //Point to the current position
   n = *pos;

   //Make sure the input buffer is large enough
   if(n > bufferLen || sizeof(MqttPacketHeader) > (bufferLen - n))
   {
      return ERROR_INVALID_LENGTH;
   }

   //Point to the MQTT packet header
   header = (MqttPacketHeader *) (buffer + n);

   //Save MQTT control packet type
   *type = (MqttPacketType) header->type;

   //Save flags
   *dup = header->dup;
   *qos = (MqttQosLevel) header->qos;
   *retain = header->retain;

   //Advance current position
   n += sizeof(MqttPacketHeader);

   //Prepare to decode the Remaining Length field
   *remainingLen = 0;

   //The Remaining Length is encoded using a variable length encoding scheme
   /*@
      loop invariant decoder_iterations: 0<=i<=4;
      loop assigns i,n,*remainingLen;
      loop variant 4-i;
   */
   for(i = 0; i < 4; i++)
   {
      //Sanity check
      if(n > bufferLen || sizeof(uint8_t) > (bufferLen - n))
      {
         return ERROR_INVALID_LENGTH;
      }

      //Advance current position
      n += sizeof(uint8_t);

      //The most significant bit is used to indicate that there are
      //following bytes in the representation
      if(header->length[i] & 0x80)
      {
         //Applications can send control packets of size up to 256 MB
         if(i == 3)
         {
            return ERROR_INVALID_SYNTAX;
         }

         //The least significant seven bits of each byte encode the data
         *remainingLen |= (header->length[i] & 0x7F) << (7 * i);
      }
      else
      {
         //The least significant seven bits of each byte encode the data
         *remainingLen |= header->length[i] << (7 * i);
         //This is the last byte
         break;
      }
   }

   //Return the current position
   *pos = n;

   //Successful processing
   return NO_ERROR;
}


/**
 * @brief Read a 8-bit integer from the input buffer
 * @param[in] buffer Pointer to the input buffer
 * @param[in] bufferLen Length of the input buffer
 * @param[in,out] pos Current position
 * @param[out] value Value of the 8-bit integer
 * @return Error code
 **/

/*@
   requires \valid(pos) && \initialized(pos);
   requires *pos <= SIZE_MAX-1;
   requires *pos+1<=bufferLen ==> \valid_read(buffer+(*pos .. *pos+0));
   requires *pos+1<=bufferLen ==> \separated(pos,buffer+(*pos .. *pos+0));
   requires *pos+1<=bufferLen ==> \initialized(buffer+(*pos .. *pos+0));
   requires *pos+1<=bufferLen ==> \valid(value) && \separated(pos,value);
   terminates \true;
   exits \false;
   behavior insufficient:
      assumes *pos+1>bufferLen;
      assigns \result \from indirect:*pos,indirect:pos,indirect:bufferLen;
      ensures \result==ERROR_BUFFER_OVERFLOW;
      ensures *pos==\old(*pos);
   behavior success:
      assumes *pos+1<=bufferLen;
      assigns \result \from indirect:*pos,indirect:pos,indirect:bufferLen;
      assigns *pos \from *pos,indirect:*pos,indirect:pos,indirect:bufferLen;
      assigns *value \from buffer[*pos .. *pos+0],indirect:buffer,indirect:pos,indirect:*pos,indirect:bufferLen,indirect:value;
      ensures \initialized(value);
      ensures *value==\old(buffer[*pos]);
      ensures \result==NO_ERROR;
      ensures \initialized(pos);
      ensures *pos==\old(*pos)+1;
   complete behaviors;
   disjoint behaviors;
*/
error_t mqttDeserializeByte(uint8_t *buffer, size_t bufferLen,
   size_t *pos, uint8_t *value)
{
   size_t n;

   //Point to the current position
   n = *pos;

   //Make sure the input buffer is large enough
   if(n > bufferLen || sizeof(uint8_t) > (bufferLen - n))
   {
      return ERROR_BUFFER_OVERFLOW;
   }

   //Read the short integer from the input buffer
   *value = buffer[n];

   //Advance current position
   *pos = n + sizeof(uint8_t);

   //Successful processing
   return NO_ERROR;
}


/**
 * @brief Read a 16-bit integer from the input buffer
 * @param[in] buffer Pointer to the input buffer
 * @param[in] bufferLen Length of the input buffer
 * @param[in,out] pos Current position
 * @param[out] value Value of the 16-bit integer
 * @return Error code
 **/

/*@
   requires \valid(pos) && \initialized(pos);
   requires *pos <= SIZE_MAX-2;
   requires *pos+2<=bufferLen ==> \valid_read(buffer+(*pos .. *pos+1));
   requires *pos+2<=bufferLen ==> \separated(pos,buffer+(*pos .. *pos+1));
   requires *pos+2<=bufferLen ==> \initialized(buffer+(*pos .. *pos+1));
   requires *pos+2<=bufferLen ==> \valid(value) && \separated(pos,value);
   terminates \true;
   exits \false;
   behavior insufficient:
      assumes *pos+2>bufferLen;
      assigns \result \from indirect:*pos,indirect:pos,indirect:bufferLen;
      ensures \result==ERROR_BUFFER_OVERFLOW;
      ensures *pos==\old(*pos);
   behavior success:
      assumes *pos+2<=bufferLen;
      assigns \result \from indirect:*pos,indirect:pos,indirect:bufferLen;
      assigns *pos \from *pos,indirect:*pos,indirect:pos,indirect:bufferLen;
      assigns *value \from buffer[*pos .. *pos+1],indirect:buffer,indirect:pos,indirect:*pos,indirect:bufferLen,indirect:value;
      ensures \initialized(value);
      ensures *value==((\old(buffer[*pos])<<8)|\old(buffer[*pos+1]));
      ensures \result==NO_ERROR;
      ensures \initialized(pos);
      ensures *pos==\old(*pos)+2;
   complete behaviors;
   disjoint behaviors;
*/
error_t mqttDeserializeShort(uint8_t *buffer, size_t bufferLen,
   size_t *pos, uint16_t *value)
{
   size_t n;

   //Point to the current position
   n = *pos;

   //Make sure the input buffer is large enough
   if(n > bufferLen || sizeof(uint16_t) > (bufferLen - n))
   {
      return ERROR_BUFFER_OVERFLOW;
   }

   //Read the short integer from the input buffer
   *value = (buffer[n] << 8) | buffer[n + 1];

   //Advance current position
   *pos = n + sizeof(uint16_t);

   //Successful processing
   return NO_ERROR;
}


/**
 * @brief Deserialize string
 * @param[in] buffer Pointer to the input buffer
 * @param[in] bufferLen Length of the input buffer
 * @param[in,out] pos Current position
 * @param[out] string Pointer to the string
 * @param[out] stringLen Length of the string, in bytes
 * @return Error code
 **/

/*@
   requires \valid(pos) && \initialized(pos);
   requires *pos <= SIZE_MAX-2;
   requires *pos+2<=bufferLen ==> \valid_read(buffer+(*pos .. *pos+1));
   requires *pos+2<=bufferLen ==> \initialized(buffer+(*pos .. *pos+1));
   requires *pos+2<=bufferLen ==> \valid(stringLen) && \separated(pos,stringLen);
   requires *pos+2<=bufferLen ==> ((size_t)(buffer[*pos]<<8)|(size_t)buffer[*pos+1]) <= SIZE_MAX-(*pos+2);
   requires *pos+2<=bufferLen && *pos+2+((size_t)(buffer[*pos]<<8)|(size_t)buffer[*pos+1])<=bufferLen ==> \valid_read(buffer+(*pos .. *pos+1+((size_t)(buffer[*pos]<<8)|(size_t)buffer[*pos+1])));
   requires *pos+2<=bufferLen && *pos+2+((size_t)(buffer[*pos]<<8)|(size_t)buffer[*pos+1])<=bufferLen ==> \valid(string) && \separated(string,pos,stringLen);
   terminates \true;
   exits \false;
   behavior missing_prefix:
      assumes *pos+2>bufferLen;
      assigns \result \from indirect:pos,indirect:*pos,indirect:bufferLen;
      ensures \result==ERROR_BUFFER_OVERFLOW;
      ensures *pos==\old(*pos);
   behavior missing_payload:
      assumes *pos+2<=bufferLen && *pos+2+((size_t)(buffer[*pos]<<8)|(size_t)buffer[*pos+1])>bufferLen;
      assigns \result \from indirect:pos,indirect:*pos,indirect:bufferLen,indirect:buffer,indirect:buffer[*pos .. *pos+1];
      assigns *stringLen \from buffer[*pos .. *pos+1],indirect:buffer,indirect:pos,indirect:*pos,indirect:bufferLen,indirect:stringLen;
      ensures \result==ERROR_BUFFER_OVERFLOW;
      ensures *pos==\old(*pos);
      ensures \initialized(stringLen);
      ensures *stringLen==\old(((size_t)(buffer[*pos]<<8)|(size_t)buffer[*pos+1]));
   behavior success:
      assumes *pos+2<=bufferLen && *pos+2+((size_t)(buffer[*pos]<<8)|(size_t)buffer[*pos+1])<=bufferLen;
      assigns \result \from indirect:pos,indirect:*pos,indirect:bufferLen,indirect:buffer,indirect:buffer[*pos .. *pos+1];
      assigns *stringLen \from buffer[*pos .. *pos+1],indirect:buffer,indirect:pos,indirect:*pos,indirect:bufferLen,indirect:stringLen;
      assigns *string \from buffer,*pos,indirect:pos,indirect:bufferLen,indirect:buffer,indirect:buffer[*pos .. *pos+1],indirect:string;
      assigns *pos \from *pos,buffer[*pos .. *pos+1],indirect:pos,indirect:bufferLen,indirect:buffer,indirect:stringLen;
      ensures \result==NO_ERROR;
      ensures \initialized(stringLen);
      ensures *stringLen==\old(((size_t)(buffer[*pos]<<8)|(size_t)buffer[*pos+1]));
      ensures \initialized(string);
      ensures *string==(char_t *)(buffer+\old(*pos)+2);
      ensures \initialized(pos);
      ensures *pos==\old(*pos)+2+\old(((size_t)(buffer[*pos]<<8)|(size_t)buffer[*pos+1]));
   complete behaviors;
   disjoint behaviors;
*/
error_t mqttDeserializeString(uint8_t *buffer, size_t bufferLen,
   size_t *pos, char_t **string, size_t *stringLen)
{
   size_t n;

   //Point to the current position
   n = *pos;

   //Make sure the input buffer is large enough
   if(n > bufferLen || sizeof(uint16_t) > (bufferLen - n))
   {
      return ERROR_BUFFER_OVERFLOW;
   }

   //Decode the length field
   *stringLen = (buffer[n] << 8) | buffer[n + 1];

   //Make sure the input buffer is large enough
   if(*stringLen > (bufferLen - n - sizeof(uint16_t)))
   {
      return ERROR_BUFFER_OVERFLOW;
   }

   //Read the string from the input buffer
   *string = (char_t *) buffer + n + 2;

   //Advance current position
   *pos = n + 2 + *stringLen;

   //Successful processing
   return NO_ERROR;
}


/**
 * @brief Determine whether a timeout error has occurred
 * @param[in] context Pointer to the MQTT client context
 * @return Error code
 **/

/*@
#if defined(_OS_PORT_NONE_H)
#if (NET_RTOS_SUPPORT == DISABLED)
   requires \valid_read(context);
   requires \initialized(&context->startTime);
   requires \initialized(&context->settings.timeout);
   requires \initialized(&systemTicks);
   terminates \true;
   exits \false;
   assigns \result \from indirect:context,indirect:context->startTime,indirect:context->settings.timeout,indirect:systemTicks;
   ensures \result == ERROR_TIMEOUT || \result == ERROR_WOULD_BLOCK;
#else
   terminates \true;
   exits \false;
   assigns \result \from \nothing;
   ensures \result == ERROR_TIMEOUT;
#endif
#endif
*/
error_t mqttClientCheckTimeout(MqttClientContext *context)
{
#if (NET_RTOS_SUPPORT == DISABLED)
   error_t error;
   systime_t time;

   //Get current time
   time = osGetSystemTime();

   //Check whether the timeout has elapsed
   if(timeCompare(time, context->startTime + context->settings.timeout) >= 0)
   {
      //Report a timeout error
      error = ERROR_TIMEOUT;
   }
   else
   {
      //The operation would block
      error = ERROR_WOULD_BLOCK;
   }

   //Return status code
   return error;
#else
   //Report a timeout error
   return ERROR_TIMEOUT;
#endif
}

#endif
