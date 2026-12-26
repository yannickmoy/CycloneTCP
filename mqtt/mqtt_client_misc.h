/**
 * @file mqtt_client_misc.h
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

#ifndef _MQTT_CLIENT_MISC_H
#define _MQTT_CLIENT_MISC_H

//Dependencies
#include "core/net.h"
#include "mqtt/mqtt_client.h"

//C++ guard
#ifdef __cplusplus
extern "C" {
#endif

//MQTT client related functions
/*@
   requires \valid(context);
   terminates \true;
   exits \false;
   assigns context->state \from newState, indirect: context;
   ensures \initialized(&context->state);
   ensures context->state == newState;
*/
void mqttClientChangeState(MqttClientContext *context,
   MqttClientState newState);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t mqttClientProcessEvents(MqttClientContext *context, systime_t timeout);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t mqttClientCheckKeepAlive(MqttClientContext *context);

/*@
   logic integer mqttProofHeaderWidth(integer n) = n<128?1:n<16384?2:n<2097152?3:4;
   logic integer mqttProofHeaderFactor(integer i) = i<=0?1:i==1?128:i==2?16384:i==3?2097152:268435456;
   logic integer mqttProofHeaderFlags(integer type,integer dup,integer qos,integer retain) =
      ((type&15)<<4)|((dup&1)<<3)|((qos&3)<<1)|(retain&1);
   logic integer mqttProofHeaderLengthByte(integer n,integer k,integer i) =
      (n/mqttProofHeaderFactor(i))%128+(i+1<k?128:0);
*/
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
   bool_t dup, MqttQosLevel qos, bool_t retain, size_t remainingLen);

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
   size_t *pos, uint8_t value);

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
   size_t *pos, uint16_t value);

/*@
   requires \valid_read(pos);
   requires \initialized(pos);
   requires (size_t)(*pos+2+stringLen) <= bufferLen ==> (\valid(pos));
   requires (size_t)(*pos+2+stringLen) <= bufferLen ==> (\valid(buffer+*pos));
   requires (size_t)(*pos+2+stringLen) <= bufferLen ==> (\valid(buffer+(size_t)(*pos+1)));
   requires (size_t)(*pos+2+stringLen) <= bufferLen ==> (\object_pointer(buffer+(size_t)(*pos+2)));
   requires (size_t)(*pos+2+stringLen) <= bufferLen ==> (valid_or_empty(buffer+(size_t)(*pos+2),stringLen));
   requires (size_t)(*pos+2+stringLen) <= bufferLen ==> (valid_read_or_empty((void *)string,stringLen));
   requires (size_t)(*pos+2+stringLen) <= bufferLen ==> ((stringLen==2 && (const char *)string==(char *)buffer+*pos &&
         (const char *)string+1==(char *)buffer+(size_t)(*pos+1)) ||
         (\forall integer k; 0<=k<stringLen &&
         (const char *)string+k != (char *)buffer+*pos &&
         (const char *)string+k != (char *)buffer+(size_t)(*pos+1) ==>
         \initialized((const char *)string+k)));
   requires (size_t)(*pos+2+stringLen) <= bufferLen ==> (\separated(((char *)string)+(0 .. stringLen-1),
         buffer+((size_t)(*pos+2) .. (size_t)(*pos+2)+(integer)stringLen-1)));
   terminates \true;
   exits \false;
   behavior insufficient:
      assumes (size_t)(*pos+2+stringLen) > bufferLen;
      assigns \result \from indirect:pos,indirect:*pos,indirect:stringLen,indirect:bufferLen;
      ensures \result == ERROR_BUFFER_OVERFLOW;
      ensures *pos == \old(*pos);
   behavior success:
      assumes (size_t)(*pos+2+stringLen) <= bufferLen;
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
   size_t *pos, const void *string, size_t stringLen);

/*@
   requires \valid_read(pos);
   requires \initialized(pos);
   terminates \true;
   exits \false;
   behavior insufficient:
      assumes (size_t)(*pos+dataLen) > bufferLen;
      assigns \result \from indirect:pos,indirect:*pos,indirect:dataLen,indirect:bufferLen;
      ensures \result == ERROR_BUFFER_OVERFLOW;
      ensures *pos == \old(*pos);
   behavior success:
      assumes (size_t)(*pos+dataLen) <= bufferLen;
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
   size_t *pos, const void *data, size_t dataLen);

/*@
   //Bounded-loop candidate; memory validity, exact effects and dependencies remain unresolved.
   terminates \true;
   exits \false;
   assigns ((char *)pos)[..], ((char *)type)[..], ((char *)dup)[..], ((char *)qos)[..], ((char *)retain)[..], ((char *)remainingLen)[..];
*/
error_t mqttDeserializeHeader(uint8_t *buffer, size_t bufferLen, size_t *pos,
   MqttPacketType *type, bool_t *dup, MqttQosLevel *qos, bool_t *retain, size_t *remainingLen);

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
   size_t *pos, uint8_t *value);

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
   size_t *pos, uint16_t *value);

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
   size_t *pos, char_t **string, size_t *stringLen);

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
error_t mqttClientCheckTimeout(MqttClientContext *context);

//C++ guard
#ifdef __cplusplus
}
#endif

#endif
