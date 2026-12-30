/**
 * @file bsd_socket_misc.c
 * @brief Helper function for BSD socket API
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


/**
 * @brief Get first ancillary data header
 * @param[in] msg Pointer to the message header
 * @return Pointer to the first ancillary data header
 **/

/*@
   requires readable_message: msg == \null || \valid_read(msg);
   requires initialized_length: msg != \null ==> \initialized(&msg->msg_controllen);
   requires initialized_control: msg != \null && msg->msg_controllen >= sizeof(CMSGHDR) ==> \initialized(&msg->msg_control);
   //Retain the prior typed-header storage requirement on the reached cast.
   //The header's contents need not be initialized and are never read.
   requires control_storage: msg != \null && msg->msg_controllen >= sizeof(CMSGHDR) ==> msg->msg_control == \null || \valid_read((CMSGHDR *)msg->msg_control);
   terminates \true;
   exits \false;
   behavior null_message:
      assumes msg == \null;
      assigns \result \from indirect:msg;
      ensures \result == \null;
   behavior short_message:
      assumes msg != \null && msg->msg_controllen < sizeof(CMSGHDR);
      assigns \result \from indirect:msg,indirect:msg->msg_controllen;
      ensures \result == \null;
   behavior header_present:
      assumes msg != \null && msg->msg_controllen >= sizeof(CMSGHDR);
      assigns \result \from msg->msg_control,indirect:msg,indirect:msg->msg_controllen;
      ensures \result == (CMSGHDR *)msg->msg_control;
   complete behaviors;
   disjoint behaviors;
*/
struct cmsghdr *socketCmsgFirstHdr(struct msghdr *msg)
{
   CMSGHDR *first;

   //Initialize pointer
   first = NULL;

   //Check parameter
   if(msg != NULL)
   {
      //Check the length of the ancillary data buffer
      if(msg->msg_controllen >= sizeof(CMSGHDR))
      {
         //Point to the first ancillary data header
         first = (CMSGHDR *) msg->msg_control;
      }
   }

   //Return a pointer to the first ancillary data header
   return first;
}


/**
 * @brief Get next ancillary data header
 * @param[in] msg Pointer to the message header
 * @param[in] cmsg Pointer to the current ancillary data header
 * @return Pointer to the next ancillary data header
 **/

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \true;
   exits \false;
   assigns \nothing;
*/
struct cmsghdr *socketCmsgNextHdr(struct msghdr *msg, struct cmsghdr *cmsg)
{
   size_t n;
   size_t step;
   CMSGHDR *next;

   //Initialize pointer
   next = NULL;

   //Check parameters
   if(msg != NULL && cmsg != NULL)
   {
      //Valid ancillary data header?
      if(cmsg->cmsg_len >= sizeof(CMSGHDR) &&
         cmsg->cmsg_len <= msg->msg_controllen &&
         cmsg->cmsg_len <= SIZE_MAX - (sizeof(size_t) - 1))
      {
         //Check the aligned extent before forming the next header offset
         n = (uint8_t *) cmsg - (uint8_t *) msg->msg_control;
         step = CMSG_ALIGN(cmsg->cmsg_len);

         if(n <= msg->msg_controllen && step <= msg->msg_controllen - n)
         {
            n += step;
            if(sizeof(CMSGHDR) <= msg->msg_controllen - n)
            {
               next = (CMSGHDR *) ((uint8_t *) msg->msg_control + n);
            }
         }
      }
   }

   //Return a pointer to the next ancillary data header
   return next;
}


/**
 * @brief Initializes a descriptor set
 * @param[in] fds Pointer to a descriptor set
 **/

/*@
   requires valid: \valid(fds);
   assigns fds->fd_count;
   ensures empty: fds->fd_count == 0;
*/
void socketFdZero(fd_set *fds)
{
   //Reset the descriptor count
   fds->fd_count = 0;
}


/**
 * @brief Add a descriptor to an existing set
 * @param[in] fds Pointer to a descriptor set
 * @param[in] s Descriptor that identifies the socket to add
 **/

/*@
   requires valid: \valid(fds) && \initialized(&fds->fd_count);
   requires count: 0 <= fds->fd_count <= FD_SETSIZE;
   requires entries: \initialized(fds->fd_array + (0 .. fds->fd_count - 1));
   assigns fds->fd_count, fds->fd_array[0 .. FD_SETSIZE - 1];
   ensures count: 0 <= fds->fd_count <= FD_SETSIZE;
*/
void socketFdSet(fd_set *fds, int_t s)
{
   int_t i;

   //Loop through descriptors
   /*@
      loop invariant bounds: 0 <= i <= fds->fd_count <= FD_SETSIZE;
      loop invariant initialized: \initialized(&i);
      loop assigns i;
      loop variant fds->fd_count - i;
   */
   for(i = 0; i < fds->fd_count; i++)
   {
      //The specified descriptor is already set?
      if(fds->fd_array[i] == s)
      {
         return;
      }
   }

   //Ensure the descriptor set is not full
   if(i < FD_SETSIZE)
   {
      //The specified descriptor can be safely added
      fds->fd_array[i] = s;
      //Adjust the size of the descriptor set
      fds->fd_count++;
   }
}


/**
 * @brief Remove a descriptor from an existing set
 * @param[in] fds Pointer to a descriptor set
 * @param[in] s Descriptor that identifies the socket to remove
 **/

/*@
   requires valid: \valid(fds) && \initialized(&fds->fd_count);
   requires count: 0 <= fds->fd_count <= FD_SETSIZE;
   requires entries: \initialized(fds->fd_array + (0 .. fds->fd_count - 1));
   assigns fds->fd_count, fds->fd_array[0 .. FD_SETSIZE - 1];
   ensures count: 0 <= fds->fd_count <= FD_SETSIZE;
*/
void socketFdClr(fd_set *fds, int_t s)
{
   int_t i;
   int_t j;

   //Loop through descriptors
   /*@
      loop invariant bounds: 0 <= i <= fds->fd_count <= FD_SETSIZE;
      loop invariant initialized: \initialized(&i);
      loop assigns i;
      loop variant fds->fd_count - i;
   */
   for(i = 0; i < fds->fd_count; i++)
   {
      //Specified descriptor found?
      if(fds->fd_array[i] == s)
      {
         //Adjust the size of the descriptor set
         fds->fd_count--;

         //Remove the entry from the descriptor set
         /*@
            loop invariant bounds: 0 <= i <= j <= fds->fd_count < FD_SETSIZE;
            loop invariant initialized: \initialized(&j) &&
               \initialized(fds->fd_array + (0 .. fds->fd_count));
            loop assigns j, fds->fd_array[0 .. FD_SETSIZE - 1];
            loop variant fds->fd_count - j;
         */
         for(j = i; j < fds->fd_count; j++)
         {
            fds->fd_array[j] = fds->fd_array[j + 1];
         }

         //Return immediately
         return;
      }
   }
}


/**
 * @brief Check whether a descriptor is set
 * @param[in] fds Pointer to a descriptor set
 * @param[in] s Descriptor that identifies the socket to test
 * @return Nonzero if s is a member of the set. Otherwise, zero
 **/

/*@
   requires valid: \valid(fds) && \initialized(&fds->fd_count);
   requires count: 0 <= fds->fd_count <= FD_SETSIZE;
   requires entries: \initialized(fds->fd_array + (0 .. fds->fd_count - 1));
   assigns \nothing;
   ensures boolean: \result == FALSE || \result == TRUE;
*/
int_t socketFdIsSet(fd_set *fds, int_t s)
{
   int_t i;

   //Loop through descriptors
   /*@
      loop invariant bounds: 0 <= i <= fds->fd_count <= FD_SETSIZE;
      loop invariant initialized: \initialized(&i);
      loop assigns i;
      loop variant fds->fd_count - i;
   */
   for(i = 0; i < fds->fd_count; i++)
   {
      //Check whether the specified descriptor is set
      if(fds->fd_array[i] == s)
      {
         return TRUE;
      }
   }

   //The specified descriptor is not currently set
   return FALSE;
}


/**
 * @brief Set BSD error code
 * @param[in] socket Handle that identifies a socket
 * @param[in] errnoCode BSD error code
 **/

/*@
   requires socket: socket == \null || \valid(socket);
   assigns socket->errnoCode;
*/
void socketSetErrnoCode(Socket *socket, uint_t errnoCode)
{
   //Valid socket handle?
   if(socket != NULL)
   {
      //Save error code
      socket->errnoCode = errnoCode;
   }

   //Save the code of the last error
   BSD_SOCKET_SET_ERRNO(errnoCode);
}


/**
 * @brief Translate error code
 * @param[in] socket Handle that identifies a socket
 * @param[in] errorCode Error code
 **/

/*@
   requires socket: socket == \null || \valid(socket);
   assigns socket->errnoCode;
*/
void socketTranslateErrorCode(Socket *socket, error_t errorCode)
{
   uint_t errnoCode;

   //Translate error code
   switch(errorCode)
   {
   case NO_ERROR:
      errnoCode = 0;
      break;

   case ERROR_TIMEOUT:
      errnoCode = EWOULDBLOCK;
      break;

   case ERROR_INVALID_PARAMETER:
      errnoCode = EINVAL;
      break;

   case ERROR_CONNECTION_RESET:
      errnoCode = ECONNRESET;
      break;

   case ERROR_ALREADY_CONNECTED:
      errnoCode = EISCONN;
      break;

   case ERROR_NOT_CONNECTED:
      errnoCode = ENOTCONN;
      break;

   case ERROR_CONNECTION_CLOSING:
      errnoCode = ESHUTDOWN;
      break;

   case ERROR_CONNECTION_FAILED:
      errnoCode = ECONNREFUSED;
      break;

   case ERROR_MESSAGE_TOO_LONG:
      errnoCode = EMSGSIZE;
      break;

   case ERROR_OUT_OF_RESOURCES:
      errnoCode = ENOBUFS;
      break;

   default:
      errnoCode = EFAULT;
      break;
   }

   //Valid socket handle?
   if(socket != NULL)
   {
      //Save error code
      socket->errnoCode = errnoCode;
   }

   //Save the code of the last error
   BSD_SOCKET_SET_ERRNO(errnoCode);
}

#endif
