/**
 * @file bsd_socket_options.c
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

//Switch to the appropriate trace level
#define TRACE_LEVEL BSD_SOCKET_TRACE_LEVEL

//Dependencies
#include "core/net.h"
#include "core/bsd_socket.h"
#include "core/bsd_socket_misc.h"
#include "debug.h"

//Check TCP/IP stack configuration
#if (BSD_SOCKET_SUPPORT == ENABLED)

//Dependencies
#include "core/bsd_socket_options.h"


/**
 * @brief Set SO_REUSEADDR option
 * @param[in] socket Handle referencing the socket
 * @param[in] optval A pointer to the buffer in which the value for the
 *   requested option is specified
 * @param[in] optlen The size, in bytes, of the buffer pointed to by the optval
 *   parameter
 * @return Error code (SOCKET_SUCCESS or SOCKET_ERROR)
 **/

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
   socklen_t optlen)
{
   int_t ret;

   //Check the length of the option
   if(optlen >= (socklen_t) sizeof(int_t))
   {
      //Get exclusive access
      netLock(socket->netContext);

      //This option specifies whether the socket can be bound to an address
      //which is already in use
      if(*optval != 0)
      {
         socket->options |= SOCKET_OPTION_REUSE_ADDR;
      }
      else
      {
         socket->options &= ~SOCKET_OPTION_REUSE_ADDR;
      }

      //Release exclusive access
      netUnlock(socket->netContext);

      //Successful processing
      ret = SOCKET_SUCCESS;
   }
   else
   {
      //The option length is not valid
      socketSetErrnoCode(socket, EFAULT);
      ret = SOCKET_ERROR;
   }

   //Return status code
   return ret;
}


/**
 * @brief Set SO_BROADCAST option
 * @param[in] socket Handle referencing the socket
 * @param[in] optval A pointer to the buffer in which the value for the
 *   requested option is specified
 * @param[in] optlen The size, in bytes, of the buffer pointed to by the optval
 *   parameter
 * @return Error code (SOCKET_SUCCESS or SOCKET_ERROR)
 **/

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
   socklen_t optlen)
{
   int_t ret;

   //Check the length of the option
   if(optlen >= (socklen_t) sizeof(int_t))
   {
      //This option specifies whether transmission and receipt of broadcast
      //messages are allowed
      socketEnableBroadcast(socket, *optval);

      //Successful processing
      ret = SOCKET_SUCCESS;
   }
   else
   {
      //The option length is not valid
      socketSetErrnoCode(socket, EFAULT);
      ret = SOCKET_ERROR;
   }

   //Return status code
   return ret;
}


/**
 * @brief Set SO_SNDTIMEO option
 * @param[in] socket Handle referencing the socket
 * @param[in] optval A pointer to the buffer in which the value for the
 *   requested option is specified
 * @param[in] optlen The size, in bytes, of the buffer pointed to by the optval
 *   parameter
 * @return Error code (SOCKET_SUCCESS or SOCKET_ERROR)
 **/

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
   socklen_t optlen)
{
   int_t ret;

   //Check the length of the option
   if(optlen >= (socklen_t) sizeof(struct timeval))
   {
      //Validate the interval before converting it to milliseconds
      if(optval->tv_sec < 0 || optval->tv_usec < 0 ||
         optval->tv_usec >= 1000000 ||
         optval->tv_sec > (INT32_MAX - optval->tv_usec / 1000) / 1000)
      {
         socketSetErrnoCode(socket, EINVAL);
         return SOCKET_ERROR;
      }

      //If the specified value is of zero, I/O operations shall not time out
      if(optval->tv_sec == 0 && optval->tv_usec == 0)
      {
         socketSetTimeout(socket, INFINITE_DELAY);
      }
      else
      {
         socketSetTimeout(socket, optval->tv_sec * 1000 + optval->tv_usec / 1000);
      }

      //Successful processing
      ret = SOCKET_SUCCESS;
   }
   else
   {
      //The option length is not valid
      socketSetErrnoCode(socket, EFAULT);
      ret = SOCKET_ERROR;
   }

   //Return status code
   return ret;
}


/**
 * @brief Set SO_RCVTIMEO option
 * @param[in] socket Handle referencing the socket
 * @param[in] optval A pointer to the buffer in which the value for the
 *   requested option is specified
 * @param[in] optlen The size, in bytes, of the buffer pointed to by the optval
 *   parameter
 * @return Error code (SOCKET_SUCCESS or SOCKET_ERROR)
 **/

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
   socklen_t optlen)
{
   int_t ret;

   //Check the length of the option
   if(optlen >= (socklen_t) sizeof(struct timeval))
   {
      //Validate the interval before converting it to milliseconds
      if(optval->tv_sec < 0 || optval->tv_usec < 0 ||
         optval->tv_usec >= 1000000 ||
         optval->tv_sec > (INT32_MAX - optval->tv_usec / 1000) / 1000)
      {
         socketSetErrnoCode(socket, EINVAL);
         return SOCKET_ERROR;
      }

      //If the specified value is of zero, I/O operations shall not time out
      if(optval->tv_sec == 0 && optval->tv_usec == 0)
      {
         socketSetTimeout(socket, INFINITE_DELAY);
      }
      else
      {
         socketSetTimeout(socket, optval->tv_sec * 1000 + optval->tv_usec / 1000);
      }

      //Successful processing
      ret = SOCKET_SUCCESS;
   }
   else
   {
      //The option length is not valid
      socketSetErrnoCode(socket, EFAULT);
      ret = SOCKET_ERROR;
   }

   //Return status code
   return ret;
}


/**
 * @brief Set SO_SNDBUF option
 * @param[in] socket Handle referencing the socket
 * @param[in] optval A pointer to the buffer in which the value for the
 *   requested option is specified
 * @param[in] optlen The size, in bytes, of the buffer pointed to by the optval
 *   parameter
 * @return Error code (SOCKET_SUCCESS or SOCKET_ERROR)
 **/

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
   socklen_t optlen)
{
   int_t ret;

#if (TCP_SUPPORT == ENABLED)
//Check the length of the option
   if(optlen >= (socklen_t) sizeof(int_t))
   {
      //Adjust the size of the send buffer
      socketSetTxBufferSize(socket, *optval);
      //Successful processing
      ret = SOCKET_SUCCESS;
   }
   else
   {
      //The option length is not valid
      socketSetErrnoCode(socket, EFAULT);
      ret = SOCKET_ERROR;
   }
#else
   //TCP is not supported
   socketSetErrnoCode(socket, ENOPROTOOPT);
   ret = SOCKET_ERROR;
#endif

   //Return status code
   return ret;
}


/**
 * @brief Set SO_RCVBUF option
 * @param[in] socket Handle referencing the socket
 * @param[in] optval A pointer to the buffer in which the value for the
 *   requested option is specified
 * @param[in] optlen The size, in bytes, of the buffer pointed to by the optval
 *   parameter
 * @return Error code (SOCKET_SUCCESS or SOCKET_ERROR)
 **/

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
   socklen_t optlen)
{
   int_t ret;

#if (TCP_SUPPORT == ENABLED)
   //Check the length of the option
   if(optlen >= (socklen_t) sizeof(int_t))
   {
      //Adjust the size of the receive buffer
      socketSetRxBufferSize(socket, *optval);
      //Successful processing
      ret = SOCKET_SUCCESS;
   }
   else
   {
      //The option length is not valid
      socketSetErrnoCode(socket, EFAULT);
      ret = SOCKET_ERROR;
   }
#else
   //TCP is not supported
   socketSetErrnoCode(socket, ENOPROTOOPT);
   ret = SOCKET_ERROR;
#endif

   //Return status code
   return ret;
}


/**
 * @brief Set SO_KEEPALIVE option
 * @param[in] socket Handle referencing the socket
 * @param[in] optval A pointer to the buffer in which the value for the
 *   requested option is specified
 * @param[in] optlen The size, in bytes, of the buffer pointed to by the optval
 *   parameter
 * @return Error code (SOCKET_SUCCESS or SOCKET_ERROR)
 **/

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
   socklen_t optlen)
{
   int_t ret;

#if (TCP_SUPPORT == ENABLED && TCP_KEEP_ALIVE_SUPPORT == ENABLED)
   //Check the length of the option
   if(optlen >= (socklen_t) sizeof(int_t))
   {
      //This option specifies whether TCP keep-alive is enabled
      socketEnableKeepAlive(socket, *optval);
      //Successful processing
      ret = SOCKET_SUCCESS;
   }
   else
   {
      //The option length is not valid
      socketSetErrnoCode(socket, EFAULT);
      ret = SOCKET_ERROR;
   }
#else
   //TCP keep-alive is not supported
   socketSetErrnoCode(socket, ENOPROTOOPT);
   ret = SOCKET_ERROR;
#endif

   //Return status code
   return ret;
}


/**
 * @brief Set SO_NO_CHECK option
 * @param[in] socket Handle referencing the socket
 * @param[in] optval A pointer to the buffer in which the value for the
 *   requested option is specified
 * @param[in] optlen The size, in bytes, of the buffer pointed to by the optval
 *   parameter
 * @return Error code (SOCKET_SUCCESS or SOCKET_ERROR)
 **/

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
   socklen_t optlen)
{
   int_t ret;

#if (UDP_SUPPORT == ENABLED)
   //Check the length of the option
   if(optlen >= (socklen_t) sizeof(int_t))
   {
      //Get exclusive access
      netLock(socket->netContext);

      //This option allows UDP checksum generation to be bypassed
      if(*optval != 0)
      {
         socket->options |= SOCKET_OPTION_UDP_NO_CHECKSUM;
      }
      else
      {
         socket->options &= ~SOCKET_OPTION_UDP_NO_CHECKSUM;
      }

      //Release exclusive access
      netUnlock(socket->netContext);

      //Successful processing
      ret = SOCKET_SUCCESS;
   }
   else
   {
      //The option length is not valid
      socketSetErrnoCode(socket, EFAULT);
      ret = SOCKET_ERROR;
   }
#else
   //IPv4 is not supported
   socketSetErrnoCode(socket, ENOPROTOOPT);
   ret = SOCKET_ERROR;
#endif

   //Return status code
   return ret;
}


/**
 * @brief Set SO_BINDTODEVICE option
 * @param[in] socket Handle referencing the socket
 * @param[in] optval A pointer to the buffer in which the value for the
 *   requested option is specified
 * @param[in] optlen The size, in bytes, of the buffer pointed to by the optval
 *   parameter
 * @return Error code (SOCKET_SUCCESS or SOCKET_ERROR)
 **/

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
   socklen_t optlen)
{
   int_t ret;
   uint_t i;
   NetContext *context;

   //Get exclusive access
   netLock(socket->netContext);

   //Check the length of the option
   if(optlen >= 0)
   {
      //Point to the TCP/IP stack context
      context = socket->netContext;

      //Loop through network interfaces
      /*@
         loop invariant 0<=i<=context->numInterfaces;
         loop invariant context==\at(socket->netContext,Pre);
         loop invariant \initialized(&i) && \initialized(&context);
         loop invariant \forall integer j; 0<=j<i ==> strncmp(&context->interfaces[j].name[0],optval,optlen)!=0;
         loop assigns i;
         loop variant context->numInterfaces-i;
      */
      for(i = 0; i < context->numInterfaces; i++)
      {
         //Compare interface names
         if(osStrncmp(context->interfaces[i].name, optval, optlen) == 0)
         {
            break;
         }
      }

      //Matching interface found?
      if(i < context->numInterfaces)
      {
         //Bind this socket to a particular device
         socket->interface = &context->interfaces[i];

         //Successful processing
         ret = SOCKET_SUCCESS;
      }
      else
      {
         //Report an error
         socketSetErrnoCode(socket, EINVAL);
         ret = SOCKET_ERROR;
      }
   }
   else
   {
      //If the name is an empty string or the option size is zero, the socket
      //device binding is removed
      socket->interface = NULL;

      //Successful processing
      ret = SOCKET_SUCCESS;
   }

   //Release exclusive access
   netUnlock(socket->netContext);

   //Return status code
   return ret;
}


/**
 * @brief Set IP_TOS option
 * @param[in] socket Handle referencing the socket
 * @param[in] optval A pointer to the buffer in which the value for the
 *   requested option is specified
 * @param[in] optlen The size, in bytes, of the buffer pointed to by the optval
 *   parameter
 * @return Error code (SOCKET_SUCCESS or SOCKET_ERROR)
 **/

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
   socklen_t optlen)
{
   int_t ret;

#if (IPV4_SUPPORT == ENABLED)
   //Check the length of the option
   if(optlen >= (socklen_t) sizeof(int_t))
   {
      //Save ToS value
      socket->tos = *optval & 0xFF;
      //Successful processing
      ret = SOCKET_SUCCESS;
   }
   else
   {
      //The option length is not valid
      socketSetErrnoCode(socket, EFAULT);
      ret = SOCKET_ERROR;
   }
#else
   //IPv4 is not supported
   socketSetErrnoCode(socket, ENOPROTOOPT);
   ret = SOCKET_ERROR;
#endif

   //Return status code
   return ret;
}


/**
 * @brief Set IP_TTL option
 * @param[in] socket Handle referencing the socket
 * @param[in] optval A pointer to the buffer in which the value for the
 *   requested option is specified
 * @param[in] optlen The size, in bytes, of the buffer pointed to by the optval
 *   parameter
 * @return Error code (SOCKET_SUCCESS or SOCKET_ERROR)
 **/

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
   socklen_t optlen)
{
   int_t ret;

#if (IPV4_SUPPORT == ENABLED)
   //Check the length of the option
   if(optlen >= (socklen_t) sizeof(int_t))
   {
      //This option specifies the TTL value associated with an IPv4 socket
      //for unicast traffic
      socket->ttl = *optval;

      //Successful processing
      ret = SOCKET_SUCCESS;
   }
   else
   {
      //The option length is not valid
      socketSetErrnoCode(socket, EFAULT);
      ret = SOCKET_ERROR;
   }
#else
   //IPv4 is not supported
   socketSetErrnoCode(socket, ENOPROTOOPT);
   ret = SOCKET_ERROR;
#endif

   //Return status code
   return ret;
}


/**
 * @brief Set IP_MULTICAST_IF option
 * @param[in] socket Handle referencing the socket
 * @param[in] optval A pointer to the buffer in which the value for the
 *   requested option is specified
 * @param[in] optlen The size, in bytes, of the buffer pointed to by the optval
 *   parameter
 * @return Error code (SOCKET_SUCCESS or SOCKET_ERROR)
 **/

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
   const struct in_addr *optval, socklen_t optlen)
{
   int_t ret;

#if (IPV4_SUPPORT == ENABLED)
   //Check the length of the option
   if(optlen >= (socklen_t) sizeof(IN_ADDR))
   {
      //Successful processing
      ret = SOCKET_SUCCESS;
   }
   else
   {
      //The option length is not valid
      socketSetErrnoCode(socket, EFAULT);
      ret = SOCKET_ERROR;
   }
#else
   //IPv4 is not supported
   socketSetErrnoCode(socket, ENOPROTOOPT);
   ret = SOCKET_ERROR;
#endif

   //Return status code
   return ret;
}


/**
 * @brief Set IP_MULTICAST_TTL option
 * @param[in] socket Handle referencing the socket
 * @param[in] optval A pointer to the buffer in which the value for the
 *   requested option is specified
 * @param[in] optlen The size, in bytes, of the buffer pointed to by the optval
 *   parameter
 * @return Error code (SOCKET_SUCCESS or SOCKET_ERROR)
 **/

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
   socklen_t optlen)
{
   int_t ret;

#if (IPV4_SUPPORT == ENABLED)
   //Check the length of the option
   if(optlen >= (socklen_t) sizeof(int_t))
   {
      //This option specifies the TTL value associated with an IPv4 socket
      //for multicast traffic
      socket->multicastTtl = *optval;

      //Successful processing
      ret = SOCKET_SUCCESS;
   }
   else
   {
      //The option length is not valid
      socketSetErrnoCode(socket, EFAULT);
      ret = SOCKET_ERROR;
   }
#else
   //IPv4 is not supported
   socketSetErrnoCode(socket, ENOPROTOOPT);
   ret = SOCKET_ERROR;
#endif

   //Return status code
   return ret;
}


/**
 * @brief Set IP_MULTICAST_LOOP option
 * @param[in] socket Handle referencing the socket
 * @param[in] optval A pointer to the buffer in which the value for the
 *   requested option is specified
 * @param[in] optlen The size, in bytes, of the buffer pointed to by the optval
 *   parameter
 * @return Error code (SOCKET_SUCCESS or SOCKET_ERROR)
 **/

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
   socklen_t optlen)
{
   int_t ret;

#if (IPV4_SUPPORT == ENABLED)
   //Check the length of the option
   if(optlen >= (socklen_t) sizeof(int_t))
   {
      //Get exclusive access
      netLock(socket->netContext);

      //For a socket that has joined one or more multicast groups, this option
      //controls whether it will receive a copy of outgoing packets sent to
      //those multicast groups
      if(*optval != 0)
      {
         socket->options |= SOCKET_OPTION_IPV4_MULTICAST_LOOP;
      }
      else
      {
         socket->options &= ~SOCKET_OPTION_IPV4_MULTICAST_LOOP;
      }

      //Release exclusive access
      netUnlock(socket->netContext);

      //Successful processing
      ret = SOCKET_SUCCESS;
   }
   else
   {
      //The option length is not valid
      socketSetErrnoCode(socket, EFAULT);
      ret = SOCKET_ERROR;
   }
#else
   //IPv4 is not supported
   socketSetErrnoCode(socket, ENOPROTOOPT);
   ret = SOCKET_ERROR;
#endif

   //Return status code
   return ret;
}


/**
 * @brief Set IP_ADD_MEMBERSHIP option
 * @param[in] socket Handle referencing the socket
 * @param[in] optval A pointer to the buffer in which the value for the
 *   requested option is specified
 * @param[in] optlen The size, in bytes, of the buffer pointed to by the optval
 *   parameter
 * @return Error code (SOCKET_SUCCESS or SOCKET_ERROR)
 **/

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
int_t socketSetIpAddMembershipOption(Socket *socket,
   const struct ip_mreq *optval, socklen_t optlen)
{
   int_t ret;

#if (IPV4_SUPPORT == ENABLED)
   //Check the length of the option
   if(optlen >= (socklen_t) sizeof(IP_MREQ))
   {
      error_t error;
      IpAddr groupAddr;

      //Copy IPv4 address
      groupAddr.length = sizeof(Ipv4Addr);
      groupAddr.ipv4Addr = optval->imr_multiaddr.s_addr;

      //Join the specified multicast group
      error = socketJoinMulticastGroup(socket, &groupAddr);

      //Check status code
      if(!error)
      {
         //Successful processing
         ret = SOCKET_SUCCESS;
      }
      else
      {
         //The multicast group cannot be joined
         socketSetErrnoCode(socket, EINVAL);
         ret = SOCKET_ERROR;
      }
   }
   else
   {
      //The option length is not valid
      socketSetErrnoCode(socket, EFAULT);
      ret = SOCKET_ERROR;
   }
#else
   //IPv4 is not supported
   socketSetErrnoCode(socket, ENOPROTOOPT);
   ret = SOCKET_ERROR;
#endif

   //Return status code
   return ret;
}


/**
 * @brief Set IP_DROP_MEMBERSHIP option
 * @param[in] socket Handle referencing the socket
 * @param[in] optval A pointer to the buffer in which the value for the
 *   requested option is specified
 * @param[in] optlen The size, in bytes, of the buffer pointed to by the optval
 *   parameter
 * @return Error code (SOCKET_SUCCESS or SOCKET_ERROR)
 **/

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
int_t socketSetIpDropMembershipOption(Socket *socket,
   const struct ip_mreq *optval, socklen_t optlen)
{
   int_t ret;

#if (IPV4_SUPPORT == ENABLED)
   //Check the length of the option
   if(optlen >= (socklen_t) sizeof(IP_MREQ))
   {
      IpAddr groupAddr;

      //Copy group address
      groupAddr.length = sizeof(Ipv4Addr);
      groupAddr.ipv4Addr = optval->imr_multiaddr.s_addr;

      //Leave the specified multicast group
      socketLeaveMulticastGroup(socket, &groupAddr);

      //Successful processing
      ret = SOCKET_SUCCESS;
   }
   else
   {
      //The option length is not valid
      socketSetErrnoCode(socket, EFAULT);
      ret = SOCKET_ERROR;
   }
#else
   //IPv4 is not supported
   socketSetErrnoCode(socket, ENOPROTOOPT);
   ret = SOCKET_ERROR;
#endif

   //Return status code
   return ret;
}


/**
 * @brief Set IP_BLOCK_SOURCE option
 * @param[in] socket Handle referencing the socket
 * @param[in] optval A pointer to the buffer in which the value for the
 *   requested option is specified
 * @param[in] optlen The size, in bytes, of the buffer pointed to by the optval
 *   parameter
 * @return Error code (SOCKET_SUCCESS or SOCKET_ERROR)
 **/

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
int_t socketSetIpBlockSourceOption(Socket *socket,
   const struct ip_mreq_source *optval, socklen_t optlen)
{
   int_t ret;

#if (IPV4_SUPPORT == ENABLED)
   //Check the length of the option
   if(optlen >= (socklen_t) sizeof(IP_MREQ_SOURCE))
   {
      error_t error;
      IpAddr groupAddr;
      IpAddr srcAddr;

      //Copy group address
      groupAddr.length = sizeof(Ipv4Addr);
      groupAddr.ipv4Addr = optval->imr_multiaddr.s_addr;

      //Copy source address
      srcAddr.length = sizeof(Ipv4Addr);
      srcAddr.ipv4Addr = optval->imr_sourceaddr.s_addr;

      //Block specific source for specific group
      error = socketBlockMulticastSource(socket, &groupAddr, &srcAddr);

      //Check status code
      if(!error)
      {
         //Successful processing
         ret = SOCKET_SUCCESS;
      }
      else
      {
         //The source address cannot be blocked
         socketSetErrnoCode(socket, EINVAL);
         ret = SOCKET_ERROR;
      }
   }
   else
   {
      //The option length is not valid
      socketSetErrnoCode(socket, EFAULT);
      ret = SOCKET_ERROR;
   }
#else
   //IPv4 is not supported
   socketSetErrnoCode(socket, ENOPROTOOPT);
   ret = SOCKET_ERROR;
#endif

   //Return status code
   return ret;
}


/**
 * @brief Set IP_UNBLOCK_SOURCE option
 * @param[in] socket Handle referencing the socket
 * @param[in] optval A pointer to the buffer in which the value for the
 *   requested option is specified
 * @param[in] optlen The size, in bytes, of the buffer pointed to by the optval
 *   parameter
 * @return Error code (SOCKET_SUCCESS or SOCKET_ERROR)
 **/

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
int_t socketSetIpUnblockSourceOption(Socket *socket,
   const struct ip_mreq_source *optval, socklen_t optlen)
{
   int_t ret;

#if (IPV4_SUPPORT == ENABLED)
   //Check the length of the option
   if(optlen >= (socklen_t) sizeof(IP_MREQ_SOURCE))
   {
      IpAddr groupAddr;
      IpAddr srcAddr;

      //Copy group address
      groupAddr.length = sizeof(Ipv4Addr);
      groupAddr.ipv4Addr = optval->imr_multiaddr.s_addr;

      //Copy source address
      srcAddr.length = sizeof(Ipv4Addr);
      srcAddr.ipv4Addr = optval->imr_sourceaddr.s_addr;

      //Unblock specific source for specific group
      socketUnblockMulticastSource(socket, &groupAddr, &srcAddr);

      //Successful processing
      ret = SOCKET_SUCCESS;
   }
   else
   {
      //The option length is not valid
      socketSetErrnoCode(socket, EFAULT);
      ret = SOCKET_ERROR;
   }
#else
   //IPv4 is not supported
   socketSetErrnoCode(socket, ENOPROTOOPT);
   ret = SOCKET_ERROR;
#endif

   //Return status code
   return ret;
}


/**
 * @brief Set IP_ADD_SOURCE_MEMBERSHIP option
 * @param[in] socket Handle referencing the socket
 * @param[in] optval A pointer to the buffer in which the value for the
 *   requested option is specified
 * @param[in] optlen The size, in bytes, of the buffer pointed to by the optval
 *   parameter
 * @return Error code (SOCKET_SUCCESS or SOCKET_ERROR)
 **/

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
int_t socketSetIpAddSourceMembershipOption(Socket *socket,
   const struct ip_mreq_source *optval, socklen_t optlen)
{
   int_t ret;

#if (IPV4_SUPPORT == ENABLED)
   //Check the length of the option
   if(optlen >= (socklen_t) sizeof(IP_MREQ_SOURCE))
   {
      error_t error;
      IpAddr groupAddr;
      IpAddr srcAddr;

      //Copy group address
      groupAddr.length = sizeof(Ipv4Addr);
      groupAddr.ipv4Addr = optval->imr_multiaddr.s_addr;

      //Copy source address
      srcAddr.length = sizeof(Ipv4Addr);
      srcAddr.ipv4Addr = optval->imr_sourceaddr.s_addr;

      //Accept specific source for specific group
      error = socketAddMulticastSource(socket, &groupAddr, &srcAddr);

      //Check status code
      if(!error)
      {
         //Successful processing
         ret = SOCKET_SUCCESS;
      }
      else
      {
         //The source address cannot be accepted
         socketSetErrnoCode(socket, EINVAL);
         ret = SOCKET_ERROR;
      }
   }
   else
   {
      //The option length is not valid
      socketSetErrnoCode(socket, EFAULT);
      ret = SOCKET_ERROR;
   }
#else
   //IPv4 is not supported
   socketSetErrnoCode(socket, ENOPROTOOPT);
   ret = SOCKET_ERROR;
#endif

   //Return status code
   return ret;
}


/**
 * @brief Set IP_DROP_SOURCE_MEMBERSHIP option
 * @param[in] socket Handle referencing the socket
 * @param[in] optval A pointer to the buffer in which the value for the
 *   requested option is specified
 * @param[in] optlen The size, in bytes, of the buffer pointed to by the optval
 *   parameter
 * @return Error code (SOCKET_SUCCESS or SOCKET_ERROR)
 **/

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
int_t socketSetIpDropSourceMembershipOption(Socket *socket,
   const struct ip_mreq_source *optval, socklen_t optlen)
{
   int_t ret;

#if (IPV4_SUPPORT == ENABLED)
   //Check the length of the option
   if(optlen >= (socklen_t) sizeof(IP_MREQ_SOURCE))
   {
      IpAddr groupAddr;
      IpAddr srcAddr;

      //Copy group address
      groupAddr.length = sizeof(Ipv4Addr);
      groupAddr.ipv4Addr = optval->imr_multiaddr.s_addr;

      //Copy source address
      srcAddr.length = sizeof(Ipv4Addr);
      srcAddr.ipv4Addr = optval->imr_sourceaddr.s_addr;

      //Drop specific source for specific group
      socketDropMulticastSource(socket, &groupAddr, &srcAddr);

      //Successful processing
      ret = SOCKET_SUCCESS;
   }
   else
   {
      //The option length is not valid
      socketSetErrnoCode(socket, EFAULT);
      ret = SOCKET_ERROR;
   }
#else
   //IPv4 is not supported
   socketSetErrnoCode(socket, ENOPROTOOPT);
   ret = SOCKET_ERROR;
#endif

   //Return status code
   return ret;
}


/**
 * @brief Set MCAST_JOIN_GROUP option
 * @param[in] socket Handle referencing the socket
 * @param[in] optval A pointer to the buffer in which the value for the
 *   requested option is specified
 * @param[in] optlen The size, in bytes, of the buffer pointed to by the optval
 *   parameter
 * @return Error code (SOCKET_SUCCESS or SOCKET_ERROR)
 **/

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
int_t socketSetMcastJoinGroupOption(Socket *socket,
   const struct group_req *optval, socklen_t optlen)
{
   int_t ret;

   //Check the length of the option
   if(optlen >= (socklen_t) sizeof(GROUP_REQ))
   {
      error_t error;
      IpAddr groupAddr;

#if (IPV4_SUPPORT == ENABLED)
      //IPv4 address?
      if(optval->gr_group.ss_family == AF_INET)
      {
         //Point to the IPv4 address information
         SOCKADDR_IN *sa = (SOCKADDR_IN *) &optval->gr_group;

         //Copy group address
         groupAddr.length = sizeof(Ipv4Addr);
         groupAddr.ipv4Addr = sa->sin_addr.s_addr;
      }
      else
#endif
#if (IPV6_SUPPORT == ENABLED)
      //IPv6 address?
      if(optval->gr_group.ss_family == AF_INET6)
      {
         //Point to the IPv6 address information
         SOCKADDR_IN6 *sa = (SOCKADDR_IN6 *) &optval->gr_group;

         //Copy group address
         groupAddr.length = sizeof(Ipv6Addr);
         ipv6CopyAddr(&groupAddr.ipv6Addr, sa->sin6_addr.s6_addr);
      }
      else
#endif
      //Invalid address?
      {
         //Report an error
         socketSetErrnoCode(socket, EINVAL);
         return SOCKET_ERROR;
      }

      //Join the specified multicast group
      error = socketJoinMulticastGroup(socket, &groupAddr);

      //Check status code
      if(!error)
      {
         //Successful processing
         ret = SOCKET_SUCCESS;
      }
      else
      {
         //The multicast group cannot be joined
         socketSetErrnoCode(socket, EINVAL);
         ret = SOCKET_ERROR;
      }
   }
   else
   {
      //The option length is not valid
      socketSetErrnoCode(socket, EFAULT);
      ret = SOCKET_ERROR;
   }

   //Return status code
   return ret;
}


/**
 * @brief Set MCAST_LEAVE_GROUP option
 * @param[in] socket Handle referencing the socket
 * @param[in] optval A pointer to the buffer in which the value for the
 *   requested option is specified
 * @param[in] optlen The size, in bytes, of the buffer pointed to by the optval
 *   parameter
 * @return Error code (SOCKET_SUCCESS or SOCKET_ERROR)
 **/

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
int_t socketSetMcastLeaveGroupOption(Socket *socket,
   const struct group_req *optval, socklen_t optlen)
{
   int_t ret;

   //Check the length of the option
   if(optlen >= (socklen_t) sizeof(GROUP_REQ))
   {
      IpAddr groupAddr;

#if (IPV4_SUPPORT == ENABLED)
      //IPv4 address?
      if(optval->gr_group.ss_family == AF_INET)
      {
         //Point to the IPv4 address information
         SOCKADDR_IN *sa = (SOCKADDR_IN *) &optval->gr_group;

         //Copy group address
         groupAddr.length = sizeof(Ipv4Addr);
         groupAddr.ipv4Addr = sa->sin_addr.s_addr;
      }
      else
#endif
#if (IPV6_SUPPORT == ENABLED)
      //IPv6 address?
      if(optval->gr_group.ss_family == AF_INET6)
      {
         //Point to the IPv6 address information
         SOCKADDR_IN6 *sa = (SOCKADDR_IN6 *) &optval->gr_group;

         //Copy group address
         groupAddr.length = sizeof(Ipv6Addr);
         ipv6CopyAddr(&groupAddr.ipv6Addr, sa->sin6_addr.s6_addr);
      }
      else
#endif
      //Invalid address?
      {
         //Report an error
         socketSetErrnoCode(socket, EINVAL);
         return SOCKET_ERROR;
      }

      //Leave the specified multicast group
      socketLeaveMulticastGroup(socket, &groupAddr);

      //Successful processing
      ret = SOCKET_SUCCESS;
   }
   else
   {
      //The option length is not valid
      socketSetErrnoCode(socket, EFAULT);
      ret = SOCKET_ERROR;
   }

   //Return status code
   return ret;
}


/**
 * @brief Set MCAST_BLOCK_SOURCE option
 * @param[in] socket Handle referencing the socket
 * @param[in] optval A pointer to the buffer in which the value for the
 *   requested option is specified
 * @param[in] optlen The size, in bytes, of the buffer pointed to by the optval
 *   parameter
 * @return Error code (SOCKET_SUCCESS or SOCKET_ERROR)
 **/

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
int_t socketSetMcastBlockSourceOption(Socket *socket,
   const struct group_source_req *optval, socklen_t optlen)
{
   int_t ret;

   //Check the length of the option
   if(optlen >= (socklen_t) sizeof(GROUP_SOURCE_REQ))
   {
      error_t error;
      IpAddr groupAddr;
      IpAddr srcAddr;

#if (IPV4_SUPPORT == ENABLED)
      //IPv4 address?
      if(optval->gsr_group.ss_family == AF_INET &&
         optval->gsr_source.ss_family == AF_INET)
      {
         //Point to the IPv4 address information
         SOCKADDR_IN *sa1 = (SOCKADDR_IN *) &optval->gsr_group;
         SOCKADDR_IN *sa2 = (SOCKADDR_IN *) &optval->gsr_source;

         //Copy group address
         groupAddr.length = sizeof(Ipv4Addr);
         groupAddr.ipv4Addr = sa1->sin_addr.s_addr;

         //Copy source address
         srcAddr.length = sizeof(Ipv4Addr);
         srcAddr.ipv4Addr = sa2->sin_addr.s_addr;
      }
      else
#endif
#if (IPV6_SUPPORT == ENABLED)
      //IPv6 address?
      if(optval->gsr_group.ss_family == AF_INET6 &&
         optval->gsr_source.ss_family == AF_INET6)
      {
         //Point to the IPv6 address information
         SOCKADDR_IN6 *sa1 = (SOCKADDR_IN6 *) &optval->gsr_group;
         SOCKADDR_IN6 *sa2 = (SOCKADDR_IN6 *) &optval->gsr_source;

         //Copy group address
         groupAddr.length = sizeof(Ipv6Addr);
         ipv6CopyAddr(&groupAddr.ipv6Addr, sa1->sin6_addr.s6_addr);

         //Copy source address
         srcAddr.length = sizeof(Ipv6Addr);
         ipv6CopyAddr(&srcAddr.ipv6Addr, sa2->sin6_addr.s6_addr);
      }
      else
#endif
      //Invalid address?
      {
         //Report an error
         socketSetErrnoCode(socket, EINVAL);
         return SOCKET_ERROR;
      }

      //Block specific source for specific group
      error = socketBlockMulticastSource(socket, &groupAddr, &srcAddr);

      //Check status code
      if(!error)
      {
         //Successful processing
         ret = SOCKET_SUCCESS;
      }
      else
      {
         //The source address cannot be blocked
         socketSetErrnoCode(socket, EINVAL);
         ret = SOCKET_ERROR;
      }
   }
   else
   {
      //The option length is not valid
      socketSetErrnoCode(socket, EFAULT);
      ret = SOCKET_ERROR;
   }

   //Return status code
   return ret;
}

/**
 * @brief Set MCAST_UNBLOCK_SOURCE option
 * @param[in] socket Handle referencing the socket
 * @param[in] optval A pointer to the buffer in which the value for the
 *   requested option is specified
 * @param[in] optlen The size, in bytes, of the buffer pointed to by the optval
 *   parameter
 * @return Error code (SOCKET_SUCCESS or SOCKET_ERROR)
 **/

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
int_t socketSetMcastUnblockSourceOption(Socket *socket,
   const struct group_source_req *optval, socklen_t optlen)
{
   int_t ret;

   //Check the length of the option
   if(optlen >= (socklen_t) sizeof(GROUP_SOURCE_REQ))
   {
      IpAddr groupAddr;
      IpAddr srcAddr;

#if (IPV4_SUPPORT == ENABLED)
      //IPv4 address?
      if(optval->gsr_group.ss_family == AF_INET &&
         optval->gsr_source.ss_family == AF_INET)
      {
         //Point to the IPv4 address information
         SOCKADDR_IN *sa1 = (SOCKADDR_IN *) &optval->gsr_group;
         SOCKADDR_IN *sa2 = (SOCKADDR_IN *) &optval->gsr_source;

         //Copy group address
         groupAddr.length = sizeof(Ipv4Addr);
         groupAddr.ipv4Addr = sa1->sin_addr.s_addr;

         //Copy source address
         srcAddr.length = sizeof(Ipv4Addr);
         srcAddr.ipv4Addr = sa2->sin_addr.s_addr;
      }
      else
#endif
#if (IPV6_SUPPORT == ENABLED)
      //IPv6 address?
      if(optval->gsr_group.ss_family == AF_INET6 &&
         optval->gsr_source.ss_family == AF_INET6)
      {
         //Point to the IPv6 address information
         SOCKADDR_IN6 *sa1 = (SOCKADDR_IN6 *) &optval->gsr_group;
         SOCKADDR_IN6 *sa2 = (SOCKADDR_IN6 *) &optval->gsr_source;

         //Copy group address
         groupAddr.length = sizeof(Ipv6Addr);
         ipv6CopyAddr(&groupAddr.ipv6Addr, sa1->sin6_addr.s6_addr);

         //Copy source address
         srcAddr.length = sizeof(Ipv6Addr);
         ipv6CopyAddr(&srcAddr.ipv6Addr, sa2->sin6_addr.s6_addr);
      }
      else
#endif
      //Invalid address?
      {
         //Report an error
         socketSetErrnoCode(socket, EINVAL);
         return SOCKET_ERROR;
      }

      //Unblock specific source for specific group
      socketUnblockMulticastSource(socket, &groupAddr, &srcAddr);

      //Successful processing
      ret = SOCKET_SUCCESS;
   }
   else
   {
      //The option length is not valid
      socketSetErrnoCode(socket, EFAULT);
      ret = SOCKET_ERROR;
   }

   //Return status code
   return ret;
}


/**
 * @brief Set MCAST_JOIN_SOURCE_GROUP option
 * @param[in] socket Handle referencing the socket
 * @param[in] optval A pointer to the buffer in which the value for the
 *   requested option is specified
 * @param[in] optlen The size, in bytes, of the buffer pointed to by the optval
 *   parameter
 * @return Error code (SOCKET_SUCCESS or SOCKET_ERROR)
 **/

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
int_t socketSetMcastJoinSourceGroupOption(Socket *socket,
   const struct group_source_req *optval, socklen_t optlen)
{
   int_t ret;

   //Check the length of the option
   if(optlen >= (socklen_t) sizeof(GROUP_SOURCE_REQ))
   {
      error_t error;
      IpAddr groupAddr;
      IpAddr srcAddr;

#if (IPV4_SUPPORT == ENABLED)
      //IPv4 address?
      if(optval->gsr_group.ss_family == AF_INET &&
         optval->gsr_source.ss_family == AF_INET)
      {
         //Point to the IPv4 address information
         SOCKADDR_IN *sa1 = (SOCKADDR_IN *) &optval->gsr_group;
         SOCKADDR_IN *sa2 = (SOCKADDR_IN *) &optval->gsr_source;

         //Copy group address
         groupAddr.length = sizeof(Ipv4Addr);
         groupAddr.ipv4Addr = sa1->sin_addr.s_addr;

         //Copy source address
         srcAddr.length = sizeof(Ipv4Addr);
         srcAddr.ipv4Addr = sa2->sin_addr.s_addr;
      }
      else
#endif
#if (IPV6_SUPPORT == ENABLED)
      //IPv6 address?
      if(optval->gsr_group.ss_family == AF_INET6 &&
         optval->gsr_source.ss_family == AF_INET6)
      {
         //Point to the IPv6 address information
         SOCKADDR_IN6 *sa1 = (SOCKADDR_IN6 *) &optval->gsr_group;
         SOCKADDR_IN6 *sa2 = (SOCKADDR_IN6 *) &optval->gsr_source;

         //Copy group address
         groupAddr.length = sizeof(Ipv6Addr);
         ipv6CopyAddr(&groupAddr.ipv6Addr, sa1->sin6_addr.s6_addr);

         //Copy source address
         srcAddr.length = sizeof(Ipv6Addr);
         ipv6CopyAddr(&srcAddr.ipv6Addr, sa2->sin6_addr.s6_addr);
      }
      else
#endif
      //Invalid address?
      {
         //Report an error
         socketSetErrnoCode(socket, EINVAL);
         return SOCKET_ERROR;
      }

      //Accept specific source for specific group
      error = socketAddMulticastSource(socket, &groupAddr, &srcAddr);

      //Check status code
      if(!error)
      {
         //Successful processing
         ret = SOCKET_SUCCESS;
      }
      else
      {
         //The source address cannot be accepted
         socketSetErrnoCode(socket, EINVAL);
         ret = SOCKET_ERROR;
      }
   }
   else
   {
      //The option length is not valid
      socketSetErrnoCode(socket, EFAULT);
      ret = SOCKET_ERROR;
   }

   //Return status code
   return ret;
}


/**
 * @brief Set MCAST_LEAVE_SOURCE_GROUP option
 * @param[in] socket Handle referencing the socket
 * @param[in] optval A pointer to the buffer in which the value for the
 *   requested option is specified
 * @param[in] optlen The size, in bytes, of the buffer pointed to by the optval
 *   parameter
 * @return Error code (SOCKET_SUCCESS or SOCKET_ERROR)
 **/

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
int_t socketSetMcastLeaveSourceGroupOption(Socket *socket,
   const struct group_source_req *optval, socklen_t optlen)
{
   int_t ret;

   //Check the length of the option
   if(optlen >= (socklen_t) sizeof(GROUP_SOURCE_REQ))
   {
      IpAddr groupAddr;
      IpAddr srcAddr;

#if (IPV4_SUPPORT == ENABLED)
      //IPv4 address?
      if(optval->gsr_group.ss_family == AF_INET &&
         optval->gsr_source.ss_family == AF_INET)
      {
         //Point to the IPv4 address information
         SOCKADDR_IN *sa1 = (SOCKADDR_IN *) &optval->gsr_group;
         SOCKADDR_IN *sa2 = (SOCKADDR_IN *) &optval->gsr_source;

         //Copy group address
         groupAddr.length = sizeof(Ipv4Addr);
         groupAddr.ipv4Addr = sa1->sin_addr.s_addr;

         //Copy source address
         srcAddr.length = sizeof(Ipv4Addr);
         srcAddr.ipv4Addr = sa2->sin_addr.s_addr;
      }
      else
#endif
#if (IPV6_SUPPORT == ENABLED)
      //IPv6 address?
      if(optval->gsr_group.ss_family == AF_INET6 &&
         optval->gsr_source.ss_family == AF_INET6)
      {
         //Point to the IPv6 address information
         SOCKADDR_IN6 *sa1 = (SOCKADDR_IN6 *) &optval->gsr_group;
         SOCKADDR_IN6 *sa2 = (SOCKADDR_IN6 *) &optval->gsr_source;

         //Copy group address
         groupAddr.length = sizeof(Ipv6Addr);
         ipv6CopyAddr(&groupAddr.ipv6Addr, sa1->sin6_addr.s6_addr);

         //Copy source address
         srcAddr.length = sizeof(Ipv6Addr);
         ipv6CopyAddr(&srcAddr.ipv6Addr, sa2->sin6_addr.s6_addr);
      }
      else
#endif
      //Invalid address?
      {
         //Report an error
         socketSetErrnoCode(socket, EINVAL);
         return SOCKET_ERROR;
      }

      //Drop specific source for specific group
      socketDropMulticastSource(socket, &groupAddr, &srcAddr);

      //Successful processing
      ret = SOCKET_SUCCESS;
   }
   else
   {
      //The option length is not valid
      socketSetErrnoCode(socket, EFAULT);
      ret = SOCKET_ERROR;
   }

   //Return status code
   return ret;
}


/**
 * @brief Set IP_DONTFRAG option
 * @param[in] socket Handle referencing the socket
 * @param[in] optval A pointer to the buffer in which the value for the
 *   requested option is specified
 * @param[in] optlen The size, in bytes, of the buffer pointed to by the optval
 *   parameter
 * @return Error code (SOCKET_SUCCESS or SOCKET_ERROR)
 **/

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
   socklen_t optlen)
{
   int_t ret;

#if (IPV4_SUPPORT == ENABLED)
   //Check the length of the option
   if(optlen >= (socklen_t) sizeof(int_t))
   {
      //Get exclusive access
      netLock(socket->netContext);

      //This option can be used to set the "don't fragment" flag on IP packets
      if(*optval != 0)
      {
         socket->options |= SOCKET_OPTION_IPV4_DONT_FRAG;
      }
      else
      {
         socket->options &= ~SOCKET_OPTION_IPV4_DONT_FRAG;
      }

      //Release exclusive access
      netUnlock(socket->netContext);

      //Successful processing
      ret = SOCKET_SUCCESS;
   }
   else
   {
      //The option length is not valid
      socketSetErrnoCode(socket, EFAULT);
      ret = SOCKET_ERROR;
   }
#else
   //IPv4 is not supported
   socketSetErrnoCode(socket, ENOPROTOOPT);
   ret = SOCKET_ERROR;
#endif

   //Return status code
   return ret;
}


/**
 * @brief Set IP_PKTINFO option
 * @param[in] socket Handle referencing the socket
 * @param[in] optval A pointer to the buffer in which the value for the
 *   requested option is specified
 * @param[in] optlen The size, in bytes, of the buffer pointed to by the optval
 *   parameter
 * @return Error code (SOCKET_SUCCESS or SOCKET_ERROR)
 **/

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
   socklen_t optlen)
{
   int_t ret;

#if (IPV4_SUPPORT == ENABLED)
   //Check the length of the option
   if(optlen >= (socklen_t) sizeof(int_t))
   {
      //Get exclusive access
      netLock(socket->netContext);

      //This option allows an application to enable or disable the return of
      //packet information
      if(*optval != 0)
      {
         socket->options |= SOCKET_OPTION_IPV4_PKT_INFO;
      }
      else
      {
         socket->options &= ~SOCKET_OPTION_IPV4_PKT_INFO;
      }

      //Release exclusive access
      netUnlock(socket->netContext);

      //Successful processing
      ret = SOCKET_SUCCESS;
   }
   else
   {
      //The option length is not valid
      socketSetErrnoCode(socket, EFAULT);
      ret = SOCKET_ERROR;
   }
#else
   //IPv4 is not supported
   socketSetErrnoCode(socket, ENOPROTOOPT);
   ret = SOCKET_ERROR;
#endif

   //Return status code
   return ret;
}


/**
 * @brief Set IP_RECVTOS option
 * @param[in] socket Handle referencing the socket
 * @param[in] optval A pointer to the buffer in which the value for the
 *   requested option is specified
 * @param[in] optlen The size, in bytes, of the buffer pointed to by the optval
 *   parameter
 * @return Error code (SOCKET_SUCCESS or SOCKET_ERROR)
 **/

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
   socklen_t optlen)
{
   int_t ret;

#if (IPV4_SUPPORT == ENABLED)
   //Check the length of the option
   if(optlen >= (socklen_t) sizeof(int_t))
   {
      //Get exclusive access
      netLock(socket->netContext);

      //This option allows an application to enable or disable the return of
      //ToS header field on received datagrams
      if(*optval != 0)
      {
         socket->options |= SOCKET_OPTION_IPV4_RECV_TOS;
      }
      else
      {
         socket->options &= ~SOCKET_OPTION_IPV4_RECV_TOS;
      }

      //Release exclusive access
      netUnlock(socket->netContext);

      //Successful processing
      ret = SOCKET_SUCCESS;
   }
   else
   {
      //The option length is not valid
      socketSetErrnoCode(socket, EFAULT);
      ret = SOCKET_ERROR;
   }
#else
   //IPv4 is not supported
   socketSetErrnoCode(socket, ENOPROTOOPT);
   ret = SOCKET_ERROR;
#endif

   //Return status code
   return ret;
}


/**
 * @brief Set IP_RECVTTL option
 * @param[in] socket Handle referencing the socket
 * @param[in] optval A pointer to the buffer in which the value for the
 *   requested option is specified
 * @param[in] optlen The size, in bytes, of the buffer pointed to by the optval
 *   parameter
 * @return Error code (SOCKET_SUCCESS or SOCKET_ERROR)
 **/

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
   socklen_t optlen)
{
   int_t ret;

#if (IPV4_SUPPORT == ENABLED)
   //Check the length of the option
   if(optlen >= (socklen_t) sizeof(int_t))
   {
      //Get exclusive access
      netLock(socket->netContext);

      //This option allows an application to enable or disable the return of
      //TTL header field on received datagrams
      if(*optval != 0)
      {
         socket->options |= SOCKET_OPTION_IPV4_RECV_TTL;
      }
      else
      {
         socket->options &= ~SOCKET_OPTION_IPV4_RECV_TTL;
      }

      //Release exclusive access
      netUnlock(socket->netContext);

      //Successful processing
      ret = SOCKET_SUCCESS;
   }
   else
   {
      //The option length is not valid
      socketSetErrnoCode(socket, EFAULT);
      ret = SOCKET_ERROR;
   }
#else
   //IPv4 is not supported
   socketSetErrnoCode(socket, ENOPROTOOPT);
   ret = SOCKET_ERROR;
#endif

   //Return status code
   return ret;
}


/**
 * @brief Set IPV6_TCLASS option
 * @param[in] socket Handle referencing the socket
 * @param[in] optval A pointer to the buffer in which the value for the
 *   requested option is specified
 * @param[in] optlen The size, in bytes, of the buffer pointed to by the optval
 *   parameter
 * @return Error code (SOCKET_SUCCESS or SOCKET_ERROR)
 **/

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
   socklen_t optlen)
{
   int_t ret;

#if (IPV6_SUPPORT == ENABLED)
   //Check the length of the option
   if(optlen >= (socklen_t) sizeof(int_t))
   {
      //Save Traffic Class value
      socket->tos = *optval & 0xFF;
      //Successful processing
      ret = SOCKET_SUCCESS;
   }
   else
   {
      //The option length is not valid
      socketSetErrnoCode(socket, EFAULT);
      ret = SOCKET_ERROR;
   }
#else
   //IPv6 is not supported
   socketSetErrnoCode(socket, ENOPROTOOPT);
   ret = SOCKET_ERROR;
#endif

   //Return status code
   return ret;
}


/**
 * @brief Set IPV6_UNICAST_HOPS option
 * @param[in] socket Handle referencing the socket
 * @param[in] optval A pointer to the buffer in which the value for the
 *   requested option is specified
 * @param[in] optlen The size, in bytes, of the buffer pointed to by the optval
 *   parameter
 * @return Error code (SOCKET_SUCCESS or SOCKET_ERROR)
 **/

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
   socklen_t optlen)
{
   int_t ret;

#if (IPV6_SUPPORT == ENABLED)
   //Check the length of the option
   if(optlen >= (socklen_t) sizeof(int_t))
   {
      //This option specifies the TTL value associated with an IPv6 socket
      //for unicast traffic
      socket->ttl = *optval;

      //Successful processing
      ret = SOCKET_SUCCESS;
   }
   else
   {
      //The option length is not valid
      socketSetErrnoCode(socket, EFAULT);
      ret = SOCKET_ERROR;
   }
#else
   //IPv6 is not supported
   socketSetErrnoCode(socket, ENOPROTOOPT);
   ret = SOCKET_ERROR;
#endif

   //Return status code
   return ret;
}


/**
 * @brief Set IPV6_MULTICAST_IF option
 * @param[in] socket Handle referencing the socket
 * @param[in] optval A pointer to the buffer in which the value for the
 *   requested option is specified
 * @param[in] optlen The size, in bytes, of the buffer pointed to by the optval
 *   parameter
 * @return Error code (SOCKET_SUCCESS or SOCKET_ERROR)
 **/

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
   const struct in_addr *optval, socklen_t optlen)
{
   int_t ret;

#if (IPV6_SUPPORT == ENABLED)
   //Check the length of the option
   if(optlen >= (socklen_t) sizeof(IN_ADDR))
   {
      //Successful processing
      ret = SOCKET_SUCCESS;
   }
   else
   {
      //The option length is not valid
      socketSetErrnoCode(socket, EFAULT);
      ret = SOCKET_ERROR;
   }
#else
   //IPv6 is not supported
   socketSetErrnoCode(socket, ENOPROTOOPT);
   ret = SOCKET_ERROR;
#endif

   //Return status code
   return ret;
}


/**
 * @brief Set IPV6_MULTICAST_HOPS option
 * @param[in] socket Handle referencing the socket
 * @param[in] optval A pointer to the buffer in which the value for the
 *   requested option is specified
 * @param[in] optlen The size, in bytes, of the buffer pointed to by the optval
 *   parameter
 * @return Error code (SOCKET_SUCCESS or SOCKET_ERROR)
 **/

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
   socklen_t optlen)
{
   int_t ret;

#if (IPV6_SUPPORT == ENABLED)
   //Check the length of the option
   if(optlen >= (socklen_t) sizeof(int_t))
   {
      //This option specifies the TTL value associated with an IPv6 socket
      //for multicast traffic
      socket->multicastTtl = *optval;

      //Successful processing
      ret = SOCKET_SUCCESS;
   }
   else
   {
      //The option length is not valid
      socketSetErrnoCode(socket, EFAULT);
      ret = SOCKET_ERROR;
   }
#else
   //IPv6 is not supported
   socketSetErrnoCode(socket, ENOPROTOOPT);
   ret = SOCKET_ERROR;
#endif

   //Return status code
   return ret;
}


/**
 * @brief Set IPV6_MULTICAST_LOOP option
 * @param[in] socket Handle referencing the socket
 * @param[in] optval A pointer to the buffer in which the value for the
 *   requested option is specified
 * @param[in] optlen The size, in bytes, of the buffer pointed to by the optval
 *   parameter
 * @return Error code (SOCKET_SUCCESS or SOCKET_ERROR)
 **/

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
   socklen_t optlen)
{
   int_t ret;

#if (IPV6_SUPPORT == ENABLED)
   //Check the length of the option
   if(optlen >= (socklen_t) sizeof(int_t))
   {
      //Get exclusive access
      netLock(socket->netContext);

      //For a socket that has joined one or more multicast groups, this option
      //controls whether it will receive a copy of outgoing packets sent to
      //those multicast groups
      if(*optval != 0)
      {
         socket->options |= SOCKET_OPTION_IPV6_MULTICAST_LOOP;
      }
      else
      {
         socket->options &= ~SOCKET_OPTION_IPV6_MULTICAST_LOOP;
      }

      //Release exclusive access
      netUnlock(socket->netContext);

      //Successful processing
      ret = SOCKET_SUCCESS;
   }
   else
   {
      //The option length is not valid
      socketSetErrnoCode(socket, EFAULT);
      ret = SOCKET_ERROR;
   }
#else
   //IPv6 is not supported
   socketSetErrnoCode(socket, ENOPROTOOPT);
   ret = SOCKET_ERROR;
#endif

   //Return status code
   return ret;
}


/**
 * @brief Set IPV6_ADD_MEMBERSHIP option
 * @param[in] socket Handle referencing the socket
 * @param[in] optval A pointer to the buffer in which the value for the
 *   requested option is specified
 * @param[in] optlen The size, in bytes, of the buffer pointed to by the optval
 *   parameter
 * @return Error code (SOCKET_SUCCESS or SOCKET_ERROR)
 **/

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
int_t socketSetIpv6AddMembershipOption(Socket *socket,
   const struct ipv6_mreq *optval, socklen_t optlen)
{
   int_t ret;

#if (IPV6_SUPPORT == ENABLED)
   //Check the length of the option
   if(optlen >= (socklen_t) sizeof(IPV6_MREQ))
   {
      error_t error;
      IpAddr groupAddr;

      //Copy group address
      groupAddr.length = sizeof(Ipv6Addr);
      ipv6CopyAddr(&groupAddr.ipv6Addr, optval->ipv6mr_multiaddr.s6_addr);

      //Join the specified multicast group
      error = socketJoinMulticastGroup(socket, &groupAddr);

      //Check status code
      if(!error)
      {
         //Successful processing
         ret = SOCKET_SUCCESS;
      }
      else
      {
         //The multicast group cannot be joined
         socketSetErrnoCode(socket, EINVAL);
         ret = SOCKET_ERROR;
      }
   }
   else
   {
      //The option length is not valid
      socketSetErrnoCode(socket, EFAULT);
      ret = SOCKET_ERROR;
   }
#else
   //IPv6 is not supported
   socketSetErrnoCode(socket, ENOPROTOOPT);
   ret = SOCKET_ERROR;
#endif

   //Return status code
   return ret;
}


/**
 * @brief Set IPV6_DROP_MEMBERSHIP option
 * @param[in] socket Handle referencing the socket
 * @param[in] optval A pointer to the buffer in which the value for the
 *   requested option is specified
 * @param[in] optlen The size, in bytes, of the buffer pointed to by the optval
 *   parameter
 * @return Error code (SOCKET_SUCCESS or SOCKET_ERROR)
 **/

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
int_t socketSetIpv6DropMembershipOption(Socket *socket,
   const struct ipv6_mreq *optval, socklen_t optlen)
{
   int_t ret;

#if (IPV6_SUPPORT == ENABLED)
   //Check the length of the option
   if(optlen >= (socklen_t) sizeof(IPV6_MREQ))
   {
      IpAddr groupAddr;

      //Copy group address
      groupAddr.length = sizeof(Ipv6Addr);
      ipv6CopyAddr(&groupAddr.ipv6Addr, optval->ipv6mr_multiaddr.s6_addr);

      //Leave the specified multicast group
      socketLeaveMulticastGroup(socket, &groupAddr);

      //Successful processing
      ret = SOCKET_SUCCESS;
   }
   else
   {
      //The option length is not valid
      socketSetErrnoCode(socket, EFAULT);
      ret = SOCKET_ERROR;
   }
#else
   //IPv6 is not supported
   socketSetErrnoCode(socket, ENOPROTOOPT);
   ret = SOCKET_ERROR;
#endif

   //Return status code
   return ret;
}


/**
 * @brief Set IPV6_V6ONLY option
 * @param[in] socket Handle referencing the socket
 * @param[in] optval A pointer to the buffer in which the value for the
 *   requested option is specified
 * @param[in] optlen The size, in bytes, of the buffer pointed to by the optval
 *   parameter
 * @return Error code (SOCKET_SUCCESS or SOCKET_ERROR)
 **/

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
   socklen_t optlen)
{
   int_t ret;

#if (IPV6_SUPPORT == ENABLED)
   //Check the length of the option
   if(optlen >= (socklen_t) sizeof(int_t))
   {
      //Get exclusive access
      netLock(socket->netContext);

      //This option indicates if a socket created for the AF_INET6 address
      //family is restricted to IPv6 communications only
      if(*optval != 0)
      {
         socket->options |= SOCKET_OPTION_IPV6_ONLY;
      }
      else
      {
         socket->options &= ~SOCKET_OPTION_IPV6_ONLY;
      }

      //Release exclusive access
      netUnlock(socket->netContext);

      //Successful processing
      ret = SOCKET_SUCCESS;
   }
   else
   {
      //The option length is not valid
      socketSetErrnoCode(socket, EFAULT);
      ret = SOCKET_ERROR;
   }
#else
   //IPv6 is not supported
   socketSetErrnoCode(socket, ENOPROTOOPT);
   ret = SOCKET_ERROR;
#endif

   //Return status code
   return ret;
}


/**
 * @brief Set IPV6_DONTFRAG option
 * @param[in] socket Handle referencing the socket
 * @param[in] optval A pointer to the buffer in which the value for the
 *   requested option is specified
 * @param[in] optlen The size, in bytes, of the buffer pointed to by the optval
 *   parameter
 * @return Error code (SOCKET_SUCCESS or SOCKET_ERROR)
 **/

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
   socklen_t optlen)
{
   int_t ret;

#if (IPV6_SUPPORT == ENABLED)
   //Check the length of the option
   if(optlen >= (socklen_t) sizeof(int_t))
   {
      //This option defines a mechanism to turn off the automatic inserting
      //of a fragment header for UDP and raw sockets (refer to RFC 3542,
      //section 11.2)
      if(*optval != 0)
      {
         socket->options |= SOCKET_OPTION_IPV6_DONT_FRAG;
      }
      else
      {
         socket->options &= ~SOCKET_OPTION_IPV6_DONT_FRAG;
      }

      //Successful processing
      ret = SOCKET_SUCCESS;
   }
   else
   {
      //The option length is not valid
      socketSetErrnoCode(socket, EFAULT);
      ret = SOCKET_ERROR;
   }
#else
   //IPv6 is not supported
   socketSetErrnoCode(socket, ENOPROTOOPT);
   ret = SOCKET_ERROR;
#endif

   //Return status code
   return ret;
}


/**
 * @brief Set IPV6_PKTINFO option
 * @param[in] socket Handle referencing the socket
 * @param[in] optval A pointer to the buffer in which the value for the
 *   requested option is specified
 * @param[in] optlen The size, in bytes, of the buffer pointed to by the optval
 *   parameter
 * @return Error code (SOCKET_SUCCESS or SOCKET_ERROR)
 **/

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
   socklen_t optlen)
{
   int_t ret;

#if (IPV6_SUPPORT == ENABLED)
   //Check the length of the option
   if(optlen >= (socklen_t) sizeof(int_t))
   {
      //Get exclusive access
      netLock(socket->netContext);

      //This option allows an application to enable or disable the return of
      //packet information
      if(*optval != 0)
      {
         socket->options |= SOCKET_OPTION_IPV6_PKT_INFO;
      }
      else
      {
         socket->options &= ~SOCKET_OPTION_IPV6_PKT_INFO;
      }

      //Release exclusive access
      netUnlock(socket->netContext);

      //Successful processing
      ret = SOCKET_SUCCESS;
   }
   else
   {
      //The option length is not valid
      socketSetErrnoCode(socket, EFAULT);
      ret = SOCKET_ERROR;
   }
#else
   //IPv6 is not supported
   socketSetErrnoCode(socket, ENOPROTOOPT);
   ret = SOCKET_ERROR;
#endif

   //Return status code
   return ret;
}


/**
 * @brief Set IPV6_RECVTCLASS option
 * @param[in] socket Handle referencing the socket
 * @param[in] optval A pointer to the buffer in which the value for the
 *   requested option is specified
 * @param[in] optlen The size, in bytes, of the buffer pointed to by the optval
 *   parameter
 * @return Error code (SOCKET_SUCCESS or SOCKET_ERROR)
 **/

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
   socklen_t optlen)
{
   int_t ret;

#if (IPV6_SUPPORT == ENABLED)
   //Check the length of the option
   if(optlen >= (socklen_t) sizeof(int_t))
   {
      //Get exclusive access
      netLock(socket->netContext);

      //This option allows an application to enable or disable the return of
      //Traffic Class header field on received datagrams
      if(*optval != 0)
      {
         socket->options |= SOCKET_OPTION_IPV6_RECV_TRAFFIC_CLASS;
      }
      else
      {
         socket->options &= ~SOCKET_OPTION_IPV6_RECV_TRAFFIC_CLASS;
      }

      //Release exclusive access
      netUnlock(socket->netContext);

      //Successful processing
      ret = SOCKET_SUCCESS;
   }
   else
   {
      //The option length is not valid
      socketSetErrnoCode(socket, EFAULT);
      ret = SOCKET_ERROR;
   }
#else
   //IPv6 is not supported
   socketSetErrnoCode(socket, ENOPROTOOPT);
   ret = SOCKET_ERROR;
#endif

   //Return status code
   return ret;
}


/**
 * @brief Set IPV6_RECVHOPLIMIT option
 * @param[in] socket Handle referencing the socket
 * @param[in] optval A pointer to the buffer in which the value for the
 *   requested option is specified
 * @param[in] optlen The size, in bytes, of the buffer pointed to by the optval
 *   parameter
 * @return Error code (SOCKET_SUCCESS or SOCKET_ERROR)
 **/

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
   socklen_t optlen)
{
   int_t ret;

#if (IPV6_SUPPORT == ENABLED)
   //Check the length of the option
   if(optlen >= (socklen_t) sizeof(int_t))
   {
      //Get exclusive access
      netLock(socket->netContext);

      //This option allows an application to enable or disable the return of
      //Hop Limit header field on received datagrams
      if(*optval != 0)
      {
         socket->options |= SOCKET_OPTION_IPV6_RECV_HOP_LIMIT;
      }
      else
      {
         socket->options &= ~SOCKET_OPTION_IPV6_RECV_HOP_LIMIT;
      }

      //Release exclusive access
      netUnlock(socket->netContext);

      //Successful processing
      ret = SOCKET_SUCCESS;
   }
   else
   {
      //The option length is not valid
      socketSetErrnoCode(socket, EFAULT);
      ret = SOCKET_ERROR;
   }
#else
   //IPv6 is not supported
   socketSetErrnoCode(socket, ENOPROTOOPT);
   ret = SOCKET_ERROR;
#endif

   //Return status code
   return ret;
}


/**
 * @brief Set TCP_NODELAY option
 * @param[in] socket Handle referencing the socket
 * @param[in] optval A pointer to the buffer in which the value for the
 *   requested option is specified
 * @param[in] optlen The size, in bytes, of the buffer pointed to by the optval
 *   parameter
 * @return Error code (SOCKET_SUCCESS or SOCKET_ERROR)
 **/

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
   socklen_t optlen)
{
   int_t ret;

#if (TCP_SUPPORT == ENABLED)
   //Check the length of the option
   if(optlen >= (socklen_t) sizeof(int_t))
   {
      //Get exclusive access
      netLock(socket->netContext);

      //The option enables or disables the Nagle algorithm for TCP sockets
      if(*optval != 0)
      {
         socket->options |= SOCKET_OPTION_TCP_NO_DELAY;
      }
      else
      {
         socket->options &= ~SOCKET_OPTION_TCP_NO_DELAY;
      }

      //Release exclusive access
      netUnlock(socket->netContext);

      //Successful processing
      ret = SOCKET_SUCCESS;
   }
   else
   {
      //The option length is not valid
      socketSetErrnoCode(socket, EFAULT);
      ret = SOCKET_ERROR;
   }
#else
   //TCP is not supported
   socketSetErrnoCode(socket, ENOPROTOOPT);
   ret = SOCKET_ERROR;
#endif

   //Return status code
   return ret;
}


/**
 * @brief Set TCP_MAXSEG option
 * @param[in] socket Handle referencing the socket
 * @param[in] optval A pointer to the buffer in which the value for the
 *   requested option is specified
 * @param[in] optlen The size, in bytes, of the buffer pointed to by the optval
 *   parameter
 * @return Error code (SOCKET_SUCCESS or SOCKET_ERROR)
 **/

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
   socklen_t optlen)
{
   int_t ret;

#if (TCP_SUPPORT == ENABLED)
   //Check the length of the option
   if(optlen >= (socklen_t) sizeof(int_t))
   {
      //Set the maximum segment size for outgoing TCP packets. If this option
      //is set before connection establishment, it also change the MSS value
      //announced to the other end in the initial SYN packet
      socketSetMaxSegmentSize(socket, *optval);

      //Successful processing
      ret = SOCKET_SUCCESS;
   }
   else
   {
      //The option length is not valid
      socketSetErrnoCode(socket, EFAULT);
      ret = SOCKET_ERROR;
   }
#else
   //TCP is not supported
   socketSetErrnoCode(socket, ENOPROTOOPT);
   ret = SOCKET_ERROR;
#endif

   //Return status code
   return ret;
}


/**
 * @brief Set TCP_KEEPIDLE option
 * @param[in] socket Handle referencing the socket
 * @param[in] optval A pointer to the buffer in which the value for the
 *   requested option is specified
 * @param[in] optlen The size, in bytes, of the buffer pointed to by the optval
 *   parameter
 * @return Error code (SOCKET_SUCCESS or SOCKET_ERROR)
 **/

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
   socklen_t optlen)
{
   int_t ret;

#if (TCP_SUPPORT == ENABLED && TCP_KEEP_ALIVE_SUPPORT == ENABLED)
   //Check the length of the option
   if(optlen >= (socklen_t) sizeof(int_t))
   {
      //Validate the interval before converting it to milliseconds
      if(*optval < 0 || *optval > INT32_MAX / 1000)
      {
         socketSetErrnoCode(socket, EINVAL);
         return SOCKET_ERROR;
      }

      //Convert the time interval to milliseconds
      socket->keepAliveIdle = *optval * 1000;
      //Successful processing
      ret = SOCKET_SUCCESS;
   }
   else
   {
      //The option length is not valid
      socketSetErrnoCode(socket, EFAULT);
      ret = SOCKET_ERROR;
   }
#else
   //TCP keep-alive is not supported
   socketSetErrnoCode(socket, ENOPROTOOPT);
   ret = SOCKET_ERROR;
#endif

   //Return status code
   return ret;
}


/**
 * @brief Set TCP_KEEPINTVL option
 * @param[in] socket Handle referencing the socket
 * @param[in] optval A pointer to the buffer in which the value for the
 *   requested option is specified
 * @param[in] optlen The size, in bytes, of the buffer pointed to by the optval
 *   parameter
 * @return Error code (SOCKET_SUCCESS or SOCKET_ERROR)
 **/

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
   socklen_t optlen)
{
   int_t ret;

#if (TCP_SUPPORT == ENABLED && TCP_KEEP_ALIVE_SUPPORT == ENABLED)
   //Check the length of the option
   if(optlen >= (socklen_t) sizeof(int_t))
   {
      //Validate the interval before converting it to milliseconds
      if(*optval < 0 || *optval > INT32_MAX / 1000)
      {
         socketSetErrnoCode(socket, EINVAL);
         return SOCKET_ERROR;
      }

      //Convert the time interval to milliseconds
      socket->keepAliveInterval = *optval * 1000;
      //Successful processing
      ret = SOCKET_SUCCESS;
   }
   else
   {
      //The option length is not valid
      socketSetErrnoCode(socket, EFAULT);
      ret = SOCKET_ERROR;
   }
#else
   //TCP keep-alive is not supported
   socketSetErrnoCode(socket, ENOPROTOOPT);
   ret = SOCKET_ERROR;
#endif

   //Return status code
   return ret;
}


/**
 * @brief Set TCP_KEEPCNT option
 * @param[in] socket Handle referencing the socket
 * @param[in] optval A pointer to the buffer in which the value for the
 *   requested option is specified
 * @param[in] optlen The size, in bytes, of the buffer pointed to by the optval
 *   parameter
 * @return Error code (SOCKET_SUCCESS or SOCKET_ERROR)
 **/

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
   socklen_t optlen)
{
   int_t ret;

#if (TCP_SUPPORT == ENABLED && TCP_KEEP_ALIVE_SUPPORT == ENABLED)
   //Check the length of the option
   if(optlen >= (socklen_t) sizeof(int_t))
   {
      //Save parameter value
      socket->keepAliveMaxProbes = *optval;
      //Successful processing
      ret = SOCKET_SUCCESS;
   }
   else
   {
      //The option length is not valid
      socketSetErrnoCode(socket, EFAULT);
      ret = SOCKET_ERROR;
   }
#else
   //TCP keep-alive is not supported
   socketSetErrnoCode(socket, ENOPROTOOPT);
   ret = SOCKET_ERROR;
#endif

   //Return status code
   return ret;
}


/**
 * @brief Get SO_REUSEADDR option
 * @param[in] socket Handle referencing the socket
 * @param[out] optval A pointer to the buffer in which the value for the
 *   requested option is to be returned
 * @param[in,out] optlen The size, in bytes, of the buffer pointed to by the
 *   optval parameter
 * @return Error code (SOCKET_SUCCESS or SOCKET_ERROR)
 **/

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
   socklen_t *optlen)
{
   int_t ret;

   //Check the length of the option
   if(*optlen >= (socklen_t) sizeof(int_t))
   {
      //This option specifies whether the socket can be bound to an address
      //which is already in use
      if((socket->options & SOCKET_OPTION_REUSE_ADDR) != 0)
      {
         *optval = TRUE;
      }
      else
      {
         *optval = FALSE;
      }

      //Return the actual length of the option
      *optlen = sizeof(int_t);

      //Successful processing
      ret = SOCKET_SUCCESS;
   }
   else
   {
      //The option length is not valid
      socketSetErrnoCode(socket, EFAULT);
      ret = SOCKET_ERROR;
   }

   //Return status code
   return ret;
}


/**
 * @brief Get SO_TYPE option
 * @param[in] socket Handle referencing the socket
 * @param[out] optval A pointer to the buffer in which the value for the
 *   requested option is to be returned
 * @param[in,out] optlen The size, in bytes, of the buffer pointed to by the
 *   optval parameter
 * @return Error code (SOCKET_SUCCESS or SOCKET_ERROR)
 **/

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
   socklen_t *optlen)
{
   int_t ret;

   //Check the length of the option
   if(*optlen >= (socklen_t) sizeof(int_t))
   {
      //Return the type of the socket
      if(socket->type == SOCKET_TYPE_STREAM)
      {
         *optval = SOCK_STREAM;
      }
      else if(socket->type == SOCKET_TYPE_DGRAM)
      {
         *optval = SOCK_DGRAM;
      }
      else
      {
         *optval = SOCK_RAW;
      }

      //Return the actual length of the option
      *optlen = sizeof(int_t);

      //Successful processing
      ret = SOCKET_SUCCESS;
   }
   else
   {
      //The option length is not valid
      socketSetErrnoCode(socket, EFAULT);
      ret = SOCKET_ERROR;
   }

   //Return status code
   return ret;
}


/**
 * @brief Get SO_ERROR option
 * @param[in] socket Handle referencing the socket
 * @param[out] optval A pointer to the buffer in which the value for the
 *   requested option is to be returned
 * @param[in,out] optlen The size, in bytes, of the buffer pointed to by the
 *   optval parameter
 * @return Error code (SOCKET_SUCCESS or SOCKET_ERROR)
 **/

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
   socklen_t *optlen)
{
   int_t ret;

   //Check the length of the option
   if(*optlen >= (socklen_t) sizeof(int_t))
   {
      //Return the error code
      *optval = socket->errnoCode;
      //Return the actual length of the option
      *optlen = sizeof(int_t);

      //Clear error status
      socket->errnoCode = 0;

      //Successful processing
      ret = SOCKET_SUCCESS;
   }
   else
   {
      //The option length is not valid
      socketSetErrnoCode(socket, EFAULT);
      ret = SOCKET_ERROR;
   }

   //Return status code
   return ret;
}


/**
 * @brief Get SO_BROADCAST option
 * @param[in] socket Handle referencing the socket
 * @param[out] optval A pointer to the buffer in which the value for the
 *   requested option is to be returned
 * @param[in,out] optlen The size, in bytes, of the buffer pointed to by the
 *   optval parameter
 * @return Error code (SOCKET_SUCCESS or SOCKET_ERROR)
 **/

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
   socklen_t *optlen)
{
   int_t ret;

   //Check the length of the option
   if(*optlen >= (socklen_t) sizeof(int_t))
   {
      //This option specifies whether transmission and receipt of broadcast
      //messages are allowed
      if((socket->options & SOCKET_OPTION_BROADCAST) != 0)
      {
         *optval = TRUE;
      }
      else
      {
         *optval = FALSE;
      }

      //Return the actual length of the option
      *optlen = sizeof(int_t);

      //Successful processing
      ret = SOCKET_SUCCESS;
   }
   else
   {
      //The option length is not valid
      socketSetErrnoCode(socket, EFAULT);
      ret = SOCKET_ERROR;
   }

   //Return status code
   return ret;
}


/**
 * @brief Get SO_SNDTIMEO option
 * @param[in] socket Handle referencing the socket
 * @param[out] optval A pointer to the buffer in which the value for the
 *   requested option is to be returned
 * @param[in,out] optlen The size, in bytes, of the buffer pointed to by the
 *   optval parameter
 * @return Error code (SOCKET_SUCCESS or SOCKET_ERROR)
 **/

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
   socklen_t *optlen)
{
   int_t ret;

   //Check the length of the option
   if(*optlen >= (socklen_t) sizeof(struct timeval))
   {
      //Return the timeout value
      if(socket->timeout == INFINITE_DELAY)
      {
         optval->tv_sec = 0;
         optval->tv_usec = 0;
      }
      else
      {
         optval->tv_sec = socket->timeout / 1000;
         optval->tv_usec = (socket->timeout % 1000) * 1000;
      }

      //Return the actual length of the option
      *optlen = sizeof(struct timeval);
      //Successful processing
      ret = SOCKET_SUCCESS;
   }
   else
   {
      //The option length is not valid
      socketSetErrnoCode(socket, EFAULT);
      ret = SOCKET_ERROR;
   }

   //Return status code
   return ret;
}


/**
 * @brief Get SO_RCVTIMEO option
 * @param[in] socket Handle referencing the socket
 * @param[out] optval A pointer to the buffer in which the value for the
 *   requested option is to be returned
 * @param[in,out] optlen The size, in bytes, of the buffer pointed to by the
 *   optval parameter
 * @return Error code (SOCKET_SUCCESS or SOCKET_ERROR)
 **/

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
   socklen_t *optlen)
{
   int_t ret;

   //Check the length of the option
   if(*optlen >= (socklen_t) sizeof(struct timeval))
   {
      //Return the timeout value
      if(socket->timeout == INFINITE_DELAY)
      {
         optval->tv_sec = 0;
         optval->tv_usec = 0;
      }
      else
      {
         optval->tv_sec = socket->timeout / 1000;
         optval->tv_usec = (socket->timeout % 1000) * 1000;
      }

      //Return the actual length of the option
      *optlen = sizeof(struct timeval);
      //Successful processing
      ret = SOCKET_SUCCESS;
   }
   else
   {
      //The option length is not valid
      socketSetErrnoCode(socket, EFAULT);
      ret = SOCKET_ERROR;
   }

   //Return status code
   return ret;
}


/**
 * @brief Get SO_SNDBUF option
 * @param[in] socket Handle referencing the socket
 * @param[out] optval A pointer to the buffer in which the value for the
 *   requested option is to be returned
 * @param[in,out] optlen The size, in bytes, of the buffer pointed to by the
 *   optval parameter
 * @return Error code (SOCKET_SUCCESS or SOCKET_ERROR)
 **/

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
   socklen_t *optlen)
{
   int_t ret;

#if (TCP_SUPPORT == ENABLED)
   //Check the length of the option
   if(*optlen >= (socklen_t) sizeof(int_t))
   {
      //Return the size of the send buffer
      *optval = socket->txBufferSize;
      //Return the actual length of the option
      *optlen = sizeof(int_t);
      //Successful processing
      ret = SOCKET_SUCCESS;
   }
   else
   {
      //The option length is not valid
      socketSetErrnoCode(socket, EFAULT);
      ret = SOCKET_ERROR;
   }
#else
   //TCP is not supported
   socketSetErrnoCode(socket, ENOPROTOOPT);
   ret = SOCKET_ERROR;
#endif

   //Return status code
   return ret;
}


/**
 * @brief Get SO_RCVBUF option
 * @param[in] socket Handle referencing the socket
 * @param[out] optval A pointer to the buffer in which the value for the
 *   requested option is to be returned
 * @param[in,out] optlen The size, in bytes, of the buffer pointed to by the
 *   optval parameter
 * @return Error code (SOCKET_SUCCESS or SOCKET_ERROR)
 **/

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
   socklen_t *optlen)
{
   int_t ret;

#if (TCP_SUPPORT == ENABLED)
   //Check the length of the option
   if(*optlen >= (socklen_t) sizeof(int_t))
   {
      //Return the size of the receive buffer
      *optval = socket->rxBufferSize;
      //Return the actual length of the option
      *optlen = sizeof(int_t);
      //Successful processing
      ret = SOCKET_SUCCESS;
   }
   else
   {
      //The option length is not valid
      socketSetErrnoCode(socket, EFAULT);
      ret = SOCKET_ERROR;
   }
#else
   //TCP is not supported
   socketSetErrnoCode(socket, ENOPROTOOPT);
   ret = SOCKET_ERROR;
#endif

   //Return status code
   return ret;
}


/**
 * @brief Get SO_KEEPALIVE option
 * @param[in] socket Handle referencing the socket
 * @param[out] optval A pointer to the buffer in which the value for the
 *   requested option is to be returned
 * @param[in,out] optlen The size, in bytes, of the buffer pointed to by the
 *   optval parameter
 * @return Error code (SOCKET_SUCCESS or SOCKET_ERROR)
 **/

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
   socklen_t *optlen)
{
   int_t ret;

#if (TCP_SUPPORT == ENABLED && TCP_KEEP_ALIVE_SUPPORT == ENABLED)
   //Check the length of the option
   if(*optlen >= (socklen_t) sizeof(int_t))
   {
      //This option specifies whether TCP keep-alive is enabled
      *optval = socket->keepAliveEnabled;
      //Successful processing
      ret = SOCKET_SUCCESS;
   }
   else
   {
      //The option length is not valid
      socketSetErrnoCode(socket, EFAULT);
      ret = SOCKET_ERROR;
   }
#else
   //TCP keep-alive is not supported
   socketSetErrnoCode(socket, ENOPROTOOPT);
   ret = SOCKET_ERROR;
#endif

   //Return status code
   return ret;
}


/**
 * @brief Get SO_NO_CHECK option
 * @param[in] socket Handle referencing the socket
 * @param[out] optval A pointer to the buffer in which the value for the
 *   requested option is to be returned
 * @param[in,out] optlen The size, in bytes, of the buffer pointed to by the
 *   optval parameter
 * @return Error code (SOCKET_SUCCESS or SOCKET_ERROR)
 **/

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
   socklen_t *optlen)
{
   int_t ret;

#if (UDP_SUPPORT == ENABLED)
   //Check the length of the option
   if(*optlen >= (socklen_t) sizeof(int_t))
   {
      //This option allows UDP checksum generation to be bypassed
      if((socket->options & SOCKET_OPTION_UDP_NO_CHECKSUM) != 0)
      {
         *optval = TRUE;
      }
      else
      {
         *optval = FALSE;
      }

      //Return the actual length of the option
      *optlen = sizeof(int_t);

      //Successful processing
      ret = SOCKET_SUCCESS;
   }
   else
   {
      //The option length is not valid
      socketSetErrnoCode(socket, EFAULT);
      ret = SOCKET_ERROR;
   }
#else
   //IPv4 is not supported
   socketSetErrnoCode(socket, ENOPROTOOPT);
   ret = SOCKET_ERROR;
#endif

   //Return status code
   return ret;
}


/**
 * @brief Get IP_TOS option
 * @param[in] socket Handle referencing the socket
 * @param[out] optval A pointer to the buffer in which the value for the
 *   requested option is to be returned
 * @param[in,out] optlen The size, in bytes, of the buffer pointed to by the
 *   optval parameter
 * @return Error code (SOCKET_SUCCESS or SOCKET_ERROR)
 **/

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
   socklen_t *optlen)
{
   int_t ret;

#if (IPV4_SUPPORT == ENABLED)
   //Check the length of the option
   if(*optlen >= (socklen_t) sizeof(int_t))
   {
      //Return ToS value
      *optval = socket->tos;
      //Return the actual length of the option
      *optlen = sizeof(int_t);

      //Successful processing
      ret = SOCKET_SUCCESS;
   }
   else
   {
      //The option length is not valid
      socketSetErrnoCode(socket, EFAULT);
      ret = SOCKET_ERROR;
   }
#else
   //IPv4 is not supported
   socketSetErrnoCode(socket, ENOPROTOOPT);
   ret = SOCKET_ERROR;
#endif

   //Return status code
   return ret;
}


/**
 * @brief Get IP_TTL option
 * @param[in] socket Handle referencing the socket
 * @param[out] optval A pointer to the buffer in which the value for the
 *   requested option is to be returned
 * @param[in,out] optlen The size, in bytes, of the buffer pointed to by the
 *   optval parameter
 * @return Error code (SOCKET_SUCCESS or SOCKET_ERROR)
 **/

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
   socklen_t *optlen)
{
   int_t ret;

#if (IPV4_SUPPORT == ENABLED)
   //Check the length of the option
   if(*optlen >= (socklen_t) sizeof(int_t))
   {
      //Return TTL value
      *optval = socket->ttl;
      //Return the actual length of the option
      *optlen = sizeof(int_t);

      //Successful processing
      ret = SOCKET_SUCCESS;
   }
   else
   {
      //The option length is not valid
      socketSetErrnoCode(socket, EFAULT);
      ret = SOCKET_ERROR;
   }
#else
   //IPv4 is not supported
   socketSetErrnoCode(socket, ENOPROTOOPT);
   ret = SOCKET_ERROR;
#endif

   //Return status code
   return ret;
}


/**
 * @brief Get IP_MULTICAST_TTL option
 * @param[in] socket Handle referencing the socket
 * @param[out] optval A pointer to the buffer in which the value for the
 *   requested option is to be returned
 * @param[in,out] optlen The size, in bytes, of the buffer pointed to by the
 *   optval parameter
 * @return Error code (SOCKET_SUCCESS or SOCKET_ERROR)
 **/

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
   socklen_t *optlen)
{
   int_t ret;

#if (IPV4_SUPPORT == ENABLED)
   //Check the length of the option
   if(*optlen >= (socklen_t) sizeof(int_t))
   {
      //Return TTL value for multicast packets
      *optval = socket->multicastTtl;
      //Return the actual length of the option
      *optlen = sizeof(int_t);

      //Successful processing
      ret = SOCKET_SUCCESS;
   }
   else
   {
      //The option length is not valid
      socketSetErrnoCode(socket, EFAULT);
      ret = SOCKET_ERROR;
   }
#else
   //IPv4 is not supported
   socketSetErrnoCode(socket, ENOPROTOOPT);
   ret = SOCKET_ERROR;
#endif

   //Return status code
   return ret;
}


/**
 * @brief Get IP_MULTICAST_LOOP option
 * @param[in] socket Handle referencing the socket
 * @param[out] optval A pointer to the buffer in which the value for the
 *   requested option is to be returned
 * @param[in,out] optlen The size, in bytes, of the buffer pointed to by the
 *   optval parameter
 * @return Error code (SOCKET_SUCCESS or SOCKET_ERROR)
 **/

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
   socklen_t *optlen)
{
   int_t ret;

#if (IPV4_SUPPORT == ENABLED)
   //Check the length of the option
   if(*optlen >= (socklen_t) sizeof(int_t))
   {
      //For a socket that has joined one or more multicast groups, this option
      //controls whether it will receive a copy of outgoing packets sent to
      //those multicast groups
      if((socket->options & SOCKET_OPTION_IPV4_MULTICAST_LOOP) != 0)
      {
         *optval = TRUE;
      }
      else
      {
         *optval = FALSE;
      }

      //Return the actual length of the option
      *optlen = sizeof(int_t);

      //Successful processing
      ret = SOCKET_SUCCESS;
   }
   else
   {
      //The option length is not valid
      socketSetErrnoCode(socket, EFAULT);
      ret = SOCKET_ERROR;
   }
#else
   //IPv4 is not supported
   socketSetErrnoCode(socket, ENOPROTOOPT);
   ret = SOCKET_ERROR;
#endif

   //Return status code
   return ret;
}


/**
 * @brief Get IP_DONTFRAG option
 * @param[in] socket Handle referencing the socket
 * @param[out] optval A pointer to the buffer in which the value for the
 *   requested option is to be returned
 * @param[in,out] optlen The size, in bytes, of the buffer pointed to by the
 *   optval parameter
 * @return Error code (SOCKET_SUCCESS or SOCKET_ERROR)
 **/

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
   socklen_t *optlen)
{
   int_t ret;

#if (IPV4_SUPPORT == ENABLED)
   //Check the length of the option
   if(*optlen >= (socklen_t) sizeof(int_t))
   {
      //This option can be used to set the "don't fragment" flag on IP packets
      if((socket->options & SOCKET_OPTION_IPV4_DONT_FRAG) != 0)
      {
         *optval = TRUE;
      }
      else
      {
         *optval = FALSE;
      }

      //Return the actual length of the option
      *optlen = sizeof(int_t);

      //Successful processing
      ret = SOCKET_SUCCESS;
   }
   else
   {
      //The option length is not valid
      socketSetErrnoCode(socket, EFAULT);
      ret = SOCKET_ERROR;
   }
#else
   //IPv4 is not supported
   socketSetErrnoCode(socket, ENOPROTOOPT);
   ret = SOCKET_ERROR;
#endif

   //Return status code
   return ret;
}


/**
 * @brief Get IP_PKTINFO option
 * @param[in] socket Handle referencing the socket
 * @param[out] optval A pointer to the buffer in which the value for the
 *   requested option is to be returned
 * @param[in,out] optlen The size, in bytes, of the buffer pointed to by the
 *   optval parameter
 * @return Error code (SOCKET_SUCCESS or SOCKET_ERROR)
 **/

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
   socklen_t *optlen)
{
   int_t ret;

#if (IPV4_SUPPORT == ENABLED)
   //Check the length of the option
   if(*optlen >= (socklen_t) sizeof(int_t))
   {
      //This option allows an application to enable or disable the return of
      //packet information
      if((socket->options & SOCKET_OPTION_IPV4_PKT_INFO) != 0)
      {
         *optval = TRUE;
      }
      else
      {
         *optval = FALSE;
      }

      //Return the actual length of the option
      *optlen = sizeof(int_t);

      //Successful processing
      ret = SOCKET_SUCCESS;
   }
   else
   {
      //The option length is not valid
      socketSetErrnoCode(socket, EFAULT);
      ret = SOCKET_ERROR;
   }
#else
   //IPv4 is not supported
   socketSetErrnoCode(socket, ENOPROTOOPT);
   ret = SOCKET_ERROR;
#endif

   //Return status code
   return ret;
}


/**
 * @brief Get IP_RECVTOS option
 * @param[in] socket Handle referencing the socket
 * @param[out] optval A pointer to the buffer in which the value for the
 *   requested option is to be returned
 * @param[in,out] optlen The size, in bytes, of the buffer pointed to by the
 *   optval parameter
 * @return Error code (SOCKET_SUCCESS or SOCKET_ERROR)
 **/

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
   socklen_t *optlen)
{
   int_t ret;

#if (IPV4_SUPPORT == ENABLED)
   //Check the length of the option
   if(*optlen >= (socklen_t) sizeof(int_t))
   {
      //This option allows an application to enable or disable the return of
      //ToS header field on received datagrams
      if((socket->options & SOCKET_OPTION_IPV4_RECV_TOS) != 0)
      {
         *optval = TRUE;
      }
      else
      {
         *optval = FALSE;
      }

      //Return the actual length of the option
      *optlen = sizeof(int_t);

      //Successful processing
      ret = SOCKET_SUCCESS;
   }
   else
   {
      //The option length is not valid
      socketSetErrnoCode(socket, EFAULT);
      ret = SOCKET_ERROR;
   }
#else
   //IPv4 is not supported
   socketSetErrnoCode(socket, ENOPROTOOPT);
   ret = SOCKET_ERROR;
#endif

   //Return status code
   return ret;
}


/**
 * @brief Get IP_RECVTTL option
 * @param[in] socket Handle referencing the socket
 * @param[out] optval A pointer to the buffer in which the value for the
 *   requested option is to be returned
 * @param[in,out] optlen The size, in bytes, of the buffer pointed to by the
 *   optval parameter
 * @return Error code (SOCKET_SUCCESS or SOCKET_ERROR)
 **/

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
   socklen_t *optlen)
{
   int_t ret;

#if (IPV4_SUPPORT == ENABLED)
   //Check the length of the option
   if(*optlen >= (socklen_t) sizeof(int_t))
   {
      //This option allows an application to enable or disable the return of
      //TTL header field on received datagrams
      if((socket->options & SOCKET_OPTION_IPV4_RECV_TTL) != 0)
      {
         *optval = TRUE;
      }
      else
      {
         *optval = FALSE;
      }

      //Return the actual length of the option
      *optlen = sizeof(int_t);

      //Successful processing
      ret = SOCKET_SUCCESS;
   }
   else
   {
      //The option length is not valid
      socketSetErrnoCode(socket, EFAULT);
      ret = SOCKET_ERROR;
   }
#else
   //IPv4 is not supported
   socketSetErrnoCode(socket, ENOPROTOOPT);
   ret = SOCKET_ERROR;
#endif

   //Return status code
   return ret;
}


/**
 * @brief Get IPV6_TCLASS option
 * @param[in] socket Handle referencing the socket
 * @param[out] optval A pointer to the buffer in which the value for the
 *   requested option is to be returned
 * @param[in,out] optlen The size, in bytes, of the buffer pointed to by the
 *   optval parameter
 * @return Error code (SOCKET_SUCCESS or SOCKET_ERROR)
 **/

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
   socklen_t *optlen)
{
   int_t ret;

#if (IPV6_SUPPORT == ENABLED)
   //Check the length of the option
   if(*optlen >= (socklen_t) sizeof(int_t))
   {
      //Return Traffic Class value
      *optval = socket->tos;
      //Return the actual length of the option
      *optlen = sizeof(int_t);

      //Successful processing
      ret = SOCKET_SUCCESS;
   }
   else
   {
      //The option length is not valid
      socketSetErrnoCode(socket, EFAULT);
      ret = SOCKET_ERROR;
   }
#else
   //IPv6 is not supported
   socketSetErrnoCode(socket, ENOPROTOOPT);
   ret = SOCKET_ERROR;
#endif

   //Return status code
   return ret;
}


/**
 * @brief Get IPV6_UNICAST_HOPS option
 * @param[in] socket Handle referencing the socket
 * @param[out] optval A pointer to the buffer in which the value for the
 *   requested option is to be returned
 * @param[in,out] optlen The size, in bytes, of the buffer pointed to by the
 *   optval parameter
 * @return Error code (SOCKET_SUCCESS or SOCKET_ERROR)
 **/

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
   socklen_t *optlen)
{
   int_t ret;

#if (IPV6_SUPPORT == ENABLED)
   //Check the length of the option
   if(*optlen >= (socklen_t) sizeof(int_t))
   {
      //This option specifies the TTL value associated with an IPv6 socket
      //for unicast traffic
      *optval = socket->ttl;

      //Return the actual length of the option
      *optlen = sizeof(int_t);

      //Successful processing
      ret = SOCKET_SUCCESS;
   }
   else
   {
      //The option length is not valid
      socketSetErrnoCode(socket, EFAULT);
      ret = SOCKET_ERROR;
   }
#else
   //IPv6 is not supported
   socketSetErrnoCode(socket, ENOPROTOOPT);
   ret = SOCKET_ERROR;
#endif

   //Return status code
   return ret;
}


/**
 * @brief Get IPV6_MULTICAST_HOPS option
 * @param[in] socket Handle referencing the socket
 * @param[out] optval A pointer to the buffer in which the value for the
 *   requested option is to be returned
 * @param[in,out] optlen The size, in bytes, of the buffer pointed to by the
 *   optval parameter
 * @return Error code (SOCKET_SUCCESS or SOCKET_ERROR)
 **/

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
   socklen_t *optlen)
{
   int_t ret;

#if (IPV6_SUPPORT == ENABLED)
   //Check the length of the option
   if(*optlen >= (socklen_t) sizeof(int_t))
   {
      //This option specifies the TTL value associated with an IPv6 socket
      //for multicast traffic
      *optval = socket->multicastTtl;

      //Return the actual length of the option
      *optlen = sizeof(int_t);

      //Successful processing
      ret = SOCKET_SUCCESS;
   }
   else
   {
      //The option length is not valid
      socketSetErrnoCode(socket, EFAULT);
      ret = SOCKET_ERROR;
   }
#else
   //IPv6 is not supported
   socketSetErrnoCode(socket, ENOPROTOOPT);
   ret = SOCKET_ERROR;
#endif

   //Return status code
   return ret;
}


/**
 * @brief Get IPV6_MULTICAST_LOOP option
 * @param[in] socket Handle referencing the socket
 * @param[out] optval A pointer to the buffer in which the value for the
 *   requested option is to be returned
 * @param[in,out] optlen The size, in bytes, of the buffer pointed to by the
 *   optval parameter
 * @return Error code (SOCKET_SUCCESS or SOCKET_ERROR)
 **/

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
   socklen_t *optlen)
{
   int_t ret;

#if (IPV6_SUPPORT == ENABLED)
   //Check the length of the option
   if(*optlen >= (socklen_t) sizeof(int_t))
   {
      //For a socket that has joined one or more multicast groups, this option
      //controls whether it will receive a copy of outgoing packets sent to
      //those multicast groups
      if((socket->options & SOCKET_OPTION_IPV6_MULTICAST_LOOP) != 0)
      {
         *optval = TRUE;
      }
      else
      {
         *optval = FALSE;
      }

      //Return the actual length of the option
      *optlen = sizeof(int_t);

      //Successful processing
      ret = SOCKET_SUCCESS;
   }
   else
   {
      //The option length is not valid
      socketSetErrnoCode(socket, EFAULT);
      ret = SOCKET_ERROR;
   }
#else
   //IPv6 is not supported
   socketSetErrnoCode(socket, ENOPROTOOPT);
   ret = SOCKET_ERROR;
#endif

   //Return status code
   return ret;
}

/**
 * @brief Get IPV6_V6ONLY option
 * @param[in] socket Handle referencing the socket
 * @param[out] optval A pointer to the buffer in which the value for the
 *   requested option is to be returned
 * @param[in,out] optlen The size, in bytes, of the buffer pointed to by the
 *   optval parameter
 * @return Error code (SOCKET_SUCCESS or SOCKET_ERROR)
 **/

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
   socklen_t *optlen)
{
   int_t ret;

#if (IPV6_SUPPORT == ENABLED)
   //Check the length of the option
   if(*optlen >= (socklen_t) sizeof(int_t))
   {
      //This option indicates if a socket created for the AF_INET6 address
      //family is restricted to IPv6 communications only
      if((socket->options & SOCKET_OPTION_IPV6_ONLY) != 0)
      {
         *optval = TRUE;
      }
      else
      {
         *optval = FALSE;
      }

      //Return the actual length of the option
      *optlen = sizeof(int_t);

      //Successful processing
      ret = SOCKET_SUCCESS;
   }
   else
   {
      //The option length is not valid
      socketSetErrnoCode(socket, EFAULT);
      ret = SOCKET_ERROR;
   }
#else
   //IPv6 is not supported
   socketSetErrnoCode(socket, ENOPROTOOPT);
   ret = SOCKET_ERROR;
#endif

   //Return status code
   return ret;
}


/**
 * @brief Get IPV6_DONTFRAG option
 * @param[in] socket Handle referencing the socket
 * @param[out] optval A pointer to the buffer in which the value for the
 *   requested option is to be returned
 * @param[in,out] optlen The size, in bytes, of the buffer pointed to by the
 *   optval parameter
 * @return Error code (SOCKET_SUCCESS or SOCKET_ERROR)
 **/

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
   socklen_t *optlen)
{
   int_t ret;

#if (IPV6_SUPPORT == ENABLED)
   //Check the length of the option
   if(*optlen >= (socklen_t) sizeof(int_t))
   {
      //This option defines a mechanism to turn off the automatic inserting
      //of a fragment header for UDP and raw sockets (refer to RFC 3542,
      //section 11.2)
      if((socket->options & SOCKET_OPTION_IPV6_DONT_FRAG) != 0)
      {
         *optval = TRUE;
      }
      else
      {
         *optval = FALSE;
      }

      //Return the actual length of the option
      *optlen = sizeof(int_t);

      //Successful processing
      ret = SOCKET_SUCCESS;
   }
   else
   {
      //The option length is not valid
      socketSetErrnoCode(socket, EFAULT);
      ret = SOCKET_ERROR;
   }
#else
   //IPv6 is not supported
   socketSetErrnoCode(socket, ENOPROTOOPT);
   ret = SOCKET_ERROR;
#endif

   //Return status code
   return ret;
}


/**
 * @brief Get IPV6_PKTINFO option
 * @param[in] socket Handle referencing the socket
 * @param[out] optval A pointer to the buffer in which the value for the
 *   requested option is to be returned
 * @param[in,out] optlen The size, in bytes, of the buffer pointed to by the
 *   optval parameter
 * @return Error code (SOCKET_SUCCESS or SOCKET_ERROR)
 **/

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
   socklen_t *optlen)
{
   int_t ret;

#if (IPV6_SUPPORT == ENABLED)
   //Check the length of the option
   if(*optlen >= (socklen_t) sizeof(int_t))
   {
      //This option allows an application to enable or disable the return of
      //packet information
      if((socket->options & SOCKET_OPTION_IPV6_PKT_INFO) != 0)
      {
         *optval = TRUE;
      }
      else
      {
         *optval = FALSE;
      }

      //Return the actual length of the option
      *optlen = sizeof(int_t);

      //Successful processing
      ret = SOCKET_SUCCESS;
   }
   else
   {
      //The option length is not valid
      socketSetErrnoCode(socket, EFAULT);
      ret = SOCKET_ERROR;
   }
#else
   //IPv6 is not supported
   socketSetErrnoCode(socket, ENOPROTOOPT);
   ret = SOCKET_ERROR;
#endif

   //Return status code
   return ret;
}


/**
 * @brief Get IPV6_RECVTCLASS option
 * @param[in] socket Handle referencing the socket
 * @param[out] optval A pointer to the buffer in which the value for the
 *   requested option is to be returned
 * @param[in,out] optlen The size, in bytes, of the buffer pointed to by the
 *   optval parameter
 * @return Error code (SOCKET_SUCCESS or SOCKET_ERROR)
 **/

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
   socklen_t *optlen)
{
   int_t ret;

#if (IPV6_SUPPORT == ENABLED)
   //Check the length of the option
   if(*optlen >= (socklen_t) sizeof(int_t))
   {
      //This option allows an application to enable or disable the return of
      //Traffic Class header field on received datagrams
      if((socket->options & SOCKET_OPTION_IPV6_RECV_TRAFFIC_CLASS) != 0)
      {
         *optval = TRUE;
      }
      else
      {
         *optval = FALSE;
      }

      //Return the actual length of the option
      *optlen = sizeof(int_t);

      //Successful processing
      ret = SOCKET_SUCCESS;
   }
   else
   {
      //The option length is not valid
      socketSetErrnoCode(socket, EFAULT);
      ret = SOCKET_ERROR;
   }
#else
   //IPv6 is not supported
   socketSetErrnoCode(socket, ENOPROTOOPT);
   ret = SOCKET_ERROR;
#endif

   //Return status code
   return ret;
}


/**
 * @brief Get IPV6_RECVHOPLIMIT option
 * @param[in] socket Handle referencing the socket
 * @param[out] optval A pointer to the buffer in which the value for the
 *   requested option is to be returned
 * @param[in,out] optlen The size, in bytes, of the buffer pointed to by the
 *   optval parameter
 * @return Error code (SOCKET_SUCCESS or SOCKET_ERROR)
 **/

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
   socklen_t *optlen)
{
   int_t ret;

#if (IPV6_SUPPORT == ENABLED)
   //Check the length of the option
   if(*optlen >= (socklen_t) sizeof(int_t))
   {
      //This option allows an application to enable or disable the return of
      //Hop Limit header field on received datagrams
      if((socket->options & SOCKET_OPTION_IPV6_RECV_HOP_LIMIT) != 0)
      {
         *optval = TRUE;
      }
      else
      {
         *optval = FALSE;
      }

      //Return the actual length of the option
      *optlen = sizeof(int_t);

      //Successful processing
      ret = SOCKET_SUCCESS;
   }
   else
   {
      //The option length is not valid
      socketSetErrnoCode(socket, EFAULT);
      ret = SOCKET_ERROR;
   }
#else
   //IPv6 is not supported
   socketSetErrnoCode(socket, ENOPROTOOPT);
   ret = SOCKET_ERROR;
#endif

   //Return status code
   return ret;
}


/**
 * @brief Get TCP_NODELAY option
 * @param[in] socket Handle referencing the socket
 * @param[out] optval A pointer to the buffer in which the value for the
 *   requested option is to be returned
 * @param[in,out] optlen The size, in bytes, of the buffer pointed to by the
 *   optval parameter
 * @return Error code (SOCKET_SUCCESS or SOCKET_ERROR)
 **/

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
   socklen_t *optlen)
{
   int_t ret;

#if (TCP_SUPPORT == ENABLED)
   //Check the length of the option
   if(*optlen >= (socklen_t) sizeof(int_t))
   {
      //The option enables or disables the Nagle algorithm for TCP sockets
      if((socket->options & SOCKET_OPTION_TCP_NO_DELAY) != 0)
      {
         *optval = TRUE;
      }
      else
      {
         *optval = FALSE;
      }

      //Return the actual length of the option
      *optlen = sizeof(int_t);

      //Successful processing
      ret = SOCKET_SUCCESS;
   }
   else
   {
      //The option length is not valid
      socketSetErrnoCode(socket, EFAULT);
      ret = SOCKET_ERROR;
   }
#else
   //TCP is not supported
   socketSetErrnoCode(socket, ENOPROTOOPT);
   ret = SOCKET_ERROR;
#endif

   //Return status code
   return ret;
}


/**
 * @brief Get TCP_MAXSEG option
 * @param[in] socket Handle referencing the socket
 * @param[out] optval A pointer to the buffer in which the value for the
 *   requested option is to be returned
 * @param[in,out] optlen The size, in bytes, of the buffer pointed to by the
 *   optval parameter
 * @return Error code (SOCKET_SUCCESS or SOCKET_ERROR)
 **/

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
   socklen_t *optlen)
{
   int_t ret;

#if (TCP_SUPPORT == ENABLED)
   //Check the length of the option
   if(*optlen >= (socklen_t) sizeof(int_t))
   {
      //Get exclusive access
      netLock(socket->netContext);

      //Return the maximum segment size for outgoing TCP packets
      if(socket->state == TCP_STATE_CLOSED ||
         socket->state == TCP_STATE_LISTEN)
      {
         *optval = socket->mss;
      }
      else
      {
         *optval = socket->smss;
      }

      //Release exclusive access
      netUnlock(socket->netContext);

      //Successful processing
      ret = SOCKET_SUCCESS;
   }
   else
   {
      //The option length is not valid
      socketSetErrnoCode(socket, EFAULT);
      ret = SOCKET_ERROR;
   }
#else
   //TCP is not supported
   socketSetErrnoCode(socket, ENOPROTOOPT);
   ret = SOCKET_ERROR;
#endif

   //Return status code
   return ret;
}


/**
 * @brief Get TCP_KEEPIDLE option
 * @param[in] socket Handle referencing the socket
 * @param[out] optval A pointer to the buffer in which the value for the
 *   requested option is to be returned
 * @param[in,out] optlen The size, in bytes, of the buffer pointed to by the
 *   optval parameter
 * @return Error code (SOCKET_SUCCESS or SOCKET_ERROR)
 **/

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
   socklen_t *optlen)
{
   int_t ret;

#if (TCP_SUPPORT == ENABLED && TCP_KEEP_ALIVE_SUPPORT == ENABLED)
   //Check the length of the option
   if(*optlen >= (socklen_t) sizeof(int_t))
   {
      //Convert the time interval to seconds
      *optval = socket->keepAliveIdle / 1000;
      //Successful processing
      ret = SOCKET_SUCCESS;
   }
   else
   {
      //The option length is not valid
      socketSetErrnoCode(socket, EFAULT);
      ret = SOCKET_ERROR;
   }
#else
   //TCP keep-alive is not supported
   socketSetErrnoCode(socket, ENOPROTOOPT);
   ret = SOCKET_ERROR;
#endif

   //Return status code
   return ret;
}


/**
 * @brief Get TCP_KEEPINTVL option
 * @param[in] socket Handle referencing the socket
 * @param[out] optval A pointer to the buffer in which the value for the
 *   requested option is to be returned
 * @param[in,out] optlen The size, in bytes, of the buffer pointed to by the
 *   optval parameter
 * @return Error code (SOCKET_SUCCESS or SOCKET_ERROR)
 **/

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
   socklen_t *optlen)
{
   int_t ret;

#if (TCP_SUPPORT == ENABLED && TCP_KEEP_ALIVE_SUPPORT == ENABLED)
   //Check the length of the option
   if(*optlen >= (socklen_t) sizeof(int_t))
   {
      //Convert the time interval to seconds
      *optval = socket->keepAliveInterval / 1000;
      //Successful processing
      ret = SOCKET_SUCCESS;
   }
   else
   {
      //The option length is not valid
      socketSetErrnoCode(socket, EFAULT);
      ret = SOCKET_ERROR;
   }
#else
   //TCP keep-alive is not supported
   socketSetErrnoCode(socket, ENOPROTOOPT);
   ret = SOCKET_ERROR;
#endif


   //Return status code
   return ret;
}


/**
 * @brief Get TCP_KEEPCNT option
 * @param[in] socket Handle referencing the socket
 * @param[out] optval A pointer to the buffer in which the value for the
 *   requested option is to be returned
 * @param[in,out] optlen The size, in bytes, of the buffer pointed to by the
 *   optval parameter
 * @return Error code (SOCKET_SUCCESS or SOCKET_ERROR)
 **/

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
   socklen_t *optlen)
{
   int_t ret;

#if (TCP_SUPPORT == ENABLED && TCP_KEEP_ALIVE_SUPPORT == ENABLED)
   //Check the length of the option
   if(*optlen >= (socklen_t) sizeof(int_t))
   {
      //Return parameter value
      *optval = socket->keepAliveMaxProbes;
      //Successful processing
      ret = SOCKET_SUCCESS;
   }
   else
   {
      //The option length is not valid
      socketSetErrnoCode(socket, EFAULT);
      ret = SOCKET_ERROR;
   }
#else
   //TCP keep-alive is not supported
   socketSetErrnoCode(socket, ENOPROTOOPT);
   ret = SOCKET_ERROR;
#endif


   //Return status code
   return ret;
}

#endif
