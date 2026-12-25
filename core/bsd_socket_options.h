/**
 * @file bsd_socket_options.h
 * @brief BSD socket options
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

#ifndef _BSD_SOCKET_OPTIONS_H
#define _BSD_SOCKET_OPTIONS_H

//Dependencies
#include "core/net.h"
#include "core/bsd_socket.h"

//C++ guard
#ifdef __cplusplus
extern "C" {
#endif

//BSD socket related functions
/*@
#if 1 && defined(_OS_PORT_NONE_H)
   //Original no-RTOS object, initialized-field and separation domain retained.
   requires \valid(socket);
   requires \valid_read(optval);
   requires \initialized(optval);
   requires \separated(socket,optval);
   requires \initialized(&socket->options) && \initialized(&socket->netContext);
   requires \valid(socket->netContext);
   terminates \true;
   exits \false;
   behavior fits:
      assumes optlen>=sizeof(int_t);
      assigns socket->options \from socket->options,indirect:socket,indirect:optlen,indirect:optval,indirect:*optval;
      assigns \result \from indirect:optlen;
      ensures \result==SOCKET_SUCCESS;
      ensures socket->options==(\old(*optval)!=0 ? (\old(socket->options) | SOCKET_OPTION_REUSE_ADDR) : (\old(socket->options) & (uint_t)~SOCKET_OPTION_REUSE_ADDR));
      ensures \initialized(&socket->options);
      ensures \initialized{Pre}(&socket->errnoCode) ==> socket->errnoCode==\old(socket->errnoCode);
   behavior short_buffer:
      assumes optlen<sizeof(int_t);
      assigns socket->errnoCode \from indirect:socket,indirect:optlen;
      assigns \result \from indirect:optlen;
      ensures \result==SOCKET_ERROR;
      ensures socket->errnoCode==EFAULT;
      ensures \initialized(&socket->errnoCode);
      ensures socket->options==\old(socket->options);
   complete behaviors;
   disjoint behaviors;
#else
   assigns \everything;
#endif
*/
int_t socketSetSoReuseAddrOption(Socket *socket, const int_t *optval,
   socklen_t optlen);

/*@
#if 1 && defined(_OS_PORT_NONE_H)
   //Original object, context, initialized-field and separation domain retained.
   requires \valid(socket);
   requires \valid_read(optval);
   requires \initialized(optval);
   requires \separated(socket,optval);
   requires \initialized(&socket->netContext) && \initialized(&socket->options);
   requires \valid(socket->netContext);
   terminates \true;
   exits \false;
   behavior fits:
      assumes optlen>=sizeof(int_t);
      assigns socket->options \from socket->options,indirect:socket,indirect:optlen,indirect:optval,indirect:*optval;
      assigns \result \from indirect:optlen;
      ensures \result==SOCKET_SUCCESS;
      ensures socket->options==(\old(*optval)!=0 ? (\old(socket->options) | SOCKET_OPTION_BROADCAST) : (\old(socket->options) & (uint_t)~SOCKET_OPTION_BROADCAST));
      ensures \initialized(&socket->options);
      ensures \initialized{Pre}(&socket->errnoCode) ==> socket->errnoCode==\old(socket->errnoCode);
   behavior short_buffer:
      assumes optlen<sizeof(int_t);
      assigns socket->errnoCode \from indirect:socket,indirect:optlen;
      assigns \result \from indirect:optlen;
      ensures \result==SOCKET_ERROR;
      ensures socket->errnoCode==EFAULT;
      ensures \initialized(&socket->errnoCode);
      ensures \initialized{Pre}(&socket->options) ==> socket->options==\old(socket->options);
   complete behaviors;
   disjoint behaviors;
#else
   assigns \everything;
#endif
*/
int_t socketSetSoBroadcastOption(Socket *socket, const int_t *optval,
   socklen_t optlen);

/*@
#if defined(_OS_PORT_NONE_H)
   //Original timeval initialization, object and context requirements retained.
   requires \valid(socket);
   requires \valid_read(optval);
   requires \initialized(optval);
   requires \separated(socket,optval);
   requires \initialized(&socket->netContext);
   requires \valid(socket->netContext);
   terminates \true;
   exits \false;
   behavior fits:
      assumes optlen>=sizeof(struct timeval) && (0<=optval->tv_sec && 0<=optval->tv_usec && optval->tv_usec<1000000 && optval->tv_sec<=(INT32_MAX-optval->tv_usec/1000)/1000);
      assigns socket->timeout \from optval->tv_sec,optval->tv_usec,indirect:optval->tv_sec,indirect:optval->tv_usec,indirect:socket,indirect:optlen,indirect:optval;
      assigns \result \from indirect:optlen,indirect:optval,indirect:optval->tv_sec,indirect:optval->tv_usec;
      ensures \result==SOCKET_SUCCESS;
      ensures socket->timeout==((\old(optval->tv_sec)==0 && \old(optval->tv_usec)==0) ? INFINITE_DELAY : \old(optval->tv_sec)*1000+\old(optval->tv_usec)/1000);
      ensures \initialized(&socket->timeout);
      ensures \initialized{Pre}(&socket->errnoCode) ==> socket->errnoCode==\old(socket->errnoCode);
   behavior invalid_value:
      assumes optlen>=sizeof(struct timeval) && !(0<=optval->tv_sec && 0<=optval->tv_usec && optval->tv_usec<1000000 && optval->tv_sec<=(INT32_MAX-optval->tv_usec/1000)/1000);
      assigns socket->errnoCode \from indirect:socket,indirect:optlen,indirect:optval,indirect:optval->tv_sec,indirect:optval->tv_usec;
      assigns \result \from indirect:optlen,indirect:optval,indirect:optval->tv_sec,indirect:optval->tv_usec;
      ensures \result==SOCKET_ERROR;
      ensures socket->errnoCode==EINVAL;
      ensures \initialized(&socket->errnoCode);
      ensures \initialized{Pre}(&socket->timeout) ==> socket->timeout==\old(socket->timeout);
   behavior short_buffer:
      assumes optlen<sizeof(struct timeval);
      assigns socket->errnoCode \from indirect:socket,indirect:optlen;
      assigns \result \from indirect:optlen;
      ensures \result==SOCKET_ERROR;
      ensures socket->errnoCode==EFAULT;
      ensures \initialized(&socket->errnoCode);
      ensures \initialized{Pre}(&socket->timeout) ==> socket->timeout==\old(socket->timeout);
   complete behaviors;
   disjoint behaviors;
#else
   assigns \everything;
#endif
*/
int_t socketSetSoSndTimeoOption(Socket *socket, const struct timeval *optval,
   socklen_t optlen);

/*@
#if defined(_OS_PORT_NONE_H)
   //Original timeval initialization, object and context requirements retained.
   requires \valid(socket);
   requires \valid_read(optval);
   requires \initialized(optval);
   requires \separated(socket,optval);
   requires \initialized(&socket->netContext);
   requires \valid(socket->netContext);
   terminates \true;
   exits \false;
   behavior fits:
      assumes optlen>=sizeof(struct timeval) && (0<=optval->tv_sec && 0<=optval->tv_usec && optval->tv_usec<1000000 && optval->tv_sec<=(INT32_MAX-optval->tv_usec/1000)/1000);
      assigns socket->timeout \from optval->tv_sec,optval->tv_usec,indirect:optval->tv_sec,indirect:optval->tv_usec,indirect:socket,indirect:optlen,indirect:optval;
      assigns \result \from indirect:optlen,indirect:optval,indirect:optval->tv_sec,indirect:optval->tv_usec;
      ensures \result==SOCKET_SUCCESS;
      ensures socket->timeout==((\old(optval->tv_sec)==0 && \old(optval->tv_usec)==0) ? INFINITE_DELAY : \old(optval->tv_sec)*1000+\old(optval->tv_usec)/1000);
      ensures \initialized(&socket->timeout);
      ensures \initialized{Pre}(&socket->errnoCode) ==> socket->errnoCode==\old(socket->errnoCode);
   behavior invalid_value:
      assumes optlen>=sizeof(struct timeval) && !(0<=optval->tv_sec && 0<=optval->tv_usec && optval->tv_usec<1000000 && optval->tv_sec<=(INT32_MAX-optval->tv_usec/1000)/1000);
      assigns socket->errnoCode \from indirect:socket,indirect:optlen,indirect:optval,indirect:optval->tv_sec,indirect:optval->tv_usec;
      assigns \result \from indirect:optlen,indirect:optval,indirect:optval->tv_sec,indirect:optval->tv_usec;
      ensures \result==SOCKET_ERROR;
      ensures socket->errnoCode==EINVAL;
      ensures \initialized(&socket->errnoCode);
      ensures \initialized{Pre}(&socket->timeout) ==> socket->timeout==\old(socket->timeout);
   behavior short_buffer:
      assumes optlen<sizeof(struct timeval);
      assigns socket->errnoCode \from indirect:socket,indirect:optlen;
      assigns \result \from indirect:optlen;
      ensures \result==SOCKET_ERROR;
      ensures socket->errnoCode==EFAULT;
      ensures \initialized(&socket->errnoCode);
      ensures \initialized{Pre}(&socket->timeout) ==> socket->timeout==\old(socket->timeout);
   complete behaviors;
   disjoint behaviors;
#else
   assigns \everything;
#endif
*/
int_t socketSetSoRcvTimeoOption(Socket *socket, const struct timeval *optval,
   socklen_t optlen);

/*@
#if TCP_SUPPORT == ENABLED && defined(_OS_PORT_NONE_H)
 requires \valid(socket);
 requires \valid_read(optval);
 requires \initialized(optval);
 requires \separated(socket,optval);
 requires \initialized(&socket->netContext) && \initialized(&socket->state) && \initialized(&socket->type);
 requires \valid(socket->netContext);
 terminates \true; exits \false;
 behavior short_buffer:
  assumes optlen<sizeof(int_t);
  assigns socket->errnoCode \from indirect:socket,indirect:optlen;
  assigns \result \from indirect:optlen;
  ensures \result==SOCKET_ERROR;
  ensures socket->errnoCode==EFAULT;
  ensures \initialized(&socket->errnoCode);
  ensures \initialized{Pre}(&socket->txBufferSize) ==> socket->txBufferSize==\old(socket->txBufferSize);
 behavior changed:
  assumes optlen>=sizeof(int_t);
  assumes socket->type==SOCKET_TYPE_STREAM && socket->state==TCP_STATE_CLOSED && 1<=(size_t)*optval<=TCP_MAX_TX_BUFFER_SIZE;
  assigns socket->txBufferSize \from *optval,indirect:socket,indirect:socket->type,indirect:socket->state,indirect:optlen,indirect:optval,indirect:*optval;
  assigns \result \from indirect:optlen;
  ensures \result==SOCKET_SUCCESS;
  ensures socket->txBufferSize==(size_t)\old(*optval);
  ensures \initialized(&socket->txBufferSize);
  ensures \initialized{Pre}(&socket->errnoCode) ==> socket->errnoCode==\old(socket->errnoCode);
 behavior unchanged:
  assumes optlen>=sizeof(int_t);
  assumes socket->type!=SOCKET_TYPE_STREAM || socket->state!=TCP_STATE_CLOSED || (size_t)*optval<1 || (size_t)*optval>TCP_MAX_TX_BUFFER_SIZE;
  assigns \result \from indirect:optlen;
  ensures \result==SOCKET_SUCCESS;
  ensures \initialized{Pre}(&socket->txBufferSize) ==> socket->txBufferSize==\old(socket->txBufferSize);
  ensures \initialized{Pre}(&socket->errnoCode) ==> socket->errnoCode==\old(socket->errnoCode);
 complete behaviors; disjoint behaviors;
#else
 assigns \everything;
#endif
*/
int_t socketSetSoSndBufOption(Socket *socket, const int_t *optval,
   socklen_t optlen);

/*@
#if TCP_SUPPORT == ENABLED && TCP_WINDOW_SCALE_SUPPORT == ENABLED && TCP_MAX_RX_BUFFER_SIZE <= UINT16_MAX && defined(_OS_PORT_NONE_H)
 requires \valid(socket);
 requires \valid_read(optval);
 requires \initialized(optval);
 requires \separated(socket,optval);
 requires \initialized(&socket->netContext) && \initialized(&socket->rxBufferSize) && \initialized(&socket->state) && \initialized(&socket->type);
 requires \valid(socket->netContext);
 terminates \true; exits \false;
 behavior short_buffer:
  assumes optlen<sizeof(int_t);
  assigns socket->errnoCode \from indirect:socket,indirect:optlen;
  assigns \result \from indirect:optlen;
  ensures \result==SOCKET_ERROR;
  ensures socket->errnoCode==EFAULT;
  ensures \initialized(&socket->errnoCode);
  ensures \initialized{Pre}(&socket->rxBufferSize) ==> socket->rxBufferSize==\old(socket->rxBufferSize);
  ensures \initialized{Pre}(&socket->rcvWndShift) ==> socket->rcvWndShift==\old(socket->rcvWndShift);
 behavior changed:
  assumes optlen>=sizeof(int_t);
  assumes socket->type==SOCKET_TYPE_STREAM && socket->state==TCP_STATE_CLOSED && 1<=(size_t)*optval<=TCP_MAX_RX_BUFFER_SIZE;
  assigns socket->rxBufferSize \from *optval,indirect:socket,indirect:socket->type,indirect:socket->state,indirect:optlen,indirect:optval,indirect:*optval;
  assigns socket->rcvWndShift \from *optval,indirect:socket,indirect:socket->type,indirect:socket->state,indirect:optlen,indirect:optval,indirect:*optval;
  assigns \result \from indirect:optlen;
  ensures \result==SOCKET_SUCCESS;
  ensures socket->rxBufferSize==(size_t)\old(*optval);
  ensures \initialized(&socket->rxBufferSize);
  ensures socket->rcvWndShift==0;
  ensures \initialized(&socket->rcvWndShift);
  ensures \initialized{Pre}(&socket->errnoCode) ==> socket->errnoCode==\old(socket->errnoCode);
 behavior unchanged:
  assumes optlen>=sizeof(int_t);
  assumes socket->type!=SOCKET_TYPE_STREAM || socket->state!=TCP_STATE_CLOSED || (size_t)*optval<1 || (size_t)*optval>TCP_MAX_RX_BUFFER_SIZE;
  assigns \result \from indirect:optlen;
  ensures \result==SOCKET_SUCCESS;
  ensures \initialized{Pre}(&socket->rxBufferSize) ==> socket->rxBufferSize==\old(socket->rxBufferSize);
  ensures \initialized{Pre}(&socket->rcvWndShift) ==> socket->rcvWndShift==\old(socket->rcvWndShift);
  ensures \initialized{Pre}(&socket->errnoCode) ==> socket->errnoCode==\old(socket->errnoCode);
 complete behaviors; disjoint behaviors;
#else
 assigns \everything;
#endif
*/
int_t socketSetSoRcvBufOption(Socket *socket, const int_t *optval,
   socklen_t optlen);

/*@
#if TCP_SUPPORT == ENABLED && TCP_KEEP_ALIVE_SUPPORT == ENABLED && defined(_OS_PORT_NONE_H) && !defined(__linux__) && !defined(__FreeBSD__) && !defined(_WIN32)
 requires socket==\null || \valid(socket);
 requires optlen>=sizeof(int_t) ==> \valid_read(optval) && \initialized(optval);
 requires optlen>=sizeof(int_t) && socket!=\null ==> \initialized(&socket->netContext) && \valid(socket->netContext);
 requires optlen>=sizeof(int_t) ==> \separated(socket,&systemTicks);
 requires optlen>=sizeof(int_t) && socket!=\null && *optval!=0 ==> \initialized(&systemTicks);
 terminates \true; exits \false;
 behavior short_null:
  assumes optlen<sizeof(int_t) && socket==\null;
  assigns \result \from indirect:optlen;
  ensures \result==SOCKET_ERROR;
 behavior short_live:
  assumes optlen<sizeof(int_t) && socket!=\null;
  assigns socket->errnoCode \from indirect:socket,indirect:optlen;
  assigns \result \from indirect:optlen;
  ensures \result==SOCKET_ERROR;
  ensures socket->errnoCode==EFAULT;
  ensures \initialized(&socket->errnoCode);
  ensures \initialized{Pre}(&socket->keepAliveEnabled) ==> socket->keepAliveEnabled==\old(socket->keepAliveEnabled);
  ensures \initialized{Pre}(&socket->keepAliveProbeCount) ==> socket->keepAliveProbeCount==\old(socket->keepAliveProbeCount);
  ensures \initialized{Pre}(&socket->keepAliveTimestamp) ==> socket->keepAliveTimestamp==\old(socket->keepAliveTimestamp);
 behavior fits_null:
  assumes optlen>=sizeof(int_t) && socket==\null;
  assigns \result \from indirect:optlen;
  ensures \result==SOCKET_SUCCESS;
 behavior disabled:
  assumes optlen>=sizeof(int_t) && socket!=\null && *optval==0;
  assigns socket->keepAliveEnabled \from indirect:socket,indirect:optlen,indirect:optval,indirect:*optval;
  assigns \result \from indirect:optlen;
  ensures \result==SOCKET_SUCCESS;
  ensures socket->keepAliveEnabled==FALSE;
  ensures \initialized(&socket->keepAliveEnabled);
  ensures \initialized{Pre}(&socket->errnoCode) ==> socket->errnoCode==\old(socket->errnoCode);
  ensures \initialized{Pre}(&socket->keepAliveProbeCount) ==> socket->keepAliveProbeCount==\old(socket->keepAliveProbeCount);
  ensures \initialized{Pre}(&socket->keepAliveTimestamp) ==> socket->keepAliveTimestamp==\old(socket->keepAliveTimestamp);
 behavior enabled:
  assumes optlen>=sizeof(int_t) && socket!=\null && *optval!=0;
  assigns socket->keepAliveEnabled \from indirect:socket,indirect:optlen,indirect:optval,indirect:*optval;
  assigns socket->keepAliveProbeCount \from indirect:socket,indirect:optlen,indirect:optval,indirect:*optval;
  assigns socket->keepAliveTimestamp \from systemTicks,indirect:socket,indirect:optlen,indirect:optval,indirect:*optval;
  assigns \result \from indirect:optlen;
  ensures \result==SOCKET_SUCCESS;
  ensures socket->keepAliveEnabled==TRUE;
  ensures socket->keepAliveProbeCount==0;
  ensures \initialized(&socket->keepAliveEnabled) && \initialized(&socket->keepAliveProbeCount) && \initialized(&socket->keepAliveTimestamp);
  ensures \initialized{Pre}(&socket->errnoCode) ==> socket->errnoCode==\old(socket->errnoCode);
 complete behaviors; disjoint behaviors;
#else
 assigns \everything;
#endif
*/
int_t socketSetSoKeepAliveOption(Socket *socket, const int_t *optval,
   socklen_t optlen);

/*@
#if UDP_SUPPORT == ENABLED && defined(_OS_PORT_NONE_H)
   //Original no-RTOS object, initialized-field and separation domain retained.
   requires \valid(socket);
   requires \valid_read(optval);
   requires \initialized(optval);
   requires \separated(socket,optval);
   requires \initialized(&socket->options) && \initialized(&socket->netContext);
   requires \valid(socket->netContext);
   terminates \true;
   exits \false;
   behavior fits:
      assumes optlen>=sizeof(int_t);
      assigns socket->options \from socket->options,indirect:socket,indirect:optlen,indirect:optval,indirect:*optval;
      assigns \result \from indirect:optlen;
      ensures \result==SOCKET_SUCCESS;
      ensures socket->options==(\old(*optval)!=0 ? (\old(socket->options) | SOCKET_OPTION_UDP_NO_CHECKSUM) : (\old(socket->options) & (uint_t)~SOCKET_OPTION_UDP_NO_CHECKSUM));
      ensures \initialized(&socket->options);
      ensures \initialized{Pre}(&socket->errnoCode) ==> socket->errnoCode==\old(socket->errnoCode);
   behavior short_buffer:
      assumes optlen<sizeof(int_t);
      assigns socket->errnoCode \from indirect:socket,indirect:optlen;
      assigns \result \from indirect:optlen;
      ensures \result==SOCKET_ERROR;
      ensures socket->errnoCode==EFAULT;
      ensures \initialized(&socket->errnoCode);
      ensures socket->options==\old(socket->options);
   complete behaviors;
   disjoint behaviors;
#else
   assigns \everything;
#endif
*/
int_t socketSetSoNoCheckOption(Socket *socket, const int_t *optval,
   socklen_t optlen);

/*@
#if defined(_OS_PORT_NONE_H)
 requires \valid(socket);
 requires \initialized(&socket->netContext) && \valid(socket->netContext);
 requires optlen>=0 ==> \initialized(&socket->netContext->numInterfaces);
 requires optlen>=0 && socket->netContext->numInterfaces>0 ==>
  \initialized(&socket->netContext->interfaces) && \valid_read(socket->netContext->interfaces+(0..socket->netContext->numInterfaces-1));
 requires optlen==0 && socket->netContext->numInterfaces>0 ==> optval!=\null && \object_pointer(optval);
 requires optlen>0 && socket->netContext->numInterfaces>0 ==>
  valid_read_nstring(optval,optlen) && (\initialized(optval+(0..optlen-1)) || (valid_read_string(optval) && \initialized(optval+(0..strlen(optval)))));
 requires optlen>0 ==> \forall integer j; 0<=j<socket->netContext->numInterfaces ==>
  valid_read_nstring(&socket->netContext->interfaces[j].name[0],optlen) &&
  (\initialized(socket->netContext->interfaces[j].name+(0..optlen-1)) ||
   (valid_read_string(&socket->netContext->interfaces[j].name[0]) && \initialized(socket->netContext->interfaces[j].name+(0..strlen(&socket->netContext->interfaces[j].name[0])))));
 terminates \true; exits \false;
 behavior unbind:
  assumes optlen<0;
  assigns socket->interface \from indirect:socket,indirect:optlen;
  assigns \result \from indirect:optlen;
  ensures \result==SOCKET_SUCCESS;
  ensures socket->interface==\null;
  ensures \initialized(&socket->interface);
  ensures \initialized{Pre}(&socket->errnoCode) ==> socket->errnoCode==\old(socket->errnoCode);
 behavior found:
  assumes optlen>=0;
  assumes \exists integer j; 0<=j<socket->netContext->numInterfaces && strncmp(&socket->netContext->interfaces[j].name[0],optval,optlen)==0;
  assigns socket->interface \from socket->netContext->interfaces,indirect:socket,indirect:socket->netContext,indirect:socket->netContext->numInterfaces,indirect:optlen,indirect:optval,indirect:optval[0..optlen-1],indirect:socket->netContext->interfaces[0..socket->netContext->numInterfaces-1].name[0..optlen-1];
  assigns \result \from indirect:socket,indirect:socket->netContext,indirect:socket->netContext->numInterfaces,indirect:socket->netContext->interfaces,indirect:optlen,indirect:optval,indirect:optval[0..optlen-1],indirect:socket->netContext->interfaces[0..socket->netContext->numInterfaces-1].name[0..optlen-1];
  ensures \result==SOCKET_SUCCESS;
  ensures \initialized(&socket->interface);
  ensures \exists integer j; 0<=j<\old(socket->netContext->numInterfaces) && socket->interface==\old(socket->netContext->interfaces)+j && strncmp{Pre}(&(\old(socket->netContext->interfaces)+j)->name[0],optval,optlen)==0 && (\forall integer k; 0<=k<j ==> strncmp{Pre}(&(\old(socket->netContext->interfaces)+k)->name[0],optval,optlen)!=0);
  ensures \initialized{Pre}(&socket->errnoCode) ==> socket->errnoCode==\old(socket->errnoCode);
 behavior empty_table:
  assumes optlen>=0 && socket->netContext->numInterfaces==0;
  assigns socket->errnoCode \from indirect:socket,indirect:socket->netContext,indirect:socket->netContext->numInterfaces,indirect:optlen;
  assigns \result \from indirect:socket,indirect:socket->netContext,indirect:socket->netContext->numInterfaces,indirect:optlen;
  ensures \result==SOCKET_ERROR;
  ensures socket->errnoCode==EINVAL;
  ensures \initialized(&socket->errnoCode);
  ensures \initialized{Pre}(&socket->interface) ==> socket->interface==\old(socket->interface);
 behavior missing:
  assumes optlen>=0 && socket->netContext->numInterfaces>0;
  assumes \forall integer j; 0<=j<socket->netContext->numInterfaces ==> strncmp(&socket->netContext->interfaces[j].name[0],optval,optlen)!=0;
  assigns socket->errnoCode \from indirect:socket,indirect:socket->netContext,indirect:socket->netContext->numInterfaces,indirect:socket->netContext->interfaces,indirect:optlen,indirect:optval,indirect:optval[0..optlen-1],indirect:socket->netContext->interfaces[0..socket->netContext->numInterfaces-1].name[0..optlen-1];
  assigns \result \from indirect:socket,indirect:socket->netContext,indirect:socket->netContext->numInterfaces,indirect:socket->netContext->interfaces,indirect:optlen,indirect:optval,indirect:optval[0..optlen-1],indirect:socket->netContext->interfaces[0..socket->netContext->numInterfaces-1].name[0..optlen-1];
  ensures \result==SOCKET_ERROR;
  ensures socket->errnoCode==EINVAL;
  ensures \initialized(&socket->errnoCode);
  ensures \initialized{Pre}(&socket->interface) ==> socket->interface==\old(socket->interface);
 complete behaviors; disjoint behaviors;
#else
 assigns \everything;
#endif
*/
int_t socketSetSoBindToDeviceOption(Socket *socket, const char_t *optval,
   socklen_t optlen);

/*@
#if IPV4_SUPPORT == ENABLED && defined(_OS_PORT_NONE_H)
   //Original no-RTOS object, initialized-field and separation domain retained.
   requires \valid(socket);
   requires \valid_read(optval);
   requires \initialized(optval);
   requires \separated(socket,optval);
   terminates \true;
   exits \false;
   behavior fits:
      assumes optlen>=sizeof(int_t);
      assigns socket->tos \from *optval,indirect:socket,indirect:optlen,indirect:optval;
      assigns \result \from indirect:optlen;
      ensures \result==SOCKET_SUCCESS;
      ensures socket->tos==(uint8_t)\old(*optval);
      ensures \initialized(&socket->tos);
      ensures \initialized{Pre}(&socket->errnoCode) ==> socket->errnoCode==\old(socket->errnoCode);
   behavior short_buffer:
      assumes optlen<sizeof(int_t);
      assigns socket->errnoCode \from indirect:socket,indirect:optlen;
      assigns \result \from indirect:optlen;
      ensures \result==SOCKET_ERROR;
      ensures socket->errnoCode==EFAULT;
      ensures \initialized(&socket->errnoCode);
      ensures \initialized{Pre}(&socket->tos) ==> socket->tos==\old(socket->tos);
   complete behaviors;
   disjoint behaviors;
#else
   assigns \everything;
#endif
*/
int_t socketSetIpTosOption(Socket *socket, const int_t *optval,
   socklen_t optlen);

/*@
#if IPV4_SUPPORT == ENABLED && defined(_OS_PORT_NONE_H)
   //Original no-RTOS object, initialized-field and separation domain retained.
   requires \valid(socket);
   requires \valid_read(optval);
   requires \initialized(optval);
   requires \separated(socket,optval);
   terminates \true;
   exits \false;
   behavior fits:
      assumes optlen>=sizeof(int_t);
      assigns socket->ttl \from *optval,indirect:socket,indirect:optlen,indirect:optval;
      assigns \result \from indirect:optlen;
      ensures \result==SOCKET_SUCCESS;
      ensures socket->ttl==(uint8_t)\old(*optval);
      ensures \initialized(&socket->ttl);
      ensures \initialized{Pre}(&socket->errnoCode) ==> socket->errnoCode==\old(socket->errnoCode);
   behavior short_buffer:
      assumes optlen<sizeof(int_t);
      assigns socket->errnoCode \from indirect:socket,indirect:optlen;
      assigns \result \from indirect:optlen;
      ensures \result==SOCKET_ERROR;
      ensures socket->errnoCode==EFAULT;
      ensures \initialized(&socket->errnoCode);
      ensures \initialized{Pre}(&socket->ttl) ==> socket->ttl==\old(socket->ttl);
   complete behaviors;
   disjoint behaviors;
#else
   assigns \everything;
#endif
*/
int_t socketSetIpTtlOption(Socket *socket, const int_t *optval,
   socklen_t optlen);

/*@
#if IPV4_SUPPORT == ENABLED
   //Length-check stub: success performs no interface selection or other write.
   //Only a non-NULL socket on the error path must be writable; optval is unused.
   requires optlen>=sizeof(IN_ADDR) || socket==\null || \valid(socket);
   terminates \true;
   exits \false;
   behavior fits:
      assumes optlen>=sizeof(IN_ADDR);
      assigns \result \from indirect:optlen;
      ensures \result==SOCKET_SUCCESS;
      ensures \valid_read{Pre}(socket) && \initialized{Pre}(&socket->errnoCode) ==> socket->errnoCode==\old(socket->errnoCode);
   behavior short_null:
      assumes optlen<sizeof(IN_ADDR) && socket==\null;
      assigns \result \from indirect:optlen;
      ensures \result==SOCKET_ERROR;
   behavior short_socket:
      assumes optlen<sizeof(IN_ADDR) && socket!=\null;
      assigns socket->errnoCode \from indirect:socket,indirect:optlen;
      assigns \result \from indirect:optlen;
      ensures \result==SOCKET_ERROR;
      ensures socket->errnoCode==EFAULT;
      ensures \initialized(&socket->errnoCode);
   complete behaviors;
   disjoint behaviors;
#else
   assigns \everything;
#endif
*/
int_t socketSetIpMulticastIfOption(Socket *socket,
   const struct in_addr *optval, socklen_t optlen);

/*@
#if IPV4_SUPPORT == ENABLED && defined(_OS_PORT_NONE_H)
   //Original no-RTOS object, initialized-field and separation domain retained.
   requires \valid(socket);
   requires \valid_read(optval);
   requires \initialized(optval);
   requires \separated(socket,optval);
   terminates \true;
   exits \false;
   behavior fits:
      assumes optlen>=sizeof(int_t);
      assigns socket->multicastTtl \from *optval,indirect:socket,indirect:optlen,indirect:optval;
      assigns \result \from indirect:optlen;
      ensures \result==SOCKET_SUCCESS;
      ensures socket->multicastTtl==(uint8_t)\old(*optval);
      ensures \initialized(&socket->multicastTtl);
      ensures \initialized{Pre}(&socket->errnoCode) ==> socket->errnoCode==\old(socket->errnoCode);
   behavior short_buffer:
      assumes optlen<sizeof(int_t);
      assigns socket->errnoCode \from indirect:socket,indirect:optlen;
      assigns \result \from indirect:optlen;
      ensures \result==SOCKET_ERROR;
      ensures socket->errnoCode==EFAULT;
      ensures \initialized(&socket->errnoCode);
      ensures \initialized{Pre}(&socket->multicastTtl) ==> socket->multicastTtl==\old(socket->multicastTtl);
   complete behaviors;
   disjoint behaviors;
#else
   assigns \everything;
#endif
*/
int_t socketSetIpMulticastTtlOption(Socket *socket, const int_t *optval,
   socklen_t optlen);

/*@
#if IPV4_SUPPORT == ENABLED && defined(_OS_PORT_NONE_H)
   //Original no-RTOS object, initialized-field and separation domain retained.
   requires \valid(socket);
   requires \valid_read(optval);
   requires \initialized(optval);
   requires \separated(socket,optval);
   requires \initialized(&socket->options) && \initialized(&socket->netContext);
   requires \valid(socket->netContext);
   terminates \true;
   exits \false;
   behavior fits:
      assumes optlen>=sizeof(int_t);
      assigns socket->options \from socket->options,indirect:socket,indirect:optlen,indirect:optval,indirect:*optval;
      assigns \result \from indirect:optlen;
      ensures \result==SOCKET_SUCCESS;
      ensures socket->options==(\old(*optval)!=0 ? (\old(socket->options) | SOCKET_OPTION_IPV4_MULTICAST_LOOP) : (\old(socket->options) & (uint_t)~SOCKET_OPTION_IPV4_MULTICAST_LOOP));
      ensures \initialized(&socket->options);
      ensures \initialized{Pre}(&socket->errnoCode) ==> socket->errnoCode==\old(socket->errnoCode);
   behavior short_buffer:
      assumes optlen<sizeof(int_t);
      assigns socket->errnoCode \from indirect:socket,indirect:optlen;
      assigns \result \from indirect:optlen;
      ensures \result==SOCKET_ERROR;
      ensures socket->errnoCode==EFAULT;
      ensures \initialized(&socket->errnoCode);
      ensures socket->options==\old(socket->options);
   complete behaviors;
   disjoint behaviors;
#else
   assigns \everything;
#endif
*/
int_t socketSetIpMulticastLoopOption(Socket *socket, const int_t *optval,
   socklen_t optlen);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
int_t socketSetIpAddMembershipOption(Socket *socket,
   const struct ip_mreq *optval, socklen_t optlen);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
int_t socketSetIpDropMembershipOption(Socket *socket,
   const struct ip_mreq *optval, socklen_t optlen);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
int_t socketSetIpBlockSourceOption(Socket *socket,
   const struct ip_mreq_source *optval, socklen_t optlen);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
int_t socketSetIpUnblockSourceOption(Socket *socket,
   const struct ip_mreq_source *optval, socklen_t optlen);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
int_t socketSetIpAddSourceMembershipOption(Socket *socket,
   const struct ip_mreq_source *optval, socklen_t optlen);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
int_t socketSetIpDropSourceMembershipOption(Socket *socket,
   const struct ip_mreq_source *optval, socklen_t optlen);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
int_t socketSetMcastJoinGroupOption(Socket *socket,
   const struct group_req *optval, socklen_t optlen);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
int_t socketSetMcastLeaveGroupOption(Socket *socket,
   const struct group_req *optval, socklen_t optlen);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
int_t socketSetMcastBlockSourceOption(Socket *socket,
   const struct group_source_req *optval, socklen_t optlen);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
int_t socketSetMcastUnblockSourceOption(Socket *socket,
   const struct group_source_req *optval, socklen_t optlen);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
int_t socketSetMcastJoinSourceGroupOption(Socket *socket,
   const struct group_source_req *optval, socklen_t optlen);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
int_t socketSetMcastLeaveSourceGroupOption(Socket *socket,
   const struct group_source_req *optval, socklen_t optlen);

/*@
#if IPV4_SUPPORT == ENABLED && defined(_OS_PORT_NONE_H)
   //Original no-RTOS object, initialized-field and separation domain retained.
   requires \valid(socket);
   requires \valid_read(optval);
   requires \initialized(optval);
   requires \separated(socket,optval);
   requires \initialized(&socket->options) && \initialized(&socket->netContext);
   requires \valid(socket->netContext);
   terminates \true;
   exits \false;
   behavior fits:
      assumes optlen>=sizeof(int_t);
      assigns socket->options \from socket->options,indirect:socket,indirect:optlen,indirect:optval,indirect:*optval;
      assigns \result \from indirect:optlen;
      ensures \result==SOCKET_SUCCESS;
      ensures socket->options==(\old(*optval)!=0 ? (\old(socket->options) | SOCKET_OPTION_IPV4_DONT_FRAG) : (\old(socket->options) & (uint_t)~SOCKET_OPTION_IPV4_DONT_FRAG));
      ensures \initialized(&socket->options);
      ensures \initialized{Pre}(&socket->errnoCode) ==> socket->errnoCode==\old(socket->errnoCode);
   behavior short_buffer:
      assumes optlen<sizeof(int_t);
      assigns socket->errnoCode \from indirect:socket,indirect:optlen;
      assigns \result \from indirect:optlen;
      ensures \result==SOCKET_ERROR;
      ensures socket->errnoCode==EFAULT;
      ensures \initialized(&socket->errnoCode);
      ensures socket->options==\old(socket->options);
   complete behaviors;
   disjoint behaviors;
#else
   assigns \everything;
#endif
*/
int_t socketSetIpDontFragOption(Socket *socket, const int_t *optval,
   socklen_t optlen);

/*@
#if IPV4_SUPPORT == ENABLED && defined(_OS_PORT_NONE_H)
   //Original no-RTOS object, initialized-field and separation domain retained.
   requires \valid(socket);
   requires \valid_read(optval);
   requires \initialized(optval);
   requires \separated(socket,optval);
   requires \initialized(&socket->options) && \initialized(&socket->netContext);
   requires \valid(socket->netContext);
   terminates \true;
   exits \false;
   behavior fits:
      assumes optlen>=sizeof(int_t);
      assigns socket->options \from socket->options,indirect:socket,indirect:optlen,indirect:optval,indirect:*optval;
      assigns \result \from indirect:optlen;
      ensures \result==SOCKET_SUCCESS;
      ensures socket->options==(\old(*optval)!=0 ? (\old(socket->options) | SOCKET_OPTION_IPV4_PKT_INFO) : (\old(socket->options) & (uint_t)~SOCKET_OPTION_IPV4_PKT_INFO));
      ensures \initialized(&socket->options);
      ensures \initialized{Pre}(&socket->errnoCode) ==> socket->errnoCode==\old(socket->errnoCode);
   behavior short_buffer:
      assumes optlen<sizeof(int_t);
      assigns socket->errnoCode \from indirect:socket,indirect:optlen;
      assigns \result \from indirect:optlen;
      ensures \result==SOCKET_ERROR;
      ensures socket->errnoCode==EFAULT;
      ensures \initialized(&socket->errnoCode);
      ensures socket->options==\old(socket->options);
   complete behaviors;
   disjoint behaviors;
#else
   assigns \everything;
#endif
*/
int_t socketSetIpPktInfoOption(Socket *socket, const int_t *optval,
   socklen_t optlen);

/*@
#if IPV4_SUPPORT == ENABLED && defined(_OS_PORT_NONE_H)
   //Original no-RTOS object, initialized-field and separation domain retained.
   requires \valid(socket);
   requires \valid_read(optval);
   requires \initialized(optval);
   requires \separated(socket,optval);
   requires \initialized(&socket->options) && \initialized(&socket->netContext);
   requires \valid(socket->netContext);
   terminates \true;
   exits \false;
   behavior fits:
      assumes optlen>=sizeof(int_t);
      assigns socket->options \from socket->options,indirect:socket,indirect:optlen,indirect:optval,indirect:*optval;
      assigns \result \from indirect:optlen;
      ensures \result==SOCKET_SUCCESS;
      ensures socket->options==(\old(*optval)!=0 ? (\old(socket->options) | SOCKET_OPTION_IPV4_RECV_TOS) : (\old(socket->options) & (uint_t)~SOCKET_OPTION_IPV4_RECV_TOS));
      ensures \initialized(&socket->options);
      ensures \initialized{Pre}(&socket->errnoCode) ==> socket->errnoCode==\old(socket->errnoCode);
   behavior short_buffer:
      assumes optlen<sizeof(int_t);
      assigns socket->errnoCode \from indirect:socket,indirect:optlen;
      assigns \result \from indirect:optlen;
      ensures \result==SOCKET_ERROR;
      ensures socket->errnoCode==EFAULT;
      ensures \initialized(&socket->errnoCode);
      ensures socket->options==\old(socket->options);
   complete behaviors;
   disjoint behaviors;
#else
   assigns \everything;
#endif
*/
int_t socketSetIpRecvTosOption(Socket *socket, const int_t *optval,
   socklen_t optlen);

/*@
#if IPV4_SUPPORT == ENABLED && defined(_OS_PORT_NONE_H)
   //Original no-RTOS object, initialized-field and separation domain retained.
   requires \valid(socket);
   requires \valid_read(optval);
   requires \initialized(optval);
   requires \separated(socket,optval);
   requires \initialized(&socket->options) && \initialized(&socket->netContext);
   requires \valid(socket->netContext);
   terminates \true;
   exits \false;
   behavior fits:
      assumes optlen>=sizeof(int_t);
      assigns socket->options \from socket->options,indirect:socket,indirect:optlen,indirect:optval,indirect:*optval;
      assigns \result \from indirect:optlen;
      ensures \result==SOCKET_SUCCESS;
      ensures socket->options==(\old(*optval)!=0 ? (\old(socket->options) | SOCKET_OPTION_IPV4_RECV_TTL) : (\old(socket->options) & (uint_t)~SOCKET_OPTION_IPV4_RECV_TTL));
      ensures \initialized(&socket->options);
      ensures \initialized{Pre}(&socket->errnoCode) ==> socket->errnoCode==\old(socket->errnoCode);
   behavior short_buffer:
      assumes optlen<sizeof(int_t);
      assigns socket->errnoCode \from indirect:socket,indirect:optlen;
      assigns \result \from indirect:optlen;
      ensures \result==SOCKET_ERROR;
      ensures socket->errnoCode==EFAULT;
      ensures \initialized(&socket->errnoCode);
      ensures socket->options==\old(socket->options);
   complete behaviors;
   disjoint behaviors;
#else
   assigns \everything;
#endif
*/
int_t socketSetIpRecvTtlOption(Socket *socket, const int_t *optval,
   socklen_t optlen);

/*@
#if IPV6_SUPPORT == ENABLED && defined(_OS_PORT_NONE_H)
   //Original no-RTOS object, initialized-field and separation domain retained.
   requires \valid(socket);
   requires \valid_read(optval);
   requires \initialized(optval);
   requires \separated(socket,optval);
   terminates \true;
   exits \false;
   behavior fits:
      assumes optlen>=sizeof(int_t);
      assigns socket->tos \from *optval,indirect:socket,indirect:optlen,indirect:optval;
      assigns \result \from indirect:optlen;
      ensures \result==SOCKET_SUCCESS;
      ensures socket->tos==(uint8_t)\old(*optval);
      ensures \initialized(&socket->tos);
      ensures \initialized{Pre}(&socket->errnoCode) ==> socket->errnoCode==\old(socket->errnoCode);
   behavior short_buffer:
      assumes optlen<sizeof(int_t);
      assigns socket->errnoCode \from indirect:socket,indirect:optlen;
      assigns \result \from indirect:optlen;
      ensures \result==SOCKET_ERROR;
      ensures socket->errnoCode==EFAULT;
      ensures \initialized(&socket->errnoCode);
      ensures \initialized{Pre}(&socket->tos) ==> socket->tos==\old(socket->tos);
   complete behaviors;
   disjoint behaviors;
#else
   assigns \everything;
#endif
*/
int_t socketSetIpv6TrafficClassOption(Socket *socket, const int_t *optval,
   socklen_t optlen);

/*@
#if IPV6_SUPPORT == ENABLED && defined(_OS_PORT_NONE_H)
   //Original no-RTOS object, initialized-field and separation domain retained.
   requires \valid(socket);
   requires \valid_read(optval);
   requires \initialized(optval);
   requires \separated(socket,optval);
   terminates \true;
   exits \false;
   behavior fits:
      assumes optlen>=sizeof(int_t);
      assigns socket->ttl \from *optval,indirect:socket,indirect:optlen,indirect:optval;
      assigns \result \from indirect:optlen;
      ensures \result==SOCKET_SUCCESS;
      ensures socket->ttl==(uint8_t)\old(*optval);
      ensures \initialized(&socket->ttl);
      ensures \initialized{Pre}(&socket->errnoCode) ==> socket->errnoCode==\old(socket->errnoCode);
   behavior short_buffer:
      assumes optlen<sizeof(int_t);
      assigns socket->errnoCode \from indirect:socket,indirect:optlen;
      assigns \result \from indirect:optlen;
      ensures \result==SOCKET_ERROR;
      ensures socket->errnoCode==EFAULT;
      ensures \initialized(&socket->errnoCode);
      ensures \initialized{Pre}(&socket->ttl) ==> socket->ttl==\old(socket->ttl);
   complete behaviors;
   disjoint behaviors;
#else
   assigns \everything;
#endif
*/
int_t socketSetIpv6UnicastHopsOption(Socket *socket, const int_t *optval,
   socklen_t optlen);

/*@
#if IPV6_SUPPORT == ENABLED
   //Length-check stub: success performs no interface selection or other write.
   //Only a non-NULL socket on the error path must be writable; optval is unused.
   requires optlen>=sizeof(IN_ADDR) || socket==\null || \valid(socket);
   terminates \true;
   exits \false;
   behavior fits:
      assumes optlen>=sizeof(IN_ADDR);
      assigns \result \from indirect:optlen;
      ensures \result==SOCKET_SUCCESS;
      ensures \valid_read{Pre}(socket) && \initialized{Pre}(&socket->errnoCode) ==> socket->errnoCode==\old(socket->errnoCode);
   behavior short_null:
      assumes optlen<sizeof(IN_ADDR) && socket==\null;
      assigns \result \from indirect:optlen;
      ensures \result==SOCKET_ERROR;
   behavior short_socket:
      assumes optlen<sizeof(IN_ADDR) && socket!=\null;
      assigns socket->errnoCode \from indirect:socket,indirect:optlen;
      assigns \result \from indirect:optlen;
      ensures \result==SOCKET_ERROR;
      ensures socket->errnoCode==EFAULT;
      ensures \initialized(&socket->errnoCode);
   complete behaviors;
   disjoint behaviors;
#else
   assigns \everything;
#endif
*/
int_t socketSetIpv6MulticastIfOption(Socket *socket,
   const struct in_addr *optval, socklen_t optlen);

/*@
#if IPV6_SUPPORT == ENABLED && defined(_OS_PORT_NONE_H)
   //Original no-RTOS object, initialized-field and separation domain retained.
   requires \valid(socket);
   requires \valid_read(optval);
   requires \initialized(optval);
   requires \separated(socket,optval);
   terminates \true;
   exits \false;
   behavior fits:
      assumes optlen>=sizeof(int_t);
      assigns socket->multicastTtl \from *optval,indirect:socket,indirect:optlen,indirect:optval;
      assigns \result \from indirect:optlen;
      ensures \result==SOCKET_SUCCESS;
      ensures socket->multicastTtl==(uint8_t)\old(*optval);
      ensures \initialized(&socket->multicastTtl);
      ensures \initialized{Pre}(&socket->errnoCode) ==> socket->errnoCode==\old(socket->errnoCode);
   behavior short_buffer:
      assumes optlen<sizeof(int_t);
      assigns socket->errnoCode \from indirect:socket,indirect:optlen;
      assigns \result \from indirect:optlen;
      ensures \result==SOCKET_ERROR;
      ensures socket->errnoCode==EFAULT;
      ensures \initialized(&socket->errnoCode);
      ensures \initialized{Pre}(&socket->multicastTtl) ==> socket->multicastTtl==\old(socket->multicastTtl);
   complete behaviors;
   disjoint behaviors;
#else
   assigns \everything;
#endif
*/
int_t socketSetIpv6MulticastHopsOption(Socket *socket, const int_t *optval,
   socklen_t optlen);

/*@
#if IPV6_SUPPORT == ENABLED && defined(_OS_PORT_NONE_H)
   //Original no-RTOS object, initialized-field and separation domain retained.
   requires \valid(socket);
   requires \valid_read(optval);
   requires \initialized(optval);
   requires \separated(socket,optval);
   requires \initialized(&socket->options) && \initialized(&socket->netContext);
   requires \valid(socket->netContext);
   terminates \true;
   exits \false;
   behavior fits:
      assumes optlen>=sizeof(int_t);
      assigns socket->options \from socket->options,indirect:socket,indirect:optlen,indirect:optval,indirect:*optval;
      assigns \result \from indirect:optlen;
      ensures \result==SOCKET_SUCCESS;
      ensures socket->options==(\old(*optval)!=0 ? (\old(socket->options) | SOCKET_OPTION_IPV6_MULTICAST_LOOP) : (\old(socket->options) & (uint_t)~SOCKET_OPTION_IPV6_MULTICAST_LOOP));
      ensures \initialized(&socket->options);
      ensures \initialized{Pre}(&socket->errnoCode) ==> socket->errnoCode==\old(socket->errnoCode);
   behavior short_buffer:
      assumes optlen<sizeof(int_t);
      assigns socket->errnoCode \from indirect:socket,indirect:optlen;
      assigns \result \from indirect:optlen;
      ensures \result==SOCKET_ERROR;
      ensures socket->errnoCode==EFAULT;
      ensures \initialized(&socket->errnoCode);
      ensures socket->options==\old(socket->options);
   complete behaviors;
   disjoint behaviors;
#else
   assigns \everything;
#endif
*/
int_t socketSetIpv6MulticastLoopOption(Socket *socket, const int_t *optval,
   socklen_t optlen);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
int_t socketSetIpv6AddMembershipOption(Socket *socket,
   const struct ipv6_mreq *optval, socklen_t optlen);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
int_t socketSetIpv6DropMembershipOption(Socket *socket,
   const struct ipv6_mreq *optval, socklen_t optlen);

/*@
#if IPV6_SUPPORT == ENABLED && defined(_OS_PORT_NONE_H)
   //Original no-RTOS object, initialized-field and separation domain retained.
   requires \valid(socket);
   requires \valid_read(optval);
   requires \initialized(optval);
   requires \separated(socket,optval);
   requires \initialized(&socket->options) && \initialized(&socket->netContext);
   requires \valid(socket->netContext);
   terminates \true;
   exits \false;
   behavior fits:
      assumes optlen>=sizeof(int_t);
      assigns socket->options \from socket->options,indirect:socket,indirect:optlen,indirect:optval,indirect:*optval;
      assigns \result \from indirect:optlen;
      ensures \result==SOCKET_SUCCESS;
      ensures socket->options==(\old(*optval)!=0 ? (\old(socket->options) | SOCKET_OPTION_IPV6_ONLY) : (\old(socket->options) & (uint_t)~SOCKET_OPTION_IPV6_ONLY));
      ensures \initialized(&socket->options);
      ensures \initialized{Pre}(&socket->errnoCode) ==> socket->errnoCode==\old(socket->errnoCode);
   behavior short_buffer:
      assumes optlen<sizeof(int_t);
      assigns socket->errnoCode \from indirect:socket,indirect:optlen;
      assigns \result \from indirect:optlen;
      ensures \result==SOCKET_ERROR;
      ensures socket->errnoCode==EFAULT;
      ensures \initialized(&socket->errnoCode);
      ensures socket->options==\old(socket->options);
   complete behaviors;
   disjoint behaviors;
#else
   assigns \everything;
#endif
*/
int_t socketSetIpv6OnlyOption(Socket *socket, const int_t *optval,
   socklen_t optlen);

/*@
#if IPV6_SUPPORT == ENABLED && defined(_OS_PORT_NONE_H)
   //Original no-RTOS object, initialized-field and separation domain retained.
   requires \valid(socket);
   requires \valid_read(optval);
   requires \initialized(optval);
   requires \separated(socket,optval);
   requires \initialized(&socket->options);
   terminates \true;
   exits \false;
   behavior fits:
      assumes optlen>=sizeof(int_t);
      assigns socket->options \from socket->options,indirect:socket,indirect:optlen,indirect:optval,indirect:*optval;
      assigns \result \from indirect:optlen;
      ensures \result==SOCKET_SUCCESS;
      ensures socket->options==(\old(*optval)!=0 ? (\old(socket->options) | SOCKET_OPTION_IPV6_DONT_FRAG) : (\old(socket->options) & (uint_t)~SOCKET_OPTION_IPV6_DONT_FRAG));
      ensures \initialized(&socket->options);
      ensures \initialized{Pre}(&socket->errnoCode) ==> socket->errnoCode==\old(socket->errnoCode);
   behavior short_buffer:
      assumes optlen<sizeof(int_t);
      assigns socket->errnoCode \from indirect:socket,indirect:optlen;
      assigns \result \from indirect:optlen;
      ensures \result==SOCKET_ERROR;
      ensures socket->errnoCode==EFAULT;
      ensures \initialized(&socket->errnoCode);
      ensures socket->options==\old(socket->options);
   complete behaviors;
   disjoint behaviors;
#else
   assigns \everything;
#endif
*/
int_t socketSetIpv6DontFragOption(Socket *socket, const int_t *optval,
   socklen_t optlen);

/*@
#if IPV6_SUPPORT == ENABLED && defined(_OS_PORT_NONE_H)
   //Original no-RTOS object, initialized-field and separation domain retained.
   requires \valid(socket);
   requires \valid_read(optval);
   requires \initialized(optval);
   requires \separated(socket,optval);
   requires \initialized(&socket->options) && \initialized(&socket->netContext);
   requires \valid(socket->netContext);
   terminates \true;
   exits \false;
   behavior fits:
      assumes optlen>=sizeof(int_t);
      assigns socket->options \from socket->options,indirect:socket,indirect:optlen,indirect:optval,indirect:*optval;
      assigns \result \from indirect:optlen;
      ensures \result==SOCKET_SUCCESS;
      ensures socket->options==(\old(*optval)!=0 ? (\old(socket->options) | SOCKET_OPTION_IPV6_PKT_INFO) : (\old(socket->options) & (uint_t)~SOCKET_OPTION_IPV6_PKT_INFO));
      ensures \initialized(&socket->options);
      ensures \initialized{Pre}(&socket->errnoCode) ==> socket->errnoCode==\old(socket->errnoCode);
   behavior short_buffer:
      assumes optlen<sizeof(int_t);
      assigns socket->errnoCode \from indirect:socket,indirect:optlen;
      assigns \result \from indirect:optlen;
      ensures \result==SOCKET_ERROR;
      ensures socket->errnoCode==EFAULT;
      ensures \initialized(&socket->errnoCode);
      ensures socket->options==\old(socket->options);
   complete behaviors;
   disjoint behaviors;
#else
   assigns \everything;
#endif
*/
int_t socketSetIpv6PktInfoOption(Socket *socket, const int_t *optval,
   socklen_t optlen);

/*@
#if IPV6_SUPPORT == ENABLED && defined(_OS_PORT_NONE_H)
   //Original no-RTOS object, initialized-field and separation domain retained.
   requires \valid(socket);
   requires \valid_read(optval);
   requires \initialized(optval);
   requires \separated(socket,optval);
   requires \initialized(&socket->options) && \initialized(&socket->netContext);
   requires \valid(socket->netContext);
   terminates \true;
   exits \false;
   behavior fits:
      assumes optlen>=sizeof(int_t);
      assigns socket->options \from socket->options,indirect:socket,indirect:optlen,indirect:optval,indirect:*optval;
      assigns \result \from indirect:optlen;
      ensures \result==SOCKET_SUCCESS;
      ensures socket->options==(\old(*optval)!=0 ? (\old(socket->options) | SOCKET_OPTION_IPV6_RECV_TRAFFIC_CLASS) : (\old(socket->options) & (uint_t)~SOCKET_OPTION_IPV6_RECV_TRAFFIC_CLASS));
      ensures \initialized(&socket->options);
      ensures \initialized{Pre}(&socket->errnoCode) ==> socket->errnoCode==\old(socket->errnoCode);
   behavior short_buffer:
      assumes optlen<sizeof(int_t);
      assigns socket->errnoCode \from indirect:socket,indirect:optlen;
      assigns \result \from indirect:optlen;
      ensures \result==SOCKET_ERROR;
      ensures socket->errnoCode==EFAULT;
      ensures \initialized(&socket->errnoCode);
      ensures socket->options==\old(socket->options);
   complete behaviors;
   disjoint behaviors;
#else
   assigns \everything;
#endif
*/
int_t socketSetIpv6RecvTrafficClassOption(Socket *socket, const int_t *optval,
   socklen_t optlen);

/*@
#if IPV6_SUPPORT == ENABLED && defined(_OS_PORT_NONE_H)
   //Original no-RTOS object, initialized-field and separation domain retained.
   requires \valid(socket);
   requires \valid_read(optval);
   requires \initialized(optval);
   requires \separated(socket,optval);
   requires \initialized(&socket->options) && \initialized(&socket->netContext);
   requires \valid(socket->netContext);
   terminates \true;
   exits \false;
   behavior fits:
      assumes optlen>=sizeof(int_t);
      assigns socket->options \from socket->options,indirect:socket,indirect:optlen,indirect:optval,indirect:*optval;
      assigns \result \from indirect:optlen;
      ensures \result==SOCKET_SUCCESS;
      ensures socket->options==(\old(*optval)!=0 ? (\old(socket->options) | SOCKET_OPTION_IPV6_RECV_HOP_LIMIT) : (\old(socket->options) & (uint_t)~SOCKET_OPTION_IPV6_RECV_HOP_LIMIT));
      ensures \initialized(&socket->options);
      ensures \initialized{Pre}(&socket->errnoCode) ==> socket->errnoCode==\old(socket->errnoCode);
   behavior short_buffer:
      assumes optlen<sizeof(int_t);
      assigns socket->errnoCode \from indirect:socket,indirect:optlen;
      assigns \result \from indirect:optlen;
      ensures \result==SOCKET_ERROR;
      ensures socket->errnoCode==EFAULT;
      ensures \initialized(&socket->errnoCode);
      ensures socket->options==\old(socket->options);
   complete behaviors;
   disjoint behaviors;
#else
   assigns \everything;
#endif
*/
int_t socketSetIpv6RecvHopLimitOption(Socket *socket, const int_t *optval,
   socklen_t optlen);

/*@
#if TCP_SUPPORT == ENABLED && defined(_OS_PORT_NONE_H)
   //Original no-RTOS object, initialized-field and separation domain retained.
   requires \valid(socket);
   requires \valid_read(optval);
   requires \initialized(optval);
   requires \separated(socket,optval);
   requires \initialized(&socket->options) && \initialized(&socket->netContext);
   requires \valid(socket->netContext);
   terminates \true;
   exits \false;
   behavior fits:
      assumes optlen>=sizeof(int_t);
      assigns socket->options \from socket->options,indirect:socket,indirect:optlen,indirect:optval,indirect:*optval;
      assigns \result \from indirect:optlen;
      ensures \result==SOCKET_SUCCESS;
      ensures socket->options==(\old(*optval)!=0 ? (\old(socket->options) | SOCKET_OPTION_TCP_NO_DELAY) : (\old(socket->options) & (uint_t)~SOCKET_OPTION_TCP_NO_DELAY));
      ensures \initialized(&socket->options);
      ensures \initialized{Pre}(&socket->errnoCode) ==> socket->errnoCode==\old(socket->errnoCode);
   behavior short_buffer:
      assumes optlen<sizeof(int_t);
      assigns socket->errnoCode \from indirect:socket,indirect:optlen;
      assigns \result \from indirect:optlen;
      ensures \result==SOCKET_ERROR;
      ensures socket->errnoCode==EFAULT;
      ensures \initialized(&socket->errnoCode);
      ensures socket->options==\old(socket->options);
   complete behaviors;
   disjoint behaviors;
#else
   assigns \everything;
#endif
*/
int_t socketSetTcpNoDelayOption(Socket *socket, const int_t *optval,
   socklen_t optlen);

/*@
#if TCP_SUPPORT == ENABLED && defined(_OS_PORT_NONE_H)
   //Original object, context, initialized-field and separation domain retained.
   requires \valid(socket);
   requires \valid_read(optval);
   requires \initialized(optval);
   requires \separated(socket,optval);
   requires \initialized(&socket->netContext);
   requires \valid(socket->netContext);
   terminates \true;
   exits \false;
   behavior fits:
      assumes optlen>=sizeof(int_t);
      assigns socket->mss \from *optval,indirect:socket,indirect:optlen,indirect:optval,indirect:*optval;
      assigns \result \from indirect:optlen;
      ensures \result==SOCKET_SUCCESS;
      ensures socket->mss==(uint16_t)((size_t)\old(*optval)<TCP_MIN_MSS ? TCP_MIN_MSS : ((size_t)\old(*optval)>TCP_MAX_MSS ? TCP_MAX_MSS : (size_t)\old(*optval)));
      ensures \initialized(&socket->mss);
      ensures \initialized{Pre}(&socket->errnoCode) ==> socket->errnoCode==\old(socket->errnoCode);
   behavior short_buffer:
      assumes optlen<sizeof(int_t);
      assigns socket->errnoCode \from indirect:socket,indirect:optlen;
      assigns \result \from indirect:optlen;
      ensures \result==SOCKET_ERROR;
      ensures socket->errnoCode==EFAULT;
      ensures \initialized(&socket->errnoCode);
      ensures \initialized{Pre}(&socket->mss) ==> socket->mss==\old(socket->mss);
   complete behaviors;
   disjoint behaviors;
#else
   assigns \everything;
#endif
*/
int_t socketSetTcpMaxSegOption(Socket *socket, const int_t *optval,
   socklen_t optlen);

/*@
#if TCP_SUPPORT == ENABLED && TCP_KEEP_ALIVE_SUPPORT == ENABLED && defined(_OS_PORT_NONE_H)
   //Original object, initialized input and separation domain retained.
   requires \valid(socket);
   requires \valid_read(optval);
   requires \initialized(optval);
   requires \separated(socket,optval);
   terminates \true;
   exits \false;
   behavior fits:
      assumes optlen>=sizeof(int_t) && 0<=*optval && *optval<=INT32_MAX/1000;
      assigns socket->keepAliveIdle \from *optval,indirect:*optval,indirect:socket,indirect:optlen,indirect:optval;
      assigns \result \from indirect:optlen,indirect:optval,indirect:*optval;
      ensures \result==SOCKET_SUCCESS;
      ensures socket->keepAliveIdle==\old(*optval)*1000;
      ensures \initialized(&socket->keepAliveIdle);
      ensures \initialized{Pre}(&socket->errnoCode) ==> socket->errnoCode==\old(socket->errnoCode);
   behavior invalid_value:
      assumes optlen>=sizeof(int_t) && (*optval<0 || *optval>INT32_MAX/1000);
      assigns socket->errnoCode \from indirect:socket,indirect:optlen,indirect:optval,indirect:*optval;
      assigns \result \from indirect:optlen,indirect:optval,indirect:*optval;
      ensures \result==SOCKET_ERROR;
      ensures socket->errnoCode==EINVAL;
      ensures \initialized(&socket->errnoCode);
      ensures \initialized{Pre}(&socket->keepAliveIdle) ==> socket->keepAliveIdle==\old(socket->keepAliveIdle);
   behavior short_buffer:
      assumes optlen<sizeof(int_t);
      assigns socket->errnoCode \from indirect:socket,indirect:optlen;
      assigns \result \from indirect:optlen;
      ensures \result==SOCKET_ERROR;
      ensures socket->errnoCode==EFAULT;
      ensures \initialized(&socket->errnoCode);
      ensures \initialized{Pre}(&socket->keepAliveIdle) ==> socket->keepAliveIdle==\old(socket->keepAliveIdle);
   complete behaviors;
   disjoint behaviors;
#else
   assigns \everything;
#endif
*/
int_t socketSetTcpKeepIdleOption(Socket *socket, const int_t *optval,
   socklen_t optlen);

/*@
#if TCP_SUPPORT == ENABLED && TCP_KEEP_ALIVE_SUPPORT == ENABLED && defined(_OS_PORT_NONE_H)
   //Original object, initialized input and separation domain retained.
   requires \valid(socket);
   requires \valid_read(optval);
   requires \initialized(optval);
   requires \separated(socket,optval);
   terminates \true;
   exits \false;
   behavior fits:
      assumes optlen>=sizeof(int_t) && 0<=*optval && *optval<=INT32_MAX/1000;
      assigns socket->keepAliveInterval \from *optval,indirect:*optval,indirect:socket,indirect:optlen,indirect:optval;
      assigns \result \from indirect:optlen,indirect:optval,indirect:*optval;
      ensures \result==SOCKET_SUCCESS;
      ensures socket->keepAliveInterval==\old(*optval)*1000;
      ensures \initialized(&socket->keepAliveInterval);
      ensures \initialized{Pre}(&socket->errnoCode) ==> socket->errnoCode==\old(socket->errnoCode);
   behavior invalid_value:
      assumes optlen>=sizeof(int_t) && (*optval<0 || *optval>INT32_MAX/1000);
      assigns socket->errnoCode \from indirect:socket,indirect:optlen,indirect:optval,indirect:*optval;
      assigns \result \from indirect:optlen,indirect:optval,indirect:*optval;
      ensures \result==SOCKET_ERROR;
      ensures socket->errnoCode==EINVAL;
      ensures \initialized(&socket->errnoCode);
      ensures \initialized{Pre}(&socket->keepAliveInterval) ==> socket->keepAliveInterval==\old(socket->keepAliveInterval);
   behavior short_buffer:
      assumes optlen<sizeof(int_t);
      assigns socket->errnoCode \from indirect:socket,indirect:optlen;
      assigns \result \from indirect:optlen;
      ensures \result==SOCKET_ERROR;
      ensures socket->errnoCode==EFAULT;
      ensures \initialized(&socket->errnoCode);
      ensures \initialized{Pre}(&socket->keepAliveInterval) ==> socket->keepAliveInterval==\old(socket->keepAliveInterval);
   complete behaviors;
   disjoint behaviors;
#else
   assigns \everything;
#endif
*/
int_t socketSetTcpKeepIntvlOption(Socket *socket, const int_t *optval,
   socklen_t optlen);

/*@
#if TCP_SUPPORT == ENABLED && TCP_KEEP_ALIVE_SUPPORT == ENABLED && defined(_OS_PORT_NONE_H)
   //Original object, initialized input and separation domain retained.
   requires \valid(socket);
   requires \valid_read(optval);
   requires \initialized(optval);
   requires \separated(socket,optval);
   terminates \true;
   exits \false;
   behavior fits:
      assumes optlen>=sizeof(int_t);
      assigns socket->keepAliveMaxProbes \from *optval,indirect:socket,indirect:optlen,indirect:optval;
      assigns \result \from indirect:optlen;
      ensures \result==SOCKET_SUCCESS;
      ensures socket->keepAliveMaxProbes==(uint_t)\old(*optval);
      ensures \initialized(&socket->keepAliveMaxProbes);
      ensures \initialized{Pre}(&socket->errnoCode) ==> socket->errnoCode==\old(socket->errnoCode);
   behavior short_buffer:
      assumes optlen<sizeof(int_t);
      assigns socket->errnoCode \from indirect:socket,indirect:optlen;
      assigns \result \from indirect:optlen;
      ensures \result==SOCKET_ERROR;
      ensures socket->errnoCode==EFAULT;
      ensures \initialized(&socket->errnoCode);
      ensures \initialized{Pre}(&socket->keepAliveMaxProbes) ==> socket->keepAliveMaxProbes==\old(socket->keepAliveMaxProbes);
   complete behaviors;
   disjoint behaviors;
#else
   assigns \everything;
#endif
*/
int_t socketSetTcpKeepCntOption(Socket *socket, const int_t *optval,
   socklen_t optlen);

/*@
   //Retain the existing valid-object, initialized-input and separation domain.
   //The proof profile checks the default empty BSD_SOCKET_SET_ERRNO hook.
   requires \valid(socket);
   requires \valid(optval) && \valid(optlen);
   requires \initialized(optlen);
   requires \separated(socket,optval,optlen);
   requires \initialized(&socket->options);
   terminates \true;
   exits \false;
   behavior fits:
      assumes *optlen >= sizeof(int_t);
      assigns *optval \from indirect:socket,indirect:socket->options,indirect:optlen,indirect:*optlen,indirect:optval;
      assigns *optlen \from indirect:optlen,indirect:*optlen;
      assigns \result \from indirect:optlen,indirect:*optlen;
      ensures \result==SOCKET_SUCCESS;
      ensures *optval==((\old(socket->options)&SOCKET_OPTION_REUSE_ADDR)!=0 ? TRUE : FALSE);
      ensures *optlen==sizeof(int_t);
      ensures \initialized(optval);
      ensures \initialized(optlen);
      ensures \initialized{Pre}(&socket->errnoCode) ==> socket->errnoCode==\old(socket->errnoCode);
   behavior short_buffer:
      assumes *optlen < sizeof(int_t);
      assigns socket->errnoCode \from indirect:socket,indirect:optlen,indirect:*optlen;
      assigns \result \from indirect:optlen,indirect:*optlen;
      ensures \result==SOCKET_ERROR;
      ensures socket->errnoCode==EFAULT;
      ensures *optlen==\old(*optlen);
      ensures \initialized{Pre}(optval) ==> *optval==\old(*optval);
      ensures \initialized(&socket->errnoCode);
   complete behaviors;
   disjoint behaviors;
*/
int_t socketGetSoReuseAddrOption(Socket *socket, int_t *optval,
   socklen_t *optlen);

/*@
   //Retain the existing valid-object, initialized-input and separation domain.
   //The proof profile checks the default empty BSD_SOCKET_SET_ERRNO hook.
   requires \valid(socket);
   requires \valid(optval) && \valid(optlen);
   requires \initialized(optlen);
   requires \separated(socket,optval,optlen);
   requires \initialized(&socket->type);
   terminates \true;
   exits \false;
   behavior fits:
      assumes *optlen >= sizeof(int_t);
      assigns *optval \from indirect:socket,indirect:socket->type,indirect:optlen,indirect:*optlen,indirect:optval;
      assigns *optlen \from indirect:optlen,indirect:*optlen;
      assigns \result \from indirect:optlen,indirect:*optlen;
      ensures \result==SOCKET_SUCCESS;
      ensures *optval==(\old(socket->type)==SOCKET_TYPE_STREAM ? SOCK_STREAM : (\old(socket->type)==SOCKET_TYPE_DGRAM ? SOCK_DGRAM : SOCK_RAW));
      ensures *optlen==sizeof(int_t);
      ensures \initialized(optval);
      ensures \initialized(optlen);
      ensures \initialized{Pre}(&socket->errnoCode) ==> socket->errnoCode==\old(socket->errnoCode);
   behavior short_buffer:
      assumes *optlen < sizeof(int_t);
      assigns socket->errnoCode \from indirect:socket,indirect:optlen,indirect:*optlen;
      assigns \result \from indirect:optlen,indirect:*optlen;
      ensures \result==SOCKET_ERROR;
      ensures socket->errnoCode==EFAULT;
      ensures *optlen==\old(*optlen);
      ensures \initialized{Pre}(optval) ==> *optval==\old(*optval);
      ensures \initialized(&socket->errnoCode);
   complete behaviors;
   disjoint behaviors;
*/
int_t socketGetSoTypeOption(Socket *socket, int_t *optval,
   socklen_t *optlen);

/*@
   //Original valid/separated-object and initialized-field domain retained.
   //Proof profile verifies the actual errno helper with the default empty hook.
   requires \valid(socket);
   requires \valid(optval) && \valid(optlen);
   requires \initialized(optlen);
   requires \separated(socket,optval,optlen);
   requires \initialized(&socket->errnoCode);
   terminates \true;
   exits \false;
   behavior fits:
      assumes *optlen>=sizeof(int_t);
      assigns *optval \from socket->errnoCode,indirect:socket,indirect:optlen,indirect:*optlen,indirect:optval;
      assigns *optlen \from indirect:optlen,indirect:*optlen;
      assigns socket->errnoCode \from indirect:socket,indirect:optlen,indirect:*optlen;
      assigns \result \from indirect:optlen,indirect:*optlen;
      ensures \result==SOCKET_SUCCESS;
      ensures *optval==\old(socket->errnoCode);
      ensures *optlen==sizeof(int_t);
      ensures socket->errnoCode==0;
      ensures \initialized(optval);
      ensures \initialized(optlen);
      ensures \initialized(&socket->errnoCode);
   behavior short_buffer:
      assumes *optlen<sizeof(int_t);
      assigns socket->errnoCode \from indirect:socket,indirect:optlen,indirect:*optlen;
      assigns \result \from indirect:optlen,indirect:*optlen;
      ensures \result==SOCKET_ERROR;
      ensures socket->errnoCode==EFAULT;
      ensures *optlen==\old(*optlen);
      ensures \initialized{Pre}(optval) ==> *optval==\old(*optval);
      ensures \initialized(&socket->errnoCode);
   complete behaviors;
   disjoint behaviors;
*/
int_t socketGetSoErrorOption(Socket *socket, int_t *optval,
   socklen_t *optlen);

/*@
   //Retain the existing valid-object, initialized-input and separation domain.
   //The proof profile checks the default empty BSD_SOCKET_SET_ERRNO hook.
   requires \valid(socket);
   requires \valid(optval) && \valid(optlen);
   requires \initialized(optlen);
   requires \separated(socket,optval,optlen);
   requires \initialized(&socket->options);
   terminates \true;
   exits \false;
   behavior fits:
      assumes *optlen >= sizeof(int_t);
      assigns *optval \from indirect:socket,indirect:socket->options,indirect:optlen,indirect:*optlen,indirect:optval;
      assigns *optlen \from indirect:optlen,indirect:*optlen;
      assigns \result \from indirect:optlen,indirect:*optlen;
      ensures \result==SOCKET_SUCCESS;
      ensures *optval==((\old(socket->options)&SOCKET_OPTION_BROADCAST)!=0 ? TRUE : FALSE);
      ensures *optlen==sizeof(int_t);
      ensures \initialized(optval);
      ensures \initialized(optlen);
      ensures \initialized{Pre}(&socket->errnoCode) ==> socket->errnoCode==\old(socket->errnoCode);
   behavior short_buffer:
      assumes *optlen < sizeof(int_t);
      assigns socket->errnoCode \from indirect:socket,indirect:optlen,indirect:*optlen;
      assigns \result \from indirect:optlen,indirect:*optlen;
      ensures \result==SOCKET_ERROR;
      ensures socket->errnoCode==EFAULT;
      ensures *optlen==\old(*optlen);
      ensures \initialized{Pre}(optval) ==> *optval==\old(*optval);
      ensures \initialized(&socket->errnoCode);
   complete behaviors;
   disjoint behaviors;
*/
int_t socketGetSoBroadcastOption(Socket *socket, int_t *optval,
   socklen_t *optlen);

/*@
   //Original object, initialized-field and separation domain retained.
   //Actual errno helper verified in the default empty-hook profile.
   requires \valid(socket);
   requires \valid(optval) && \valid(optlen);
   requires \initialized(optlen);
   requires \separated(socket,optval,optlen);
   requires \initialized(&socket->timeout);
   terminates \true;
   exits \false;
   behavior fits:
      assumes *optlen>=sizeof(struct timeval);
      assigns optval->tv_sec \from socket->timeout,indirect:socket->timeout,indirect:socket,indirect:optlen,indirect:*optlen,indirect:optval;
      assigns optval->tv_usec \from socket->timeout,indirect:socket->timeout,indirect:socket,indirect:optlen,indirect:*optlen,indirect:optval;
      assigns *optlen \from indirect:optlen,indirect:*optlen;
      assigns \result \from indirect:optlen,indirect:*optlen;
      ensures \result==SOCKET_SUCCESS;
      ensures optval->tv_sec==(\old(socket->timeout)==INFINITE_DELAY ? 0 : (int32_t)(\old(socket->timeout)/1000));
      ensures optval->tv_usec==(\old(socket->timeout)==INFINITE_DELAY ? 0 : (int32_t)((\old(socket->timeout)%1000)*1000));
      ensures *optlen==sizeof(struct timeval);
      ensures \initialized(&optval->tv_sec);
      ensures \initialized(&optval->tv_usec);
      ensures \initialized(optlen);
      ensures \initialized{Pre}(&socket->errnoCode) ==> socket->errnoCode==\old(socket->errnoCode);
   behavior short_buffer:
      assumes *optlen<sizeof(struct timeval);
      assigns socket->errnoCode \from indirect:socket,indirect:optlen,indirect:*optlen;
      assigns \result \from indirect:optlen,indirect:*optlen;
      ensures \result==SOCKET_ERROR;
      ensures socket->errnoCode==EFAULT;
      ensures *optlen==\old(*optlen);
      ensures \initialized{Pre}(&optval->tv_sec) ==> optval->tv_sec==\old(optval->tv_sec);
      ensures \initialized{Pre}(&optval->tv_usec) ==> optval->tv_usec==\old(optval->tv_usec);
      ensures \initialized(&socket->errnoCode);
   complete behaviors;
   disjoint behaviors;
*/
int_t socketGetSoSndTimeoOption(Socket *socket, struct timeval *optval,
   socklen_t *optlen);

/*@
   //Original object, initialized-field and separation domain retained.
   //Actual errno helper verified in the default empty-hook profile.
   requires \valid(socket);
   requires \valid(optval) && \valid(optlen);
   requires \initialized(optlen);
   requires \separated(socket,optval,optlen);
   requires \initialized(&socket->timeout);
   terminates \true;
   exits \false;
   behavior fits:
      assumes *optlen>=sizeof(struct timeval);
      assigns optval->tv_sec \from socket->timeout,indirect:socket->timeout,indirect:socket,indirect:optlen,indirect:*optlen,indirect:optval;
      assigns optval->tv_usec \from socket->timeout,indirect:socket->timeout,indirect:socket,indirect:optlen,indirect:*optlen,indirect:optval;
      assigns *optlen \from indirect:optlen,indirect:*optlen;
      assigns \result \from indirect:optlen,indirect:*optlen;
      ensures \result==SOCKET_SUCCESS;
      ensures optval->tv_sec==(\old(socket->timeout)==INFINITE_DELAY ? 0 : (int32_t)(\old(socket->timeout)/1000));
      ensures optval->tv_usec==(\old(socket->timeout)==INFINITE_DELAY ? 0 : (int32_t)((\old(socket->timeout)%1000)*1000));
      ensures *optlen==sizeof(struct timeval);
      ensures \initialized(&optval->tv_sec);
      ensures \initialized(&optval->tv_usec);
      ensures \initialized(optlen);
      ensures \initialized{Pre}(&socket->errnoCode) ==> socket->errnoCode==\old(socket->errnoCode);
   behavior short_buffer:
      assumes *optlen<sizeof(struct timeval);
      assigns socket->errnoCode \from indirect:socket,indirect:optlen,indirect:*optlen;
      assigns \result \from indirect:optlen,indirect:*optlen;
      ensures \result==SOCKET_ERROR;
      ensures socket->errnoCode==EFAULT;
      ensures *optlen==\old(*optlen);
      ensures \initialized{Pre}(&optval->tv_sec) ==> optval->tv_sec==\old(optval->tv_sec);
      ensures \initialized{Pre}(&optval->tv_usec) ==> optval->tv_usec==\old(optval->tv_usec);
      ensures \initialized(&socket->errnoCode);
   complete behaviors;
   disjoint behaviors;
*/
int_t socketGetSoRcvTimeoOption(Socket *socket, struct timeval *optval,
   socklen_t *optlen);

/*@
#if (TCP_SUPPORT == ENABLED)
   //Retain the existing valid-object, initialized-input and separation domain.
   //The proof profile checks the default empty BSD_SOCKET_SET_ERRNO hook.
   requires \valid(socket);
   requires \valid(optval) && \valid(optlen);
   requires \initialized(optlen);
   requires \separated(socket,optval,optlen);
   requires \initialized(&socket->txBufferSize);
   terminates \true;
   exits \false;
   behavior fits:
      assumes *optlen >= sizeof(int_t);
      assigns *optval \from indirect:socket,socket->txBufferSize,indirect:optlen,indirect:*optlen,indirect:optval;
      assigns *optlen \from indirect:optlen,indirect:*optlen;
      assigns \result \from indirect:optlen,indirect:*optlen;
      ensures \result==SOCKET_SUCCESS;
      ensures *optval==(int_t)(\old(socket->txBufferSize));
      ensures *optlen==sizeof(int_t);
      ensures \initialized(optval);
      ensures \initialized(optlen);
      ensures \initialized{Pre}(&socket->errnoCode) ==> socket->errnoCode==\old(socket->errnoCode);
   behavior short_buffer:
      assumes *optlen < sizeof(int_t);
      assigns socket->errnoCode \from indirect:socket,indirect:optlen,indirect:*optlen;
      assigns \result \from indirect:optlen,indirect:*optlen;
      ensures \result==SOCKET_ERROR;
      ensures socket->errnoCode==EFAULT;
      ensures *optlen==\old(*optlen);
      ensures \initialized{Pre}(optval) ==> *optval==\old(*optval);
      ensures \initialized(&socket->errnoCode);
   complete behaviors;
   disjoint behaviors;
#else
   //IPV4_SUPPORT-disabled fallback is outside this proof profile.
   terminates \false;
   exits \true;
#endif
*/
int_t socketGetSoSndBufOption(Socket *socket, int_t *optval,
   socklen_t *optlen);

/*@
#if (TCP_SUPPORT == ENABLED)
   //Retain the existing valid-object, initialized-input and separation domain.
   //The proof profile checks the default empty BSD_SOCKET_SET_ERRNO hook.
   requires \valid(socket);
   requires \valid(optval) && \valid(optlen);
   requires \initialized(optlen);
   requires \separated(socket,optval,optlen);
   requires \initialized(&socket->rxBufferSize);
   terminates \true;
   exits \false;
   behavior fits:
      assumes *optlen >= sizeof(int_t);
      assigns *optval \from indirect:socket,socket->rxBufferSize,indirect:optlen,indirect:*optlen,indirect:optval;
      assigns *optlen \from indirect:optlen,indirect:*optlen;
      assigns \result \from indirect:optlen,indirect:*optlen;
      ensures \result==SOCKET_SUCCESS;
      ensures *optval==(int_t)(\old(socket->rxBufferSize));
      ensures *optlen==sizeof(int_t);
      ensures \initialized(optval);
      ensures \initialized(optlen);
      ensures \initialized{Pre}(&socket->errnoCode) ==> socket->errnoCode==\old(socket->errnoCode);
   behavior short_buffer:
      assumes *optlen < sizeof(int_t);
      assigns socket->errnoCode \from indirect:socket,indirect:optlen,indirect:*optlen;
      assigns \result \from indirect:optlen,indirect:*optlen;
      ensures \result==SOCKET_ERROR;
      ensures socket->errnoCode==EFAULT;
      ensures *optlen==\old(*optlen);
      ensures \initialized{Pre}(optval) ==> *optval==\old(*optval);
      ensures \initialized(&socket->errnoCode);
   complete behaviors;
   disjoint behaviors;
#else
   //IPV4_SUPPORT-disabled fallback is outside this proof profile.
   terminates \false;
   exits \true;
#endif
*/
int_t socketGetSoRcvBufOption(Socket *socket, int_t *optval,
   socklen_t *optlen);

/*@
#if (TCP_SUPPORT == ENABLED && TCP_KEEP_ALIVE_SUPPORT == ENABLED)
   //Retain the existing valid-object, initialized-input and separation domain.
   //The proof profile checks the default empty BSD_SOCKET_SET_ERRNO hook.
   requires \valid(socket);
   requires \valid(optval) && \valid(optlen);
   requires \initialized(optlen);
   requires \separated(socket,optval,optlen);
   requires \initialized(&socket->keepAliveEnabled);
   terminates \true;
   exits \false;
   behavior fits:
      assumes *optlen >= sizeof(int_t);
      assigns *optval \from indirect:socket,socket->keepAliveEnabled,indirect:optlen,indirect:*optlen,indirect:optval;
      assigns \result \from indirect:optlen,indirect:*optlen;
      ensures \result==SOCKET_SUCCESS;
      ensures *optval==(int_t)(\old(socket->keepAliveEnabled));
      ensures *optlen==\old(*optlen);
      ensures \initialized(optval);
      ensures \initialized(optlen);
      ensures \initialized{Pre}(&socket->errnoCode) ==> socket->errnoCode==\old(socket->errnoCode);
   behavior short_buffer:
      assumes *optlen < sizeof(int_t);
      assigns socket->errnoCode \from indirect:socket,indirect:optlen,indirect:*optlen;
      assigns \result \from indirect:optlen,indirect:*optlen;
      ensures \result==SOCKET_ERROR;
      ensures socket->errnoCode==EFAULT;
      ensures *optlen==\old(*optlen);
      ensures \initialized{Pre}(optval) ==> *optval==\old(*optval);
      ensures \initialized(&socket->errnoCode);
   complete behaviors;
   disjoint behaviors;
#else
   //IPV4_SUPPORT-disabled fallback is outside this proof profile.
   terminates \false;
   exits \true;
#endif
*/
int_t socketGetSoKeepAliveOption(Socket *socket, int_t *optval,
   socklen_t *optlen);

/*@
#if (UDP_SUPPORT == ENABLED)
   //Retain the existing valid-object, initialized-input and separation domain.
   //The proof profile checks the default empty BSD_SOCKET_SET_ERRNO hook.
   requires \valid(socket);
   requires \valid(optval) && \valid(optlen);
   requires \initialized(optlen);
   requires \separated(socket,optval,optlen);
   requires \initialized(&socket->options);
   terminates \true;
   exits \false;
   behavior fits:
      assumes *optlen >= sizeof(int_t);
      assigns *optval \from indirect:socket,indirect:socket->options,indirect:optlen,indirect:*optlen,indirect:optval;
      assigns *optlen \from indirect:optlen,indirect:*optlen;
      assigns \result \from indirect:optlen,indirect:*optlen;
      ensures \result==SOCKET_SUCCESS;
      ensures *optval==((\old(socket->options)&SOCKET_OPTION_UDP_NO_CHECKSUM)!=0 ? TRUE : FALSE);
      ensures *optlen==sizeof(int_t);
      ensures \initialized(optval);
      ensures \initialized(optlen);
      ensures \initialized{Pre}(&socket->errnoCode) ==> socket->errnoCode==\old(socket->errnoCode);
   behavior short_buffer:
      assumes *optlen < sizeof(int_t);
      assigns socket->errnoCode \from indirect:socket,indirect:optlen,indirect:*optlen;
      assigns \result \from indirect:optlen,indirect:*optlen;
      ensures \result==SOCKET_ERROR;
      ensures socket->errnoCode==EFAULT;
      ensures *optlen==\old(*optlen);
      ensures \initialized{Pre}(optval) ==> *optval==\old(*optval);
      ensures \initialized(&socket->errnoCode);
   complete behaviors;
   disjoint behaviors;
#else
   //UDP_SUPPORT-disabled fallback is outside this proof profile.
   terminates \false;
   exits \true;
#endif
*/
int_t socketGetSoNoCheckOption(Socket *socket, int_t *optval,
   socklen_t *optlen);

/*@
#if (IPV4_SUPPORT == ENABLED)
   //Retain the existing valid-object, initialized-input and separation domain.
   //The proof profile checks the default empty BSD_SOCKET_SET_ERRNO hook.
   requires \valid(socket);
   requires \valid(optval) && \valid(optlen);
   requires \initialized(optlen);
   requires \separated(socket,optval,optlen);
   requires \initialized(&socket->tos);
   terminates \true;
   exits \false;
   behavior fits:
      assumes *optlen >= sizeof(int_t);
      assigns *optval \from indirect:socket,socket->tos,indirect:optlen,indirect:*optlen,indirect:optval;
      assigns *optlen \from indirect:optlen,indirect:*optlen;
      assigns \result \from indirect:optlen,indirect:*optlen;
      ensures \result==SOCKET_SUCCESS;
      ensures *optval==\old(socket->tos);
      ensures *optlen==sizeof(int_t);
      ensures \initialized(optval);
      ensures \initialized(optlen);
      ensures \initialized{Pre}(&socket->errnoCode) ==> socket->errnoCode==\old(socket->errnoCode);
   behavior short_buffer:
      assumes *optlen < sizeof(int_t);
      assigns socket->errnoCode \from indirect:socket,indirect:optlen,indirect:*optlen;
      assigns \result \from indirect:optlen,indirect:*optlen;
      ensures \result==SOCKET_ERROR;
      ensures socket->errnoCode==EFAULT;
      ensures *optlen==\old(*optlen);
      ensures \initialized{Pre}(optval) ==> *optval==\old(*optval);
      ensures \initialized(&socket->errnoCode);
   complete behaviors;
   disjoint behaviors;
#else
   //IPV4_SUPPORT-disabled fallback is outside this proof profile.
   terminates \false;
   exits \true;
#endif
*/
int_t socketGetIpTosOption(Socket *socket, int_t *optval,
   socklen_t *optlen);

/*@
#if (IPV4_SUPPORT == ENABLED)
   //Retain the existing valid-object, initialized-input and separation domain.
   //The proof profile checks the default empty BSD_SOCKET_SET_ERRNO hook.
   requires \valid(socket);
   requires \valid(optval) && \valid(optlen);
   requires \initialized(optlen);
   requires \separated(socket,optval,optlen);
   requires \initialized(&socket->ttl);
   terminates \true;
   exits \false;
   behavior fits:
      assumes *optlen >= sizeof(int_t);
      assigns *optval \from indirect:socket,socket->ttl,indirect:optlen,indirect:*optlen,indirect:optval;
      assigns *optlen \from indirect:optlen,indirect:*optlen;
      assigns \result \from indirect:optlen,indirect:*optlen;
      ensures \result==SOCKET_SUCCESS;
      ensures *optval==\old(socket->ttl);
      ensures *optlen==sizeof(int_t);
      ensures \initialized(optval);
      ensures \initialized(optlen);
      ensures \initialized{Pre}(&socket->errnoCode) ==> socket->errnoCode==\old(socket->errnoCode);
   behavior short_buffer:
      assumes *optlen < sizeof(int_t);
      assigns socket->errnoCode \from indirect:socket,indirect:optlen,indirect:*optlen;
      assigns \result \from indirect:optlen,indirect:*optlen;
      ensures \result==SOCKET_ERROR;
      ensures socket->errnoCode==EFAULT;
      ensures *optlen==\old(*optlen);
      ensures \initialized{Pre}(optval) ==> *optval==\old(*optval);
      ensures \initialized(&socket->errnoCode);
   complete behaviors;
   disjoint behaviors;
#else
   //IPV4_SUPPORT-disabled fallback is outside this proof profile.
   terminates \false;
   exits \true;
#endif
*/
int_t socketGetIpTtlOption(Socket *socket, int_t *optval,
   socklen_t *optlen);

/*@
#if (IPV4_SUPPORT == ENABLED)
   //Retain the existing valid-object, initialized-input and separation domain.
   //The proof profile checks the default empty BSD_SOCKET_SET_ERRNO hook.
   requires \valid(socket);
   requires \valid(optval) && \valid(optlen);
   requires \initialized(optlen);
   requires \separated(socket,optval,optlen);
   requires \initialized(&socket->multicastTtl);
   terminates \true;
   exits \false;
   behavior fits:
      assumes *optlen >= sizeof(int_t);
      assigns *optval \from indirect:socket,socket->multicastTtl,indirect:optlen,indirect:*optlen,indirect:optval;
      assigns *optlen \from indirect:optlen,indirect:*optlen;
      assigns \result \from indirect:optlen,indirect:*optlen;
      ensures \result==SOCKET_SUCCESS;
      ensures *optval==\old(socket->multicastTtl);
      ensures *optlen==sizeof(int_t);
      ensures \initialized(optval);
      ensures \initialized(optlen);
      ensures \initialized{Pre}(&socket->errnoCode) ==> socket->errnoCode==\old(socket->errnoCode);
   behavior short_buffer:
      assumes *optlen < sizeof(int_t);
      assigns socket->errnoCode \from indirect:socket,indirect:optlen,indirect:*optlen;
      assigns \result \from indirect:optlen,indirect:*optlen;
      ensures \result==SOCKET_ERROR;
      ensures socket->errnoCode==EFAULT;
      ensures *optlen==\old(*optlen);
      ensures \initialized{Pre}(optval) ==> *optval==\old(*optval);
      ensures \initialized(&socket->errnoCode);
   complete behaviors;
   disjoint behaviors;
#else
   //IPV4_SUPPORT-disabled fallback is outside this proof profile.
   terminates \false;
   exits \true;
#endif
*/
int_t socketGetIpMulticastTtlOption(Socket *socket, int_t *optval,
   socklen_t *optlen);

/*@
#if (IPV4_SUPPORT == ENABLED)
   //Retain the existing valid-object, initialized-input and separation domain.
   //The proof profile checks the default empty BSD_SOCKET_SET_ERRNO hook.
   requires \valid(socket);
   requires \valid(optval) && \valid(optlen);
   requires \initialized(optlen);
   requires \separated(socket,optval,optlen);
   requires \initialized(&socket->options);
   terminates \true;
   exits \false;
   behavior fits:
      assumes *optlen >= sizeof(int_t);
      assigns *optval \from indirect:socket,indirect:socket->options,indirect:optlen,indirect:*optlen,indirect:optval;
      assigns *optlen \from indirect:optlen,indirect:*optlen;
      assigns \result \from indirect:optlen,indirect:*optlen;
      ensures \result==SOCKET_SUCCESS;
      ensures *optval==((\old(socket->options)&SOCKET_OPTION_IPV4_MULTICAST_LOOP)!=0 ? TRUE : FALSE);
      ensures *optlen==sizeof(int_t);
      ensures \initialized(optval);
      ensures \initialized(optlen);
      ensures \initialized{Pre}(&socket->errnoCode) ==> socket->errnoCode==\old(socket->errnoCode);
   behavior short_buffer:
      assumes *optlen < sizeof(int_t);
      assigns socket->errnoCode \from indirect:socket,indirect:optlen,indirect:*optlen;
      assigns \result \from indirect:optlen,indirect:*optlen;
      ensures \result==SOCKET_ERROR;
      ensures socket->errnoCode==EFAULT;
      ensures *optlen==\old(*optlen);
      ensures \initialized{Pre}(optval) ==> *optval==\old(*optval);
      ensures \initialized(&socket->errnoCode);
   complete behaviors;
   disjoint behaviors;
#else
   //IPV4_SUPPORT-disabled fallback is outside this proof profile.
   terminates \false;
   exits \true;
#endif
*/
int_t socketGetIpMulticastLoopOption(Socket *socket, int_t *optval,
   socklen_t *optlen);

/*@
#if (IPV4_SUPPORT == ENABLED)
   //Retain the existing valid-object, initialized-input and separation domain.
   //The proof profile checks the default empty BSD_SOCKET_SET_ERRNO hook.
   requires \valid(socket);
   requires \valid(optval) && \valid(optlen);
   requires \initialized(optlen);
   requires \separated(socket,optval,optlen);
   requires \initialized(&socket->options);
   terminates \true;
   exits \false;
   behavior fits:
      assumes *optlen >= sizeof(int_t);
      assigns *optval \from indirect:socket,indirect:socket->options,indirect:optlen,indirect:*optlen,indirect:optval;
      assigns *optlen \from indirect:optlen,indirect:*optlen;
      assigns \result \from indirect:optlen,indirect:*optlen;
      ensures \result==SOCKET_SUCCESS;
      ensures *optval==((\old(socket->options)&SOCKET_OPTION_IPV4_DONT_FRAG)!=0 ? TRUE : FALSE);
      ensures *optlen==sizeof(int_t);
      ensures \initialized(optval);
      ensures \initialized(optlen);
      ensures \initialized{Pre}(&socket->errnoCode) ==> socket->errnoCode==\old(socket->errnoCode);
   behavior short_buffer:
      assumes *optlen < sizeof(int_t);
      assigns socket->errnoCode \from indirect:socket,indirect:optlen,indirect:*optlen;
      assigns \result \from indirect:optlen,indirect:*optlen;
      ensures \result==SOCKET_ERROR;
      ensures socket->errnoCode==EFAULT;
      ensures *optlen==\old(*optlen);
      ensures \initialized{Pre}(optval) ==> *optval==\old(*optval);
      ensures \initialized(&socket->errnoCode);
   complete behaviors;
   disjoint behaviors;
#else
   //IPV4_SUPPORT-disabled fallback is outside this proof profile.
   terminates \false;
   exits \true;
#endif
*/
int_t socketGetIpDontFragOption(Socket *socket, int_t *optval,
   socklen_t *optlen);

/*@
#if (IPV4_SUPPORT == ENABLED)
   //Retain the existing valid-object, initialized-input and separation domain.
   //The proof profile checks the default empty BSD_SOCKET_SET_ERRNO hook.
   requires \valid(socket);
   requires \valid(optval) && \valid(optlen);
   requires \initialized(optlen);
   requires \separated(socket,optval,optlen);
   requires \initialized(&socket->options);
   terminates \true;
   exits \false;
   behavior fits:
      assumes *optlen >= sizeof(int_t);
      assigns *optval \from indirect:socket,indirect:socket->options,indirect:optlen,indirect:*optlen,indirect:optval;
      assigns *optlen \from indirect:optlen,indirect:*optlen;
      assigns \result \from indirect:optlen,indirect:*optlen;
      ensures \result==SOCKET_SUCCESS;
      ensures *optval==((\old(socket->options)&SOCKET_OPTION_IPV4_PKT_INFO)!=0 ? TRUE : FALSE);
      ensures *optlen==sizeof(int_t);
      ensures \initialized(optval);
      ensures \initialized(optlen);
      ensures \initialized{Pre}(&socket->errnoCode) ==> socket->errnoCode==\old(socket->errnoCode);
   behavior short_buffer:
      assumes *optlen < sizeof(int_t);
      assigns socket->errnoCode \from indirect:socket,indirect:optlen,indirect:*optlen;
      assigns \result \from indirect:optlen,indirect:*optlen;
      ensures \result==SOCKET_ERROR;
      ensures socket->errnoCode==EFAULT;
      ensures *optlen==\old(*optlen);
      ensures \initialized{Pre}(optval) ==> *optval==\old(*optval);
      ensures \initialized(&socket->errnoCode);
   complete behaviors;
   disjoint behaviors;
#else
   //IPv4-disabled fallback is outside this proof profile.
   terminates \false;
   exits \true;
#endif
*/
int_t socketGetIpPktInfoOption(Socket *socket, int_t *optval,
   socklen_t *optlen);

/*@
#if (IPV4_SUPPORT == ENABLED)
   //Retain the existing valid-object, initialized-input and separation domain.
   //The proof profile checks the default empty BSD_SOCKET_SET_ERRNO hook.
   requires \valid(socket);
   requires \valid(optval) && \valid(optlen);
   requires \initialized(optlen);
   requires \separated(socket,optval,optlen);
   requires \initialized(&socket->options);
   terminates \true;
   exits \false;
   behavior fits:
      assumes *optlen >= sizeof(int_t);
      assigns *optval \from indirect:socket,indirect:socket->options,indirect:optlen,indirect:*optlen,indirect:optval;
      assigns *optlen \from indirect:optlen,indirect:*optlen;
      assigns \result \from indirect:optlen,indirect:*optlen;
      ensures \result==SOCKET_SUCCESS;
      ensures *optval==((\old(socket->options)&SOCKET_OPTION_IPV4_RECV_TOS)!=0 ? TRUE : FALSE);
      ensures *optlen==sizeof(int_t);
      ensures \initialized(optval);
      ensures \initialized(optlen);
      ensures \initialized{Pre}(&socket->errnoCode) ==> socket->errnoCode==\old(socket->errnoCode);
   behavior short_buffer:
      assumes *optlen < sizeof(int_t);
      assigns socket->errnoCode \from indirect:socket,indirect:optlen,indirect:*optlen;
      assigns \result \from indirect:optlen,indirect:*optlen;
      ensures \result==SOCKET_ERROR;
      ensures socket->errnoCode==EFAULT;
      ensures *optlen==\old(*optlen);
      ensures \initialized{Pre}(optval) ==> *optval==\old(*optval);
      ensures \initialized(&socket->errnoCode);
   complete behaviors;
   disjoint behaviors;
#else
   //IPv4-disabled fallback is outside this proof profile.
   terminates \false;
   exits \true;
#endif
*/
int_t socketGetIpRecvTosOption(Socket *socket, int_t *optval,
   socklen_t *optlen);

/*@
#if (IPV4_SUPPORT == ENABLED)
   //Retain the existing valid-object, initialized-input and separation domain.
   //The proof profile checks the default empty BSD_SOCKET_SET_ERRNO hook.
   requires \valid(socket);
   requires \valid(optval) && \valid(optlen);
   requires \initialized(optlen);
   requires \separated(socket,optval,optlen);
   requires \initialized(&socket->options);
   terminates \true;
   exits \false;
   behavior fits:
      assumes *optlen >= sizeof(int_t);
      assigns *optval \from indirect:socket,indirect:socket->options,indirect:optlen,indirect:*optlen,indirect:optval;
      assigns *optlen \from indirect:optlen,indirect:*optlen;
      assigns \result \from indirect:optlen,indirect:*optlen;
      ensures \result==SOCKET_SUCCESS;
      ensures *optval==((\old(socket->options)&SOCKET_OPTION_IPV4_RECV_TTL)!=0 ? TRUE : FALSE);
      ensures *optlen==sizeof(int_t);
      ensures \initialized(optval);
      ensures \initialized(optlen);
      ensures \initialized{Pre}(&socket->errnoCode) ==> socket->errnoCode==\old(socket->errnoCode);
   behavior short_buffer:
      assumes *optlen < sizeof(int_t);
      assigns socket->errnoCode \from indirect:socket,indirect:optlen,indirect:*optlen;
      assigns \result \from indirect:optlen,indirect:*optlen;
      ensures \result==SOCKET_ERROR;
      ensures socket->errnoCode==EFAULT;
      ensures *optlen==\old(*optlen);
      ensures \initialized{Pre}(optval) ==> *optval==\old(*optval);
      ensures \initialized(&socket->errnoCode);
   complete behaviors;
   disjoint behaviors;
#else
   //IPv4-disabled fallback is outside this proof profile.
   terminates \false;
   exits \true;
#endif
*/
int_t socketGetIpRecvTtlOption(Socket *socket, int_t *optval,
   socklen_t *optlen);

/*@
#if (IPV6_SUPPORT == ENABLED)
   //Retain the existing valid-object, initialized-input and separation domain.
   //The proof profile checks the default empty BSD_SOCKET_SET_ERRNO hook.
   requires \valid(socket);
   requires \valid(optval) && \valid(optlen);
   requires \initialized(optlen);
   requires \separated(socket,optval,optlen);
   requires \initialized(&socket->tos);
   terminates \true;
   exits \false;
   behavior fits:
      assumes *optlen >= sizeof(int_t);
      assigns *optval \from indirect:socket,socket->tos,indirect:optlen,indirect:*optlen,indirect:optval;
      assigns *optlen \from indirect:optlen,indirect:*optlen;
      assigns \result \from indirect:optlen,indirect:*optlen;
      ensures \result==SOCKET_SUCCESS;
      ensures *optval==\old(socket->tos);
      ensures *optlen==sizeof(int_t);
      ensures \initialized(optval);
      ensures \initialized(optlen);
      ensures \initialized{Pre}(&socket->errnoCode) ==> socket->errnoCode==\old(socket->errnoCode);
   behavior short_buffer:
      assumes *optlen < sizeof(int_t);
      assigns socket->errnoCode \from indirect:socket,indirect:optlen,indirect:*optlen;
      assigns \result \from indirect:optlen,indirect:*optlen;
      ensures \result==SOCKET_ERROR;
      ensures socket->errnoCode==EFAULT;
      ensures *optlen==\old(*optlen);
      ensures \initialized{Pre}(optval) ==> *optval==\old(*optval);
      ensures \initialized(&socket->errnoCode);
   complete behaviors;
   disjoint behaviors;
#else
   //IPV6_SUPPORT-disabled fallback is outside this proof profile.
   terminates \false;
   exits \true;
#endif
*/
int_t socketGetIpv6TrafficClassOption(Socket *socket, int_t *optval,
   socklen_t *optlen);

/*@
#if (IPV6_SUPPORT == ENABLED)
   //Retain the existing valid-object, initialized-input and separation domain.
   //The proof profile checks the default empty BSD_SOCKET_SET_ERRNO hook.
   requires \valid(socket);
   requires \valid(optval) && \valid(optlen);
   requires \initialized(optlen);
   requires \separated(socket,optval,optlen);
   requires \initialized(&socket->ttl);
   terminates \true;
   exits \false;
   behavior fits:
      assumes *optlen >= sizeof(int_t);
      assigns *optval \from indirect:socket,socket->ttl,indirect:optlen,indirect:*optlen,indirect:optval;
      assigns *optlen \from indirect:optlen,indirect:*optlen;
      assigns \result \from indirect:optlen,indirect:*optlen;
      ensures \result==SOCKET_SUCCESS;
      ensures *optval==\old(socket->ttl);
      ensures *optlen==sizeof(int_t);
      ensures \initialized(optval);
      ensures \initialized(optlen);
      ensures \initialized{Pre}(&socket->errnoCode) ==> socket->errnoCode==\old(socket->errnoCode);
   behavior short_buffer:
      assumes *optlen < sizeof(int_t);
      assigns socket->errnoCode \from indirect:socket,indirect:optlen,indirect:*optlen;
      assigns \result \from indirect:optlen,indirect:*optlen;
      ensures \result==SOCKET_ERROR;
      ensures socket->errnoCode==EFAULT;
      ensures *optlen==\old(*optlen);
      ensures \initialized{Pre}(optval) ==> *optval==\old(*optval);
      ensures \initialized(&socket->errnoCode);
   complete behaviors;
   disjoint behaviors;
#else
   //IPV6_SUPPORT-disabled fallback is outside this proof profile.
   terminates \false;
   exits \true;
#endif
*/
int_t socketGetIpv6UnicastHopsOption(Socket *socket, int_t *optval,
   socklen_t *optlen);

/*@
#if (IPV6_SUPPORT == ENABLED)
   //Retain the existing valid-object, initialized-input and separation domain.
   //The proof profile checks the default empty BSD_SOCKET_SET_ERRNO hook.
   requires \valid(socket);
   requires \valid(optval) && \valid(optlen);
   requires \initialized(optlen);
   requires \separated(socket,optval,optlen);
   requires \initialized(&socket->multicastTtl);
   terminates \true;
   exits \false;
   behavior fits:
      assumes *optlen >= sizeof(int_t);
      assigns *optval \from indirect:socket,socket->multicastTtl,indirect:optlen,indirect:*optlen,indirect:optval;
      assigns *optlen \from indirect:optlen,indirect:*optlen;
      assigns \result \from indirect:optlen,indirect:*optlen;
      ensures \result==SOCKET_SUCCESS;
      ensures *optval==\old(socket->multicastTtl);
      ensures *optlen==sizeof(int_t);
      ensures \initialized(optval);
      ensures \initialized(optlen);
      ensures \initialized{Pre}(&socket->errnoCode) ==> socket->errnoCode==\old(socket->errnoCode);
   behavior short_buffer:
      assumes *optlen < sizeof(int_t);
      assigns socket->errnoCode \from indirect:socket,indirect:optlen,indirect:*optlen;
      assigns \result \from indirect:optlen,indirect:*optlen;
      ensures \result==SOCKET_ERROR;
      ensures socket->errnoCode==EFAULT;
      ensures *optlen==\old(*optlen);
      ensures \initialized{Pre}(optval) ==> *optval==\old(*optval);
      ensures \initialized(&socket->errnoCode);
   complete behaviors;
   disjoint behaviors;
#else
   //IPV6_SUPPORT-disabled fallback is outside this proof profile.
   terminates \false;
   exits \true;
#endif
*/
int_t socketGetIpv6MulticastHopsOption(Socket *socket, int_t *optval,
   socklen_t *optlen);

/*@
#if (IPV6_SUPPORT == ENABLED)
   //Retain the existing valid-object, initialized-input and separation domain.
   //The proof profile checks the default empty BSD_SOCKET_SET_ERRNO hook.
   requires \valid(socket);
   requires \valid(optval) && \valid(optlen);
   requires \initialized(optlen);
   requires \separated(socket,optval,optlen);
   requires \initialized(&socket->options);
   terminates \true;
   exits \false;
   behavior fits:
      assumes *optlen >= sizeof(int_t);
      assigns *optval \from indirect:socket,indirect:socket->options,indirect:optlen,indirect:*optlen,indirect:optval;
      assigns *optlen \from indirect:optlen,indirect:*optlen;
      assigns \result \from indirect:optlen,indirect:*optlen;
      ensures \result==SOCKET_SUCCESS;
      ensures *optval==((\old(socket->options)&SOCKET_OPTION_IPV6_MULTICAST_LOOP)!=0 ? TRUE : FALSE);
      ensures *optlen==sizeof(int_t);
      ensures \initialized(optval);
      ensures \initialized(optlen);
      ensures \initialized{Pre}(&socket->errnoCode) ==> socket->errnoCode==\old(socket->errnoCode);
   behavior short_buffer:
      assumes *optlen < sizeof(int_t);
      assigns socket->errnoCode \from indirect:socket,indirect:optlen,indirect:*optlen;
      assigns \result \from indirect:optlen,indirect:*optlen;
      ensures \result==SOCKET_ERROR;
      ensures socket->errnoCode==EFAULT;
      ensures *optlen==\old(*optlen);
      ensures \initialized{Pre}(optval) ==> *optval==\old(*optval);
      ensures \initialized(&socket->errnoCode);
   complete behaviors;
   disjoint behaviors;
#else
   //IPv6-disabled fallback is outside this proof profile.
   terminates \false;
   exits \true;
#endif
*/
int_t socketGetIpv6MulticastLoopOption(Socket *socket, int_t *optval,
   socklen_t *optlen);

/*@
#if (IPV6_SUPPORT == ENABLED)
   //Retain the existing valid-object, initialized-input and separation domain.
   //The proof profile checks the default empty BSD_SOCKET_SET_ERRNO hook.
   requires \valid(socket);
   requires \valid(optval) && \valid(optlen);
   requires \initialized(optlen);
   requires \separated(socket,optval,optlen);
   requires \initialized(&socket->options);
   terminates \true;
   exits \false;
   behavior fits:
      assumes *optlen >= sizeof(int_t);
      assigns *optval \from indirect:socket,indirect:socket->options,indirect:optlen,indirect:*optlen,indirect:optval;
      assigns *optlen \from indirect:optlen,indirect:*optlen;
      assigns \result \from indirect:optlen,indirect:*optlen;
      ensures \result==SOCKET_SUCCESS;
      ensures *optval==((\old(socket->options)&SOCKET_OPTION_IPV6_ONLY)!=0 ? TRUE : FALSE);
      ensures *optlen==sizeof(int_t);
      ensures \initialized(optval);
      ensures \initialized(optlen);
      ensures \initialized{Pre}(&socket->errnoCode) ==> socket->errnoCode==\old(socket->errnoCode);
   behavior short_buffer:
      assumes *optlen < sizeof(int_t);
      assigns socket->errnoCode \from indirect:socket,indirect:optlen,indirect:*optlen;
      assigns \result \from indirect:optlen,indirect:*optlen;
      ensures \result==SOCKET_ERROR;
      ensures socket->errnoCode==EFAULT;
      ensures *optlen==\old(*optlen);
      ensures \initialized{Pre}(optval) ==> *optval==\old(*optval);
      ensures \initialized(&socket->errnoCode);
   complete behaviors;
   disjoint behaviors;
#else
   //IPv6-disabled fallback is outside this proof profile.
   terminates \false;
   exits \true;
#endif
*/
int_t socketGetIpv6OnlyOption(Socket *socket, int_t *optval,
   socklen_t *optlen);

/*@
#if (IPV6_SUPPORT == ENABLED)
   //Retain the existing valid-object, initialized-input and separation domain.
   //The proof profile checks the default empty BSD_SOCKET_SET_ERRNO hook.
   requires \valid(socket);
   requires \valid(optval) && \valid(optlen);
   requires \initialized(optlen);
   requires \separated(socket,optval,optlen);
   requires \initialized(&socket->options);
   terminates \true;
   exits \false;
   behavior fits:
      assumes *optlen >= sizeof(int_t);
      assigns *optval \from indirect:socket,indirect:socket->options,indirect:optlen,indirect:*optlen,indirect:optval;
      assigns *optlen \from indirect:optlen,indirect:*optlen;
      assigns \result \from indirect:optlen,indirect:*optlen;
      ensures \result==SOCKET_SUCCESS;
      ensures *optval==((\old(socket->options)&SOCKET_OPTION_IPV6_DONT_FRAG)!=0 ? TRUE : FALSE);
      ensures *optlen==sizeof(int_t);
      ensures \initialized(optval);
      ensures \initialized(optlen);
      ensures \initialized{Pre}(&socket->errnoCode) ==> socket->errnoCode==\old(socket->errnoCode);
   behavior short_buffer:
      assumes *optlen < sizeof(int_t);
      assigns socket->errnoCode \from indirect:socket,indirect:optlen,indirect:*optlen;
      assigns \result \from indirect:optlen,indirect:*optlen;
      ensures \result==SOCKET_ERROR;
      ensures socket->errnoCode==EFAULT;
      ensures *optlen==\old(*optlen);
      ensures \initialized{Pre}(optval) ==> *optval==\old(*optval);
      ensures \initialized(&socket->errnoCode);
   complete behaviors;
   disjoint behaviors;
#else
   //IPv6-disabled fallback is outside this proof profile.
   terminates \false;
   exits \true;
#endif
*/
int_t socketGetIpv6DontFragOption(Socket *socket, int_t *optval,
   socklen_t *optlen);

/*@
#if (IPV6_SUPPORT == ENABLED)
   //Retain the existing valid-object, initialized-input and separation domain.
   //The proof profile checks the default empty BSD_SOCKET_SET_ERRNO hook.
   requires \valid(socket);
   requires \valid(optval) && \valid(optlen);
   requires \initialized(optlen);
   requires \separated(socket,optval,optlen);
   requires \initialized(&socket->options);
   terminates \true;
   exits \false;
   behavior fits:
      assumes *optlen >= sizeof(int_t);
      assigns *optval \from indirect:socket,indirect:socket->options,indirect:optlen,indirect:*optlen,indirect:optval;
      assigns *optlen \from indirect:optlen,indirect:*optlen;
      assigns \result \from indirect:optlen,indirect:*optlen;
      ensures \result==SOCKET_SUCCESS;
      ensures *optval==((\old(socket->options)&SOCKET_OPTION_IPV6_PKT_INFO)!=0 ? TRUE : FALSE);
      ensures *optlen==sizeof(int_t);
      ensures \initialized(optval);
      ensures \initialized(optlen);
      ensures \initialized{Pre}(&socket->errnoCode) ==> socket->errnoCode==\old(socket->errnoCode);
   behavior short_buffer:
      assumes *optlen < sizeof(int_t);
      assigns socket->errnoCode \from indirect:socket,indirect:optlen,indirect:*optlen;
      assigns \result \from indirect:optlen,indirect:*optlen;
      ensures \result==SOCKET_ERROR;
      ensures socket->errnoCode==EFAULT;
      ensures *optlen==\old(*optlen);
      ensures \initialized{Pre}(optval) ==> *optval==\old(*optval);
      ensures \initialized(&socket->errnoCode);
   complete behaviors;
   disjoint behaviors;
#else
   //IPv6-disabled fallback is outside this proof profile.
   terminates \false;
   exits \true;
#endif
*/
int_t socketGetIpv6PktInfoOption(Socket *socket, int_t *optval,
   socklen_t *optlen);

/*@
#if (IPV6_SUPPORT == ENABLED)
   //Retain the existing valid-object, initialized-input and separation domain.
   //The proof profile checks the default empty BSD_SOCKET_SET_ERRNO hook.
   requires \valid(socket);
   requires \valid(optval) && \valid(optlen);
   requires \initialized(optlen);
   requires \separated(socket,optval,optlen);
   requires \initialized(&socket->options);
   terminates \true;
   exits \false;
   behavior fits:
      assumes *optlen >= sizeof(int_t);
      assigns *optval \from indirect:socket,indirect:socket->options,indirect:optlen,indirect:*optlen,indirect:optval;
      assigns *optlen \from indirect:optlen,indirect:*optlen;
      assigns \result \from indirect:optlen,indirect:*optlen;
      ensures \result==SOCKET_SUCCESS;
      ensures *optval==((\old(socket->options)&SOCKET_OPTION_IPV6_RECV_TRAFFIC_CLASS)!=0 ? TRUE : FALSE);
      ensures *optlen==sizeof(int_t);
      ensures \initialized(optval);
      ensures \initialized(optlen);
      ensures \initialized{Pre}(&socket->errnoCode) ==> socket->errnoCode==\old(socket->errnoCode);
   behavior short_buffer:
      assumes *optlen < sizeof(int_t);
      assigns socket->errnoCode \from indirect:socket,indirect:optlen,indirect:*optlen;
      assigns \result \from indirect:optlen,indirect:*optlen;
      ensures \result==SOCKET_ERROR;
      ensures socket->errnoCode==EFAULT;
      ensures *optlen==\old(*optlen);
      ensures \initialized{Pre}(optval) ==> *optval==\old(*optval);
      ensures \initialized(&socket->errnoCode);
   complete behaviors;
   disjoint behaviors;
#else
   //IPv6-disabled fallback is outside this proof profile.
   terminates \false;
   exits \true;
#endif
*/
int_t socketGetIpv6RecvTrafficClassOption(Socket *socket, int_t *optval,
   socklen_t *optlen);

/*@
#if (IPV6_SUPPORT == ENABLED)
   //Retain the existing valid-object, initialized-input and separation domain.
   //The proof profile checks the default empty BSD_SOCKET_SET_ERRNO hook.
   requires \valid(socket);
   requires \valid(optval) && \valid(optlen);
   requires \initialized(optlen);
   requires \separated(socket,optval,optlen);
   requires \initialized(&socket->options);
   terminates \true;
   exits \false;
   behavior fits:
      assumes *optlen >= sizeof(int_t);
      assigns *optval \from indirect:socket,indirect:socket->options,indirect:optlen,indirect:*optlen,indirect:optval;
      assigns *optlen \from indirect:optlen,indirect:*optlen;
      assigns \result \from indirect:optlen,indirect:*optlen;
      ensures \result==SOCKET_SUCCESS;
      ensures *optval==((\old(socket->options)&SOCKET_OPTION_IPV6_RECV_HOP_LIMIT)!=0 ? TRUE : FALSE);
      ensures *optlen==sizeof(int_t);
      ensures \initialized(optval);
      ensures \initialized(optlen);
      ensures \initialized{Pre}(&socket->errnoCode) ==> socket->errnoCode==\old(socket->errnoCode);
   behavior short_buffer:
      assumes *optlen < sizeof(int_t);
      assigns socket->errnoCode \from indirect:socket,indirect:optlen,indirect:*optlen;
      assigns \result \from indirect:optlen,indirect:*optlen;
      ensures \result==SOCKET_ERROR;
      ensures socket->errnoCode==EFAULT;
      ensures *optlen==\old(*optlen);
      ensures \initialized{Pre}(optval) ==> *optval==\old(*optval);
      ensures \initialized(&socket->errnoCode);
   complete behaviors;
   disjoint behaviors;
#else
   //IPv6-disabled fallback is outside this proof profile.
   terminates \false;
   exits \true;
#endif
*/
int_t socketGetIpv6RecvHopLimitOption(Socket *socket, int_t *optval,
   socklen_t *optlen);

/*@
#if (TCP_SUPPORT == ENABLED)
   //Retain the existing valid-object, initialized-input and separation domain.
   //The proof profile checks the default empty BSD_SOCKET_SET_ERRNO hook.
   requires \valid(socket);
   requires \valid(optval) && \valid(optlen);
   requires \initialized(optlen);
   requires \separated(socket,optval,optlen);
   requires \initialized(&socket->options);
   terminates \true;
   exits \false;
   behavior fits:
      assumes *optlen >= sizeof(int_t);
      assigns *optval \from indirect:socket,indirect:socket->options,indirect:optlen,indirect:*optlen,indirect:optval;
      assigns *optlen \from indirect:optlen,indirect:*optlen;
      assigns \result \from indirect:optlen,indirect:*optlen;
      ensures \result==SOCKET_SUCCESS;
      ensures *optval==((\old(socket->options)&SOCKET_OPTION_TCP_NO_DELAY)!=0 ? TRUE : FALSE);
      ensures *optlen==sizeof(int_t);
      ensures \initialized(optval);
      ensures \initialized(optlen);
      ensures \initialized{Pre}(&socket->errnoCode) ==> socket->errnoCode==\old(socket->errnoCode);
   behavior short_buffer:
      assumes *optlen < sizeof(int_t);
      assigns socket->errnoCode \from indirect:socket,indirect:optlen,indirect:*optlen;
      assigns \result \from indirect:optlen,indirect:*optlen;
      ensures \result==SOCKET_ERROR;
      ensures socket->errnoCode==EFAULT;
      ensures *optlen==\old(*optlen);
      ensures \initialized{Pre}(optval) ==> *optval==\old(*optval);
      ensures \initialized(&socket->errnoCode);
   complete behaviors;
   disjoint behaviors;
#else
   //TCP_SUPPORT-disabled fallback is outside this proof profile.
   terminates \false;
   exits \true;
#endif
*/
int_t socketGetTcpNoDelayOption(Socket *socket, int_t *optval,
   socklen_t *optlen);

/*@
#if TCP_SUPPORT == ENABLED && defined(_OS_PORT_NONE_H)
   //Original no-RTOS object, initialized-field and separation domain retained.
   requires \valid(socket);
   requires \valid(optval) && \valid(optlen);
   requires \initialized(optlen);
   requires \separated(socket,optval,optlen);
   requires \initialized(&socket->mss) && \initialized(&socket->smss) &&
      \initialized(&socket->state) && \initialized(&socket->netContext);
   requires \valid(socket->netContext);
   terminates \true;
   exits \false;
   behavior fits:
      assumes *optlen>=sizeof(int_t);
      assigns *optval \from socket->mss,socket->smss,indirect:socket->state,indirect:socket,indirect:optlen,indirect:*optlen,indirect:optval;
      assigns \result \from indirect:optlen,indirect:*optlen;
      ensures \result==SOCKET_SUCCESS;
      ensures *optval==((\old(socket->state)==TCP_STATE_CLOSED || \old(socket->state)==TCP_STATE_LISTEN) ? \old(socket->mss) : \old(socket->smss));
      ensures *optlen==\old(*optlen);
      ensures \initialized(optval);
      ensures \initialized(optlen);
      ensures \initialized{Pre}(&socket->errnoCode) ==> socket->errnoCode==\old(socket->errnoCode);
   behavior short_buffer:
      assumes *optlen<sizeof(int_t);
      assigns socket->errnoCode \from indirect:socket,indirect:optlen,indirect:*optlen;
      assigns \result \from indirect:optlen,indirect:*optlen;
      ensures \result==SOCKET_ERROR;
      ensures socket->errnoCode==EFAULT;
      ensures *optlen==\old(*optlen);
      ensures \initialized{Pre}(optval) ==> *optval==\old(*optval);
      ensures \initialized(&socket->errnoCode);
   complete behaviors;
   disjoint behaviors;
#else
   assigns \everything;
#endif
*/
int_t socketGetTcpMaxSegOption(Socket *socket, int_t *optval,
   socklen_t *optlen);

/*@
#if (TCP_SUPPORT == ENABLED && TCP_KEEP_ALIVE_SUPPORT == ENABLED)
   //Retain the existing valid-object, initialized-input and separation domain.
   //The proof profile checks the default empty BSD_SOCKET_SET_ERRNO hook.
   requires \valid(socket);
   requires \valid(optval) && \valid(optlen);
   requires \initialized(optlen);
   requires \separated(socket,optval,optlen);
   requires \initialized(&socket->keepAliveIdle);
   terminates \true;
   exits \false;
   behavior fits:
      assumes *optlen >= sizeof(int_t);
      assigns *optval \from indirect:socket,socket->keepAliveIdle,indirect:optlen,indirect:*optlen,indirect:optval;
      assigns \result \from indirect:optlen,indirect:*optlen;
      ensures \result==SOCKET_SUCCESS;
      ensures *optval==(int_t)(\old(socket->keepAliveIdle) / 1000);
      ensures *optlen==\old(*optlen);
      ensures \initialized(optval);
      ensures \initialized(optlen);
      ensures \initialized{Pre}(&socket->errnoCode) ==> socket->errnoCode==\old(socket->errnoCode);
   behavior short_buffer:
      assumes *optlen < sizeof(int_t);
      assigns socket->errnoCode \from indirect:socket,indirect:optlen,indirect:*optlen;
      assigns \result \from indirect:optlen,indirect:*optlen;
      ensures \result==SOCKET_ERROR;
      ensures socket->errnoCode==EFAULT;
      ensures *optlen==\old(*optlen);
      ensures \initialized{Pre}(optval) ==> *optval==\old(*optval);
      ensures \initialized(&socket->errnoCode);
   complete behaviors;
   disjoint behaviors;
#else
   //IPV4_SUPPORT-disabled fallback is outside this proof profile.
   terminates \false;
   exits \true;
#endif
*/
int_t socketGetTcpKeepIdleOption(Socket *socket, int_t *optval,
   socklen_t *optlen);

/*@
#if (TCP_SUPPORT == ENABLED && TCP_KEEP_ALIVE_SUPPORT == ENABLED)
   //Retain the existing valid-object, initialized-input and separation domain.
   //The proof profile checks the default empty BSD_SOCKET_SET_ERRNO hook.
   requires \valid(socket);
   requires \valid(optval) && \valid(optlen);
   requires \initialized(optlen);
   requires \separated(socket,optval,optlen);
   requires \initialized(&socket->keepAliveInterval);
   terminates \true;
   exits \false;
   behavior fits:
      assumes *optlen >= sizeof(int_t);
      assigns *optval \from indirect:socket,socket->keepAliveInterval,indirect:optlen,indirect:*optlen,indirect:optval;
      assigns \result \from indirect:optlen,indirect:*optlen;
      ensures \result==SOCKET_SUCCESS;
      ensures *optval==(int_t)(\old(socket->keepAliveInterval) / 1000);
      ensures *optlen==\old(*optlen);
      ensures \initialized(optval);
      ensures \initialized(optlen);
      ensures \initialized{Pre}(&socket->errnoCode) ==> socket->errnoCode==\old(socket->errnoCode);
   behavior short_buffer:
      assumes *optlen < sizeof(int_t);
      assigns socket->errnoCode \from indirect:socket,indirect:optlen,indirect:*optlen;
      assigns \result \from indirect:optlen,indirect:*optlen;
      ensures \result==SOCKET_ERROR;
      ensures socket->errnoCode==EFAULT;
      ensures *optlen==\old(*optlen);
      ensures \initialized{Pre}(optval) ==> *optval==\old(*optval);
      ensures \initialized(&socket->errnoCode);
   complete behaviors;
   disjoint behaviors;
#else
   //IPV4_SUPPORT-disabled fallback is outside this proof profile.
   terminates \false;
   exits \true;
#endif
*/
int_t socketGetTcpKeepIntvlOption(Socket *socket, int_t *optval,
   socklen_t *optlen);

/*@
#if (TCP_SUPPORT == ENABLED && TCP_KEEP_ALIVE_SUPPORT == ENABLED)
   //Retain the existing valid-object, initialized-input and separation domain.
   //The proof profile checks the default empty BSD_SOCKET_SET_ERRNO hook.
   requires \valid(socket);
   requires \valid(optval) && \valid(optlen);
   requires \initialized(optlen);
   requires \separated(socket,optval,optlen);
   requires \initialized(&socket->keepAliveMaxProbes);
   terminates \true;
   exits \false;
   behavior fits:
      assumes *optlen >= sizeof(int_t);
      assigns *optval \from indirect:socket,socket->keepAliveMaxProbes,indirect:optlen,indirect:*optlen,indirect:optval;
      assigns \result \from indirect:optlen,indirect:*optlen;
      ensures \result==SOCKET_SUCCESS;
      ensures *optval==(int_t)(\old(socket->keepAliveMaxProbes));
      ensures *optlen==\old(*optlen);
      ensures \initialized(optval);
      ensures \initialized(optlen);
      ensures \initialized{Pre}(&socket->errnoCode) ==> socket->errnoCode==\old(socket->errnoCode);
   behavior short_buffer:
      assumes *optlen < sizeof(int_t);
      assigns socket->errnoCode \from indirect:socket,indirect:optlen,indirect:*optlen;
      assigns \result \from indirect:optlen,indirect:*optlen;
      ensures \result==SOCKET_ERROR;
      ensures socket->errnoCode==EFAULT;
      ensures *optlen==\old(*optlen);
      ensures \initialized{Pre}(optval) ==> *optval==\old(*optval);
      ensures \initialized(&socket->errnoCode);
   complete behaviors;
   disjoint behaviors;
#else
   //IPV4_SUPPORT-disabled fallback is outside this proof profile.
   terminates \false;
   exits \true;
#endif
*/
int_t socketGetTcpKeepCntOption(Socket *socket, int_t *optval,
   socklen_t *optlen);

//C++ guard
#ifdef __cplusplus
}
#endif

#endif
