/**
 * @file ipv4_misc.c
 * @brief Helper functions for IPv4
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
#define TRACE_LEVEL IPV4_TRACE_LEVEL

//Dependencies
#include "core/net.h"
#include "ipv4/ipv4.h"
#include "ipv4/ipv4_misc.h"
#include "debug.h"

//Check TCP/IP stack configuration
#if (IPV4_SUPPORT == ENABLED)


/**
 * @brief Append a Router Alert option to an IPv4 packet
 * @param[in] buffer Multi-part buffer containing the payload
 * @param[in,out] offset Offset to the first payload byte
 * @return Error code
 **/

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \false;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t ipv4AddRouterAlertOption(NetBuffer *buffer, size_t *offset)
{
   error_t error;
   Ipv4RouterAlertOption *option;

   //Make sure there is sufficient space for the option
   if(*offset >= sizeof(Ipv4RouterAlertOption))
   {
      //Make room for the option
      *offset -= sizeof(Ipv4RouterAlertOption);
      //Point to the option
      option = netBufferAt(buffer, *offset, 0);

      //Format Router Alert option
      option->type = IPV4_OPTION_RTRALT;
      option->length = sizeof(Ipv4RouterAlertOption);
      option->value = HTONS(0);

      //Successful processing
      error = NO_ERROR;
   }
   else
   {
      //Report an error
      error = ERROR_INVALID_PARAMETER;
   }

   //Return status code
   return error;
}


/**
 * @brief Source IPv4 address filtering
 * @param[in] interface Underlying network interface
 * @param[in] ipAddr Source IPv4 address to be checked
 * @return Error code
 **/

/*@
   requires \valid_read(interface);
   requires interface != \null ==> (\forall integer k; 0 <= k < IPV4_ADDR_LIST_SIZE ==> \initialized(&interface->ipv4Context.addrList[k].state));
   requires interface != \null ==> (\forall integer k; 0 <= k < IPV4_ADDR_LIST_SIZE ==> \initialized(&interface->ipv4Context.addrList[k].addr));
   requires interface != \null ==> (\forall integer k; 0 <= k < IPV4_ADDR_LIST_SIZE ==> \initialized(&interface->ipv4Context.addrList[k].subnetMask));
   assigns \nothing;
*/
error_t ipv4CheckSourceAddr(NetInterface *interface, Ipv4Addr ipAddr)
{
   //Broadcast and multicast addresses must not be used as source address
   //(refer to RFC 1122, section 3.2.1.3)
   if(ipv4IsBroadcastAddr(interface, ipAddr) || ipv4IsMulticastAddr(ipAddr))
   {
      //Debug message
      TRACE_WARNING("Wrong source IPv4 address!\r\n");
      //The source address not is acceptable
      return ERROR_INVALID_ADDRESS;
   }

   //The source address is acceptable
   return NO_ERROR;
}


/**
 * @brief Destination IPv4 address filtering
 * @param[in] interface Underlying network interface
 * @param[in] ipAddr Destination IPv4 address to be checked
 * @return Error code
 **/

/*@
   requires \valid_read(interface);
   requires interface != \null ==> (\forall integer k; 0 <= k < IPV4_ADDR_LIST_SIZE ==> \initialized(&interface->ipv4Context.addrList[k].state));
   requires interface != \null ==> (\forall integer k; 0 <= k < IPV4_ADDR_LIST_SIZE ==> \initialized(&interface->ipv4Context.addrList[k].addr));
   requires interface != \null ==> (\forall integer k; 0 <= k < IPV4_ADDR_LIST_SIZE ==> \initialized(&interface->ipv4Context.addrList[k].subnetMask));
   terminates \true;
   assigns \nothing;
*/
error_t ipv4CheckDestAddr(NetInterface *interface, Ipv4Addr ipAddr)
{
   error_t error;
   uint_t i;

   //Filter out any invalid addresses
   error = ERROR_INVALID_ADDRESS;

   //Broadcast address?
   if(ipv4IsBroadcastAddr(interface, ipAddr))
   {
      //Always accept broadcast address
      error = NO_ERROR;
   }
   else
   {
      //Loop through the list of IPv4 addresses assigned to the interface
      /*@
         loop invariant 0 <= i <= IPV4_ADDR_LIST_SIZE;
         loop assigns i, error;
         loop variant IPV4_ADDR_LIST_SIZE - i;
      */
      for(i = 0; i < IPV4_ADDR_LIST_SIZE; i++)
      {
         Ipv4AddrEntry *entry;

         //Point to the current entry
         entry = &interface->ipv4Context.addrList[i];

         //Valid entry?
         if(entry->state != IPV4_ADDR_STATE_INVALID)
         {
            //Check whether the destination address matches a valid unicast
            //address assigned to the interface
            if(entry->addr == ipAddr)
            {
               //The destination address is acceptable
               error = NO_ERROR;
               //We are done
               break;
            }
         }
      }
   }

   //Return status code
   return error;
}


/**
 * @brief IPv4 source address selection
 *
 * This function selects the source address and the relevant network interface
 * to be used in order to join the specified destination address
 *
 * @param[in] context Pointer to the TCP/IP stack context
 * @param[in,out] interface A pointer to a valid network interface may be provided as
 *   a hint. The function returns a pointer identifying the interface to be used
 * @param[in] destAddr Destination IPv4 address
 * @param[out] srcAddr Local IPv4 address to be used
 * @return Error code
 **/

/*@
   requires \valid_read(context);
   requires \initialized(&context->numInterfaces) && \initialized(&context->interfaces);
   requires \valid_read(context->interfaces + (0 .. context->numInterfaces - 1));
   requires \valid(interface) && \initialized(interface);
   requires *interface == \null || \valid_read(*interface);
   requires \valid(srcAddr);
   requires \separated(interface, srcAddr, context, context->interfaces + (0 .. context->numInterfaces - 1));
   requires \forall integer k; 0 <= k < context->numInterfaces ==>
      \initialized(&context->interfaces[k].linkState);
   requires \forall integer k, l; 0 <= k < context->numInterfaces && 0 <= l < IPV4_ADDR_LIST_SIZE ==>
      \initialized(&context->interfaces[k].ipv4Context.addrList[l]);
   terminates \true;
   assigns *interface, *srcAddr;
*/
error_t ipv4SelectSourceAddr(NetContext *context, NetInterface **interface,
   Ipv4Addr destAddr, Ipv4Addr *srcAddr)
{
   error_t error;
   uint_t i;
   uint_t j;
   NetInterface *currentInterface;
   NetInterface *bestInterface;
   Ipv4AddrEntry *currentAddr;
   Ipv4AddrEntry *bestAddr;

   //Initialize variables
   bestInterface = NULL;
   bestAddr = NULL;

   //Loop through network interfaces
   /*@ loop invariant 0 <= i <= context->numInterfaces;
       loop invariant bestAddr == \null || (\valid_read(bestAddr) && \initialized(bestAddr));
       loop assigns i, j, currentInterface, bestInterface, currentAddr, bestAddr;
       loop variant context->numInterfaces - i;
   */
   for(i = 0; i < context->numInterfaces; i++)
   {
      //Point to the current interface
      currentInterface = &context->interfaces[i];

      //A network interface may be provided as a hint
      if(*interface != currentInterface && *interface != NULL)
      {
         //Select the next interface in the list
         continue;
      }

      //Check link state
      if(!currentInterface->linkState)
      {
         //Select the next interface in the list
         continue;
      }

      //A sort of the candidate source addresses is being performed
      /*@ loop invariant 0 <= j <= IPV4_ADDR_LIST_SIZE;
          loop invariant bestAddr == \null || (\valid_read(bestAddr) && \initialized(bestAddr));
          loop assigns j, bestInterface, currentAddr, bestAddr;
          loop variant IPV4_ADDR_LIST_SIZE - j;
      */
      for(j = 0; j < IPV4_ADDR_LIST_SIZE; j++)
      {
         //Point to the current entry
         currentAddr = &currentInterface->ipv4Context.addrList[j];

         //Check the state of the address
         if(currentAddr->state == IPV4_ADDR_STATE_VALID)
         {
            //Select the first address as default
            if(bestAddr == NULL)
            {
               //Give the current source address the higher precedence
               bestInterface = currentInterface;
               bestAddr = currentAddr;

               //Select the next address in the list
               continue;
            }

            //Prefer same address
            if(bestAddr->addr == destAddr)
            {
               //Select the next address in the list
               continue;
            }
            else if(currentAddr->addr == destAddr)
            {
               //Give the current source address the higher precedence
               bestInterface = currentInterface;
               bestAddr = currentAddr;

               //Select the next address in the list
               continue;
            }

            //Check whether the destination address matches the default gateway
            if(bestAddr->defaultGateway == destAddr)
            {
               //Select the next address in the list
               continue;
            }
            else if(currentAddr->defaultGateway == destAddr)
            {
               //Give the current source address the higher precedence
               bestInterface = currentInterface;
               bestAddr = currentAddr;

               //Select the next address in the list
               continue;
            }

            //Prefer appropriate scope
            if(ipv4GetAddrScope(currentAddr->addr) < ipv4GetAddrScope(bestAddr->addr))
            {
               if(ipv4GetAddrScope(currentAddr->addr) >= ipv4GetAddrScope(destAddr))
               {
                  //Give the current source address the higher precedence
                  bestInterface = currentInterface;
                  bestAddr = currentAddr;
               }

               //Select the next address in the list
               continue;
            }
            else if(ipv4GetAddrScope(bestAddr->addr) < ipv4GetAddrScope(currentAddr->addr))
            {
               if(ipv4GetAddrScope(bestAddr->addr) < ipv4GetAddrScope(destAddr))
               {
                  //Give the current source address the higher precedence
                  bestInterface = currentInterface;
                  bestAddr = currentAddr;
               }

               //Select the next address in the list
               continue;
            }

            //If the destination address lies on one of the subnets to which
            //the host is directly connected, the corresponding source address
            //may be chosen (refer to RFC 1122, section 3.3.4.3)
            if(ipv4IsOnSubnet(bestAddr, destAddr))
            {
               if(ipv4IsOnSubnet(currentAddr, destAddr))
               {
                  //Use longest subnet mask
                  if(ipv4GetPrefixLength(currentAddr->subnetMask) >
                     ipv4GetPrefixLength(bestAddr->subnetMask))
                  {
                     //Give the current source address the higher precedence
                     bestInterface = currentInterface;
                     bestAddr = currentAddr;
                  }
               }

               //Select the next address in the list
               continue;
            }
            else
            {
               if(ipv4IsOnSubnet(currentAddr, destAddr))
               {
                  //Give the current source address the higher precedence
                  bestInterface = currentInterface;
                  bestAddr = currentAddr;

                  //Select the next address in the list
                  continue;
               }
            }

            //The default gateways may be consulted. If these gateways are
            //assigned to different interfaces, the interface corresponding
            //to the gateway with the highest preference may be chosen
            if(bestAddr->defaultGateway != IPV4_UNSPECIFIED_ADDR)
            {
               //Select the next address in the list
               continue;
            }
            else if(currentAddr->defaultGateway != IPV4_UNSPECIFIED_ADDR)
            {
               //Give the current source address the higher precedence
               bestInterface = currentInterface;
               bestAddr = currentAddr;

               //Select the next address in the list
               continue;
            }
         }
      }
   }

   //Valid source address?
   if(bestAddr != NULL)
   {
      //Return the out-going interface and the source address to be used
      *interface = bestInterface;
      *srcAddr = bestAddr->addr;

      //Successful source address selection
      error = NO_ERROR;
   }
   else
   {
      //Report an error
      error = ERROR_NO_ADDRESS;
   }

   //Return status code
   return error;
}


/**
 * @brief Default gateway selection
 * @param[in] interface Underlying network interface
 * @param[in] srcAddr Source IPv4 address
 * @param[out] defaultGatewayAddr IPv4 address of the gateway
 * @return Error code
 **/

/*@
   requires \valid_read(interface);
   requires \valid(defaultGatewayAddr);
   requires \forall integer k; 0 <= k < IPV4_ADDR_LIST_SIZE ==> \initialized(&interface->ipv4Context.addrList[k].state);
   requires \forall integer k; 0 <= k < IPV4_ADDR_LIST_SIZE ==> \initialized(&interface->ipv4Context.addrList[k].addr);
   requires \forall integer k; 0 <= k < IPV4_ADDR_LIST_SIZE ==> \initialized(&interface->ipv4Context.addrList[k].defaultGateway);
   terminates \true;
   assigns *defaultGatewayAddr;
*/
error_t ipv4SelectDefaultGateway(NetInterface *interface, Ipv4Addr srcAddr,
   Ipv4Addr *defaultGatewayAddr)
{
   uint_t i;
   Ipv4AddrEntry *entry;

   //Loop through the list of default gateways
   /*@
      loop invariant 0 <= i <= IPV4_ADDR_LIST_SIZE;
      loop assigns i, entry;
      loop variant IPV4_ADDR_LIST_SIZE - i;
   */
   for(i = 0; i < IPV4_ADDR_LIST_SIZE; i++)
   {
      //Point to the current entry
      entry = &interface->ipv4Context.addrList[i];

      //Check whether the gateway address is valid
      if(entry->state == IPV4_ADDR_STATE_VALID &&
         entry->defaultGateway != IPV4_UNSPECIFIED_ADDR)
      {
         //Under the strong ES model, the source address is included as a
         //parameter in order to select a gateway that is directly reachable
         //on the corresponding physical interface (refer to RFC 1122,
         //section 3.3.4.2)
         if(entry->addr == srcAddr)
         {
            //Return the IPv4 address of the default gateway
            *defaultGatewayAddr = entry->defaultGateway;
            //Successful default gateway selection
            return NO_ERROR;
         }
      }
   }

   //No default gateway found
   return ERROR_NO_ROUTE;
}


/**
 * @brief Check whether a valid IPv4 address has been assigned to the interface
 * @param[in] interface Underlying network interface
 * @return TRUE if a valid IPv4 address has been assigned, else FALSE
 **/

/*@
   requires \valid_read(interface);
   requires \forall integer k; 0 <= k < IPV4_ADDR_LIST_SIZE ==> \initialized(&interface->ipv4Context.addrList[k].state);
   terminates \true;
   exits \false;
   assigns \result \from indirect:interface,indirect:interface->ipv4Context.addrList[0 .. IPV4_ADDR_LIST_SIZE-1].state;
   ensures \result == ((\exists integer k; 0 <= k < IPV4_ADDR_LIST_SIZE && interface->ipv4Context.addrList[k].state == IPV4_ADDR_STATE_VALID) ? TRUE : FALSE);
*/
bool_t ipv4IsHostAddrValid(NetInterface *interface)
{
   uint_t i;
   bool_t flag;
   Ipv4AddrEntry *entry;

   //Initialize flag
   flag = FALSE;

   //Loop through the list of IPv4 addresses assigned to the interface
   /*@
      loop invariant bounds: 0 <= i <= IPV4_ADDR_LIST_SIZE;
      loop invariant exact_prefix: flag == ((\exists integer k; 0 <= k < i && interface->ipv4Context.addrList[k].state == IPV4_ADDR_STATE_VALID) ? TRUE : FALSE);
      loop assigns i,flag,entry;
      loop variant IPV4_ADDR_LIST_SIZE-i;
   */
   for(i = 0; i < IPV4_ADDR_LIST_SIZE; i++)
   {
      //Point to the current entry
      entry = &interface->ipv4Context.addrList[i];

      //Valid entry?
      if(entry->state == IPV4_ADDR_STATE_VALID)
      {
         flag = TRUE;
      }
   }

   //Return TRUE if a valid IPv4 address has been assigned to the interface
   return flag;
}


/**
 * @brief Check whether an IPv4 address is on-link
 * @param[in] interface Underlying network interface
 * @param[in] ipAddr IPv4 address to be checked
 * @return TRUE if the IPv4 address is on-link, else FALSE
 **/

/*@
   requires \valid_read(interface);
   requires (\forall integer k; 0 <= k < IPV4_ADDR_LIST_SIZE && (\forall integer j; 0 <= j < k ==> !(interface->ipv4Context.addrList[j].state != IPV4_ADDR_STATE_INVALID && ipv4IsOnSubnet(&interface->ipv4Context.addrList[j],ipAddr))) ==> \initialized(&interface->ipv4Context.addrList[k].state));
   requires (\forall integer k; 0 <= k < IPV4_ADDR_LIST_SIZE && (\forall integer j; 0 <= j < k ==> !(interface->ipv4Context.addrList[j].state != IPV4_ADDR_STATE_INVALID && ipv4IsOnSubnet(&interface->ipv4Context.addrList[j],ipAddr))) && interface->ipv4Context.addrList[k].state != IPV4_ADDR_STATE_INVALID ==> \initialized(&interface->ipv4Context.addrList[k].addr) && \initialized(&interface->ipv4Context.addrList[k].subnetMask));
   terminates \true;
   exits \false;
   assigns \result \from indirect:interface,indirect:ipAddr,indirect:interface->ipv4Context.addrList[0 .. IPV4_ADDR_LIST_SIZE-1].state,indirect:interface->ipv4Context.addrList[0 .. IPV4_ADDR_LIST_SIZE-1].addr,indirect:interface->ipv4Context.addrList[0 .. IPV4_ADDR_LIST_SIZE-1].subnetMask;
   ensures \result == ((\exists integer k; 0 <= k < IPV4_ADDR_LIST_SIZE && (interface->ipv4Context.addrList[k].state != IPV4_ADDR_STATE_INVALID && ipv4IsOnSubnet(&interface->ipv4Context.addrList[k],ipAddr))) ? TRUE : FALSE);
*/
bool_t ipv4IsOnLink(NetInterface *interface, Ipv4Addr ipAddr)
{
   uint_t i;
   bool_t flag;
   Ipv4AddrEntry *entry;

   //Initialize flag
   flag = FALSE;

   //Loop through the list of IPv4 addresses assigned to the interface
   /*@
      loop invariant bounds: 0 <= i <= IPV4_ADDR_LIST_SIZE;
      loop invariant exact_prefix: flag == ((\exists integer k; 0 <= k < i && (interface->ipv4Context.addrList[k].state != IPV4_ADDR_STATE_INVALID && ipv4IsOnSubnet(&interface->ipv4Context.addrList[k],ipAddr))) ? TRUE : FALSE);
      loop assigns i,flag,entry;
      loop variant IPV4_ADDR_LIST_SIZE-i;
   */
   for(i = 0; i < IPV4_ADDR_LIST_SIZE && !flag; i++)
   {
      //Point to the current entry
      entry = &interface->ipv4Context.addrList[i];

      //Valid entry?
      if(entry->state != IPV4_ADDR_STATE_INVALID)
      {
         //Check whether the specified IPv4 address belongs to the same subnet
         if(ipv4IsOnSubnet(entry, ipAddr))
         {
            flag = TRUE;
         }
      }
   }

   //Return TRUE if the specified IPv4 address is on-link
   return flag;
}


/**
 * @brief Check whether an IPv4 address is a broadcast address
 * @param[in] interface Underlying network interface
 * @param[in] ipAddr IPv4 address to be checked
 * @return TRUE if the IPv4 address is a broadcast address, else FALSE
 **/

/*@
   requires ipAddr != IPV4_BROADCAST_ADDR ==> \valid_read(interface);
   requires ipAddr != IPV4_BROADCAST_ADDR ==> (\forall integer k; 0 <= k < IPV4_ADDR_LIST_SIZE && (\forall integer j; 0 <= j < k ==> !(interface->ipv4Context.addrList[j].state != IPV4_ADDR_STATE_INVALID && ipv4IsOnSubnet(&interface->ipv4Context.addrList[j],ipAddr) && interface->ipv4Context.addrList[j].subnetMask != IPV4_BROADCAST_ADDR && (ipAddr | interface->ipv4Context.addrList[j].subnetMask) == IPV4_BROADCAST_ADDR)) ==> \initialized(&interface->ipv4Context.addrList[k].state));
   requires ipAddr != IPV4_BROADCAST_ADDR ==> (\forall integer k; 0 <= k < IPV4_ADDR_LIST_SIZE && (\forall integer j; 0 <= j < k ==> !(interface->ipv4Context.addrList[j].state != IPV4_ADDR_STATE_INVALID && ipv4IsOnSubnet(&interface->ipv4Context.addrList[j],ipAddr) && interface->ipv4Context.addrList[j].subnetMask != IPV4_BROADCAST_ADDR && (ipAddr | interface->ipv4Context.addrList[j].subnetMask) == IPV4_BROADCAST_ADDR)) && interface->ipv4Context.addrList[k].state != IPV4_ADDR_STATE_INVALID ==> \initialized(&interface->ipv4Context.addrList[k].addr) && \initialized(&interface->ipv4Context.addrList[k].subnetMask));
   terminates \true;
   exits \false;
   behavior global:
      assumes ipAddr == IPV4_BROADCAST_ADDR;
      assigns \result \from indirect:ipAddr;
      ensures \result == TRUE;
   behavior table:
      assumes ipAddr != IPV4_BROADCAST_ADDR;
   assigns \result \from indirect:interface,indirect:ipAddr,indirect:interface->ipv4Context.addrList[0 .. IPV4_ADDR_LIST_SIZE-1].state,indirect:interface->ipv4Context.addrList[0 .. IPV4_ADDR_LIST_SIZE-1].addr,indirect:interface->ipv4Context.addrList[0 .. IPV4_ADDR_LIST_SIZE-1].subnetMask;
   ensures \result == ((\exists integer k; 0 <= k < IPV4_ADDR_LIST_SIZE && (interface->ipv4Context.addrList[k].state != IPV4_ADDR_STATE_INVALID && ipv4IsOnSubnet(&interface->ipv4Context.addrList[k],ipAddr) && interface->ipv4Context.addrList[k].subnetMask != IPV4_BROADCAST_ADDR && (ipAddr | interface->ipv4Context.addrList[k].subnetMask) == IPV4_BROADCAST_ADDR)) ? TRUE : FALSE);
   complete behaviors;
   disjoint behaviors;
*/
bool_t ipv4IsBroadcastAddr(NetInterface *interface, Ipv4Addr ipAddr)
{
   uint_t i;
   bool_t flag;
   Ipv4AddrEntry *entry;

   //Initialize flag
   flag = FALSE;

   //Check whether the specified IPv4 address is the broadcast address
   if(ipAddr == IPV4_BROADCAST_ADDR)
   {
      flag = TRUE;
   }
   else
   {
      //Loop through the list of IPv4 addresses assigned to the interface
      /*@
      loop invariant bounds: 0 <= i <= IPV4_ADDR_LIST_SIZE;
      loop invariant exact_prefix: flag == ((\exists integer k; 0 <= k < i && (interface->ipv4Context.addrList[k].state != IPV4_ADDR_STATE_INVALID && ipv4IsOnSubnet(&interface->ipv4Context.addrList[k],ipAddr) && interface->ipv4Context.addrList[k].subnetMask != IPV4_BROADCAST_ADDR && (ipAddr | interface->ipv4Context.addrList[k].subnetMask) == IPV4_BROADCAST_ADDR)) ? TRUE : FALSE);
      loop assigns i,flag,entry;
      loop variant IPV4_ADDR_LIST_SIZE-i;
   */
      for(i = 0; i < IPV4_ADDR_LIST_SIZE && !flag; i++)
      {
         //Point to the current entry
         entry = &interface->ipv4Context.addrList[i];

         //Valid entry?
         if(entry->state != IPV4_ADDR_STATE_INVALID)
         {
            //Check whether the specified IPv4 address belongs to the same subnet
            if(ipv4IsOnSubnet(entry, ipAddr))
            {
               //Make sure the subnet mask is not 255.255.255.255
               if(entry->subnetMask != IPV4_BROADCAST_ADDR)
               {
                  //Directed broadcast address?
                  if((ipAddr | entry->subnetMask) == IPV4_BROADCAST_ADDR)
                  {
                     flag = TRUE;
                  }
               }
            }
         }
      }
   }

   //Return TRUE if the specified IPv4 address is a broadcast address
   return flag;
}


/**
 * @brief Check whether an IPv4 address is a tentative address
 * @param[in] interface Underlying network interface
 * @param[in] ipAddr IPv4 address to be checked
 * @return TRUE if the IPv4 address is a tentative address, else FALSE
 **/

/*@
   requires \valid_read(interface);
   requires \forall integer k; 0 <= k < IPV4_ADDR_LIST_SIZE && (\forall integer j; 0 <= j < k ==> interface->ipv4Context.addrList[j].state != IPV4_ADDR_STATE_TENTATIVE || interface->ipv4Context.addrList[j].addr != ipAddr) ==> \initialized(&interface->ipv4Context.addrList[k].state);
   requires \forall integer k; 0 <= k < IPV4_ADDR_LIST_SIZE && (\forall integer j; 0 <= j < k ==> interface->ipv4Context.addrList[j].state != IPV4_ADDR_STATE_TENTATIVE || interface->ipv4Context.addrList[j].addr != ipAddr) && interface->ipv4Context.addrList[k].state == IPV4_ADDR_STATE_TENTATIVE ==> \initialized(&interface->ipv4Context.addrList[k].addr);
   terminates \true;
   exits \false;
   assigns \result \from indirect:interface,indirect:ipAddr,
      indirect:interface->ipv4Context.addrList[0 .. IPV4_ADDR_LIST_SIZE-1].state,
      indirect:interface->ipv4Context.addrList[0 .. IPV4_ADDR_LIST_SIZE-1].addr;
   ensures \result == ((\exists integer k; 0 <= k < IPV4_ADDR_LIST_SIZE && interface->ipv4Context.addrList[k].state == IPV4_ADDR_STATE_TENTATIVE && interface->ipv4Context.addrList[k].addr == ipAddr) ? TRUE : FALSE);
*/
bool_t ipv4IsTentativeAddr(NetInterface *interface, Ipv4Addr ipAddr)
{
   uint_t i;
   bool_t flag;
   Ipv4AddrEntry *entry;

   //Initialize flag
   flag = FALSE;

   //Loop through the list of IPv4 addresses assigned to the interface
   /*@
      loop invariant bounds: 0 <= i <= IPV4_ADDR_LIST_SIZE;
      loop invariant exact_prefix: flag == ((\exists integer k; 0 <= k < i && interface->ipv4Context.addrList[k].state == IPV4_ADDR_STATE_TENTATIVE && interface->ipv4Context.addrList[k].addr == ipAddr) ? TRUE : FALSE);
      loop assigns i,flag,entry;
      loop variant IPV4_ADDR_LIST_SIZE-i;
   */
   for(i = 0; i < IPV4_ADDR_LIST_SIZE && !flag; i++)
   {
      //Point to the current entry
      entry = &interface->ipv4Context.addrList[i];

      //Tentative address?
      if(entry->state == IPV4_ADDR_STATE_TENTATIVE)
      {
         //Check whether the specified address matches a valid unicast
         //address assigned to the interface
         if(entry->addr == ipAddr)
         {
            flag = TRUE;
         }
      }
   }

   //Return TRUE if the specified IPv4 address is a tentative address
   return flag;
}


/**
 * @brief Check whether the specified IPv4 is assigned to the host
 * @param[in] context Pointer to the TCP/IP stack context
 * @param[in] ipAddr IPv4 address to be checked
 * @return TRUE if the IPv4 address matches any address assigned to the host,
 *   else FALSE
 **/

/*@
   requires !ipv4IsLoopbackAddr(ipAddr) ==> \valid_read(context);
   requires !ipv4IsLoopbackAddr(ipAddr) ==> \initialized(&context->numInterfaces);
   requires !ipv4IsLoopbackAddr(ipAddr) && context->numInterfaces > 0 ==> \initialized(&context->interfaces);
   requires !ipv4IsLoopbackAddr(ipAddr) && context->numInterfaces > 0 ==> \valid_read(context->interfaces + (0 .. context->numInterfaces-1));
   requires !ipv4IsLoopbackAddr(ipAddr) ==> (\forall integer k,l; 0 <= k < context->numInterfaces && 0 <= l < IPV4_ADDR_LIST_SIZE && (\forall integer a,c; 0 <= a <= k && 0 <= c < IPV4_ADDR_LIST_SIZE && (a < k || c < l) ==> context->interfaces[a].ipv4Context.addrList[c].state != IPV4_ADDR_STATE_VALID || context->interfaces[a].ipv4Context.addrList[c].addr != ipAddr) ==> \initialized(&context->interfaces[k].ipv4Context.addrList[l].state));
   requires !ipv4IsLoopbackAddr(ipAddr) ==> (\forall integer k,l; 0 <= k < context->numInterfaces && 0 <= l < IPV4_ADDR_LIST_SIZE && (\forall integer a,c; 0 <= a <= k && 0 <= c < IPV4_ADDR_LIST_SIZE && (a < k || c < l) ==> context->interfaces[a].ipv4Context.addrList[c].state != IPV4_ADDR_STATE_VALID || context->interfaces[a].ipv4Context.addrList[c].addr != ipAddr) && context->interfaces[k].ipv4Context.addrList[l].state == IPV4_ADDR_STATE_VALID ==> \initialized(&context->interfaces[k].ipv4Context.addrList[l].addr));
   terminates \true;
   exits \false;
   behavior loopback:
      assumes ipv4IsLoopbackAddr(ipAddr);
      assigns \result \from indirect:ipAddr;
      ensures \result == TRUE;
   behavior empty:
      assumes !ipv4IsLoopbackAddr(ipAddr) && context->numInterfaces == 0;
      assigns \result \from indirect:ipAddr,indirect:context,indirect:context->numInterfaces;
      ensures \result == FALSE;
   behavior table:
      assumes !ipv4IsLoopbackAddr(ipAddr) && context->numInterfaces > 0;
      assigns \result \from indirect:ipAddr,indirect:context,indirect:context->numInterfaces,indirect:context->interfaces,
         indirect:context->interfaces[0 .. context->numInterfaces-1].ipv4Context.addrList[0 .. IPV4_ADDR_LIST_SIZE-1].state,
         indirect:context->interfaces[0 .. context->numInterfaces-1].ipv4Context.addrList[0 .. IPV4_ADDR_LIST_SIZE-1].addr;
      ensures \result == ((\exists integer k,l; 0 <= k < context->numInterfaces && 0 <= l < IPV4_ADDR_LIST_SIZE && context->interfaces[k].ipv4Context.addrList[l].state == IPV4_ADDR_STATE_VALID && context->interfaces[k].ipv4Context.addrList[l].addr == ipAddr) ? TRUE : FALSE);
   complete behaviors;
   disjoint behaviors;
*/
bool_t ipv4IsLocalHostAddr(NetContext *context, Ipv4Addr ipAddr)
{
   uint_t i;
   uint_t j;
   bool_t flag;
   NetInterface *interface;
   Ipv4AddrEntry *entry;

   //Initialize flag
   flag = FALSE;

   //Loopback address?
   if(ipv4IsLoopbackAddr(ipAddr))
   {
      //The 127.0.0.0/8 block is assigned for use as the host loopback address.
      //A datagram sent by a higher-level protocol to an address anywhere within
      //this block loops back inside the host (refer to RFC 5735, section 3)
      flag = TRUE;
   }
   else
   {
      //Loop through network interfaces
      /*@
         loop invariant bounds: 0 <= i <= context->numInterfaces;
         loop invariant prefix: flag == ((\exists integer k,l; 0 <= k < i && 0 <= l < IPV4_ADDR_LIST_SIZE && context->interfaces[k].ipv4Context.addrList[l].state == IPV4_ADDR_STATE_VALID && context->interfaces[k].ipv4Context.addrList[l].addr == ipAddr) ? TRUE : FALSE);
         loop assigns i,j,flag,interface,entry;
         loop variant context->numInterfaces-i;
      */
      for(i = 0; i < context->numInterfaces && !flag; i++)
      {
         //Point to the current interface
         interface = &context->interfaces[i];

         //Iterate through the list of addresses assigned to the interface
         /*@
            loop invariant bounds: 0 <= j <= IPV4_ADDR_LIST_SIZE;
            loop invariant prefix: flag == ((\exists integer l; 0 <= l < j && interface->ipv4Context.addrList[l].state == IPV4_ADDR_STATE_VALID && interface->ipv4Context.addrList[l].addr == ipAddr) ? TRUE : FALSE);
            loop assigns j,flag,entry;
            loop variant IPV4_ADDR_LIST_SIZE-j;
         */
         for(j = 0; j < IPV4_ADDR_LIST_SIZE && !flag; j++)
         {
            //Point to the current entry
            entry = &interface->ipv4Context.addrList[j];

            //Check whether the specified IPv4 address matches any address
            //assigned to the host
            if(entry->state == IPV4_ADDR_STATE_VALID &&
               entry->addr == ipAddr)
            {
               flag = TRUE;
            }
         }
      }
   }

   //Return TRUE if the specified address matches any address assigned to the host
   return flag;
}


/**
 * @brief Compare IPv4 address prefixes
 * @param[in] ipAddr1 First IPv4 address
 * @param[in] ipAddr2 Second IPv4 address
 * @param[in] length Prefix length
 * @return TRUE if the prefixes match each other, else FALSE
 **/

/*@
   terminates \true;
   exits \false;
   behavior zero:
      assumes length == 0;
      assigns \result \from indirect:length;
      ensures \result == TRUE;
   behavior partial:
      assumes 0 < length < 32;
      assigns \result \from ipAddr1,ipAddr2,length,indirect:length;
      ensures \let n = (0 < length < 32) ? length : 1;
         \result == (((ipAddr1 & (uint32_t)HTONL((uint32_t)((1 << n)-1) << (32-n))) == (ipAddr2 & (uint32_t)HTONL((uint32_t)((1 << n)-1) << (32-n)))) ? TRUE : FALSE);
   behavior full:
      assumes length == 32;
      assigns \result \from ipAddr1,ipAddr2,indirect:length;
      ensures prefix_full_exact: \result == ((ipAddr1 == ipAddr2) ? TRUE : FALSE);
   behavior oversized:
      assumes length > 32;
      assigns \result \from indirect:length;
      ensures \result == FALSE;
   complete behaviors;
   disjoint behaviors;
*/
bool_t ipv4CompPrefix(Ipv4Addr ipAddr1, Ipv4Addr ipAddr2, size_t length)
{
   uint32_t mask;

   //Check prefix length
   if(length == 0)
   {
      return TRUE;
   }
   else if(length < 32)
   {
      //Calculate the mask to be applied
      mask = ((1U << length) - 1U) << (32 - length);
      //Convert the mask to network byte order
      mask = htonl(mask);
   }
   else if(length == 32)
   {
      mask = IPV4_ADDR(255, 255, 255, 255);
   }
   else
   {
      return FALSE;
   }

   //Compare address prefixes
   return ((ipAddr1 & mask) == (ipAddr2 & mask));
}


/**
 * @brief Retrieve the scope of an IPv4 address
 * @param[in] ipAddr IPv4 address
 * @return IPv4 address scope
 **/

/*@
   terminates \true;
   exits \false;
   assigns \result \from indirect:ipAddr;
   ensures \result == (((ipAddr & IPV4_LOOPBACK_MASK) == IPV4_LOOPBACK_PREFIX) ? IPV4_ADDR_SCOPE_INTERFACE_LOCAL :
      (ipAddr == IPV4_BROADCAST_ADDR || (ipAddr & IPV4_MULTICAST_LNCB_MASK) == IPV4_MULTICAST_LNCB_PREFIX || (ipAddr & IPV4_LINK_LOCAL_MASK) == IPV4_LINK_LOCAL_PREFIX) ? IPV4_ADDR_SCOPE_LINK_LOCAL : IPV4_ADDR_SCOPE_GLOBAL);
*/
uint_t ipv4GetAddrScope(Ipv4Addr ipAddr)
{
   uint_t scope;

   /*@ assert scope_mask_partition: (ipAddr & IPV4_MULTICAST_LNCB_MASK) == IPV4_MULTICAST_LNCB_PREFIX ==> ipv4IsMulticastAddr(ipAddr); */
   //Broadcast address?
   if(ipAddr == IPV4_BROADCAST_ADDR)
   {
      //The broadcast address is never forwarded by the routers connecting
      //the local network to other networks
      scope = IPV4_ADDR_SCOPE_LINK_LOCAL;
   }
   //Multicast address?
   else if(ipv4IsMulticastAddr(ipAddr))
   {
      //Local Network Control Block?
      if((ipAddr & IPV4_MULTICAST_LNCB_MASK) == IPV4_MULTICAST_LNCB_PREFIX)
      {
         //Addresses in the Local Network Control Block are used for protocol
         //control traffic that is not forwarded off link
         scope = IPV4_ADDR_SCOPE_LINK_LOCAL;
      }
      //Any other multicast address?
      else
      {
         //Other addresses are assigned global scope
         scope = IPV4_ADDR_SCOPE_GLOBAL;
      }
   }
   //Unicast address?
   else
   {
      //Loopback address?
      if((ipAddr & IPV4_LOOPBACK_MASK) == IPV4_LOOPBACK_PREFIX)
      {
         //IPv4 loopback addresses, which have the prefix 127.0.0.0/8,
         //are assigned interface-local scope
         scope = IPV4_ADDR_SCOPE_INTERFACE_LOCAL;
      }
      //Link-local address?
      else if((ipAddr & IPV4_LINK_LOCAL_MASK) == IPV4_LINK_LOCAL_PREFIX)
      {
         //IPv4 auto-configuration addresses, which have the prefix
         //169.254.0.0/16, are assigned link-local scope
         scope = IPV4_ADDR_SCOPE_LINK_LOCAL;
      }
      //Any other unicast address?
      else
      {
         //Other addresses are assigned global scope
         scope = IPV4_ADDR_SCOPE_GLOBAL;
      }
   }

   //Return the scope of the specified IPv4 address
   return scope;
}


/**
 * @brief Calculate prefix length for a given subnet mask
 * @param[in] mask Subnet mask
 * @return Prefix length
 **/

/*@
   terminates \true;
   exits \false;
   assigns \result \from indirect:mask;
   ensures 0 <= \result <= 32;
   ensures \forall integer k; 0 <= k < \result ==> ((uint32_t)NTOHL(\old(mask)) & (1 << (31-k))) != 0;
   ensures \result < 32 ==> ((uint32_t)NTOHL(\old(mask)) & (1 << (31-\result))) == 0;
*/
uint_t ipv4GetPrefixLength(Ipv4Addr mask)
{
   uint_t i;

   //Convert from network byte order to host byte order
   mask = ntohl(mask);

   //Count of the number of leading 1 bits in the network mask
   /*@
      loop invariant bounds: 0 <= i <= 32;
      loop invariant endian_value: mask == (uint32_t)NTOHL(\at(mask,Pre));
      loop invariant prefix: \forall integer k; 0 <= k < i ==> (mask & (1 << (31-k))) != 0;
      loop assigns i;
      loop variant 32-i;
   */
   for(i = 0; i < 32; i++)
   {
      //Check the value of the current bit
      if(!(mask & (1U << (31 - i))))
      {
         break;
      }
   }

   //Return prefix length
   return i;
}


/**
 * @brief Get IPv4 broadcast address
 * @param[in] interface Pointer to the desired network interface
 * @param[out] addr IPv4 broadcast address
 **/

/*@
   requires interface != \null && addr != \null ==> \valid_read(interface);
   requires interface != \null && addr != \null ==> (\forall integer k; 0 <= k < IPV4_ADDR_LIST_SIZE && (\forall integer j; 0 <= j < k ==> interface->ipv4Context.addrList[j].state == IPV4_ADDR_STATE_INVALID) ==> \initialized(&interface->ipv4Context.addrList[k].state));
   requires (interface != \null && addr != \null && (\exists integer k; 0 <= k < IPV4_ADDR_LIST_SIZE && interface->ipv4Context.addrList[k].state != IPV4_ADDR_STATE_INVALID)) ==> \valid(addr);
   requires interface != \null && addr != \null ==> (\forall integer k; 0 <= k < IPV4_ADDR_LIST_SIZE && interface->ipv4Context.addrList[k].state != IPV4_ADDR_STATE_INVALID && (\forall integer j; 0 <= j < k ==> interface->ipv4Context.addrList[j].state == IPV4_ADDR_STATE_INVALID) ==> \initialized(&interface->ipv4Context.addrList[k].addr));
   requires interface != \null && addr != \null ==> (\forall integer k; 0 <= k < IPV4_ADDR_LIST_SIZE && interface->ipv4Context.addrList[k].state != IPV4_ADDR_STATE_INVALID && (\forall integer j; 0 <= j < k ==> interface->ipv4Context.addrList[j].state == IPV4_ADDR_STATE_INVALID) && addr != &interface->ipv4Context.addrList[k].subnetMask ==> \initialized(&interface->ipv4Context.addrList[k].subnetMask));
   terminates \true;
   exits \false;
   assigns addr[0 .. ((interface != \null && addr != \null && (\exists integer k; 0 <= k < IPV4_ADDR_LIST_SIZE && interface->ipv4Context.addrList[k].state != IPV4_ADDR_STATE_INVALID)) ? 0 : -1)];
   behavior invalid:
      assumes !(interface != \null && addr != \null);
      assigns \result \from indirect:interface,indirect:addr;
      ensures \result == ERROR_INVALID_PARAMETER;
   behavior absent:
      assumes interface != \null && addr != \null && !(\exists integer k; 0 <= k < IPV4_ADDR_LIST_SIZE && interface->ipv4Context.addrList[k].state != IPV4_ADDR_STATE_INVALID);
      assigns \result \from indirect:interface,indirect:addr,indirect:interface->ipv4Context.addrList[0 .. IPV4_ADDR_LIST_SIZE-1].state;
      ensures \result == ERROR_NO_ADDRESS;
   behavior found:
      assumes (interface != \null && addr != \null && (\exists integer k; 0 <= k < IPV4_ADDR_LIST_SIZE && interface->ipv4Context.addrList[k].state != IPV4_ADDR_STATE_INVALID));
      assigns *addr \from interface->ipv4Context.addrList[0 .. IPV4_ADDR_LIST_SIZE-1].addr,interface->ipv4Context.addrList[0 .. IPV4_ADDR_LIST_SIZE-1].subnetMask,indirect:interface,indirect:addr,indirect:interface->ipv4Context.addrList[0 .. IPV4_ADDR_LIST_SIZE-1].state;
      assigns \result \from indirect:interface,indirect:addr,indirect:interface->ipv4Context.addrList[0 .. IPV4_ADDR_LIST_SIZE-1].state;
      ensures \result == NO_ERROR;
      ensures \initialized(addr);
      ensures \exists integer k; 0 <= k < IPV4_ADDR_LIST_SIZE && \old(interface->ipv4Context.addrList[k].state != IPV4_ADDR_STATE_INVALID && (\forall integer j; 0 <= j < k ==> interface->ipv4Context.addrList[j].state == IPV4_ADDR_STATE_INVALID)) && *addr == (addr == &interface->ipv4Context.addrList[k].subnetMask ? (Ipv4Addr)-1 : (\old(interface->ipv4Context.addrList[k].addr) | (Ipv4Addr)~\old(interface->ipv4Context.addrList[k].subnetMask)));
   complete behaviors;
   disjoint behaviors;
*/
error_t ipv4GetBroadcastAddr(NetInterface *interface, Ipv4Addr *addr)
{
   error_t error;
   uint_t i;
   Ipv4AddrEntry *entry;

   //Check parameters
   if(interface != NULL && addr != NULL)
   {
      //Initialize status code
      error = ERROR_NO_ADDRESS;

      //Loop through the list of IPv4 addresses assigned to the interface
      /*@
         loop invariant bounds: 0 <= i <= IPV4_ADDR_LIST_SIZE;
         loop invariant pending: error == ERROR_NO_ADDRESS;
         loop invariant prefix: \forall integer k; 0 <= k < i ==> interface->ipv4Context.addrList[k].state == IPV4_ADDR_STATE_INVALID;
         loop invariant \forall integer k; 0 <= k < IPV4_ADDR_LIST_SIZE ==> (\initialized(&interface->ipv4Context.addrList[k].state) <==> \initialized{Pre}(&interface->ipv4Context.addrList[k].state));
         loop invariant \forall integer k; 0 <= k < IPV4_ADDR_LIST_SIZE ==> interface->ipv4Context.addrList[k].state == \at(interface->ipv4Context.addrList[k].state,Pre);
         loop invariant \forall integer k; 0 <= k < IPV4_ADDR_LIST_SIZE ==> (\initialized(&interface->ipv4Context.addrList[k].addr) <==> \initialized{Pre}(&interface->ipv4Context.addrList[k].addr));
         loop invariant \forall integer k; 0 <= k < IPV4_ADDR_LIST_SIZE && \at(interface->ipv4Context.addrList[k].state != IPV4_ADDR_STATE_INVALID && (\forall integer j; 0 <= j < k ==> interface->ipv4Context.addrList[j].state == IPV4_ADDR_STATE_INVALID),Pre) ==> interface->ipv4Context.addrList[k].addr == \at(interface->ipv4Context.addrList[k].addr,Pre);
         loop invariant \forall integer k; 0 <= k < IPV4_ADDR_LIST_SIZE ==> (\initialized(&interface->ipv4Context.addrList[k].subnetMask) <==> \initialized{Pre}(&interface->ipv4Context.addrList[k].subnetMask));
         loop invariant \forall integer k; 0 <= k < IPV4_ADDR_LIST_SIZE && \at(interface->ipv4Context.addrList[k].state != IPV4_ADDR_STATE_INVALID && (\forall integer j; 0 <= j < k ==> interface->ipv4Context.addrList[j].state == IPV4_ADDR_STATE_INVALID),Pre) && addr != &interface->ipv4Context.addrList[k].subnetMask ==> interface->ipv4Context.addrList[k].subnetMask == \at(interface->ipv4Context.addrList[k].subnetMask,Pre);
         loop assigns i,entry,error,addr[0 .. (\at((\exists integer k; 0 <= k < IPV4_ADDR_LIST_SIZE && interface->ipv4Context.addrList[k].state != IPV4_ADDR_STATE_INVALID),Pre) ? 0 : -1)];
         loop variant IPV4_ADDR_LIST_SIZE-i;
      */
      for(i = 0; i < IPV4_ADDR_LIST_SIZE; i++)
      {
         //Point to the current entry
         entry = &interface->ipv4Context.addrList[i];

         //Valid entry?
         if(entry->state != IPV4_ADDR_STATE_INVALID)
         {
            //The broadcast address is obtained by performing a bitwise OR
            //operation between the bit complement of the subnet mask and the
            //host IP address
            *addr = entry->addr;
            /*@ assert broadcast_complement: (*addr | (Ipv4Addr)~*addr) == (Ipv4Addr)-1; */
            *addr |= ~entry->subnetMask;

            //We are done
            error = NO_ERROR;
            break;
         }
      }
   }
   else
   {
      //Report an error
      error = ERROR_INVALID_PARAMETER;
   }

   //Return status code
   return error;
}


/**
 * @brief Trap IGMP packets
 * @param[in] header Pointer to the IPv4 header
 * @return TRUE if the IPv4 packet contains an IGMP message, else FALSE
 **/

/*@
 requires \valid_read(&header->fragmentOffset);
 requires \initialized(&header->fragmentOffset);
 requires (((uint16_t) NTOHS(header->fragmentOffset) & 16383)==0) ==> \valid_read(&header->destAddr);
 requires (((uint16_t) NTOHS(header->fragmentOffset) & 16383)==0) ==> \initialized(&header->destAddr);
 requires (((uint16_t) NTOHS(header->fragmentOffset) & 16383)==0) && ((header->destAddr & IPV4_MULTICAST_MASK)==IPV4_MULTICAST_PREFIX) ==> \valid_read(&header->protocol);
 requires (((uint16_t) NTOHS(header->fragmentOffset) & 16383)==0) && ((header->destAddr & IPV4_MULTICAST_MASK)==IPV4_MULTICAST_PREFIX) ==> \initialized(&header->protocol);
 terminates \true;
 exits \false;
 ensures \result==(((((uint16_t) NTOHS(header->fragmentOffset) & 16383)==0) && ((header->destAddr & IPV4_MULTICAST_MASK)==IPV4_MULTICAST_PREFIX) && header->protocol==IPV4_PROTOCOL_IGMP)?TRUE:FALSE);
 behavior fragmented:
  assumes !(((uint16_t) NTOHS(header->fragmentOffset) & 16383)==0);
  assigns \result \from indirect:header,indirect:header->fragmentOffset;
 behavior unicast:
  assumes (((uint16_t) NTOHS(header->fragmentOffset) & 16383)==0) && !((header->destAddr & IPV4_MULTICAST_MASK)==IPV4_MULTICAST_PREFIX);
  assigns \result \from indirect:header,indirect:header->fragmentOffset,indirect:header->destAddr;
 behavior protocol:
  assumes (((uint16_t) NTOHS(header->fragmentOffset) & 16383)==0) && ((header->destAddr & IPV4_MULTICAST_MASK)==IPV4_MULTICAST_PREFIX);
  assigns \result \from header->protocol,indirect:header,indirect:header->fragmentOffset,indirect:header->destAddr,indirect:header->protocol;
 complete behaviors;
 disjoint behaviors;
*/
bool_t ipv4TrapIgmpPacket(Ipv4Header *header)
{
   bool_t flag;

   //Initialize flag
   flag = FALSE;

   //Make sure the IPv4 packet is not fragmented
   if((ntohs(header->fragmentOffset) & (IPV4_FLAG_MF | IPV4_OFFSET_MASK)) == 0)
   {
      //Valid IGMP message?
      if(ipv4IsMulticastAddr(header->destAddr) &&
         header->protocol == IPV4_PROTOCOL_IGMP)
      {
         flag = TRUE;
      }
   }

   //Return TRUE if the IPv4 packet contains an IGMP message
   return flag;
}


/**
 * @brief Update IPv4 input statistics
 * @param[in] interface Underlying network interface
 * @param[in] destIpAddr Destination IP address
 * @param[in] length Length of the incoming IP packet
 **/

/*@
   requires \valid(interface);
   requires \initialized(&interface->netContext);
   requires \valid(interface->netContext);
   requires \separated(interface, interface->netContext);
   requires \initialized(&interface->ipv4IfStats);
   requires \initialized(&interface->netContext->ipv4SystemStats);
   requires \forall integer k; 0 <= k < IPV4_ADDR_LIST_SIZE ==> \initialized(&interface->ipv4Context.addrList[k].state);
   requires \forall integer k; 0 <= k < IPV4_ADDR_LIST_SIZE ==> \initialized(&interface->ipv4Context.addrList[k].addr);
   requires \forall integer k; 0 <= k < IPV4_ADDR_LIST_SIZE ==> \initialized(&interface->ipv4Context.addrList[k].subnetMask);
   terminates \true;
   assigns interface->ipv4IfStats, interface->netContext->ipv4SystemStats;
*/
void ipv4UpdateInStats(NetInterface *interface, Ipv4Addr destIpAddr,
   size_t length)
{
   //Check whether the destination address is a unicast, broadcast or multicast
   //address
   if(ipv4IsBroadcastAddr(interface, destIpAddr))
   {
      //Number of IP broadcast datagrams transmitted
      IPV4_SYSTEM_STATS_INC_COUNTER64(inBcastPkts, 1);
      IPV4_IF_STATS_INC_COUNTER64(inBcastPkts, 1);
   }
   else if(ipv4IsMulticastAddr(destIpAddr))
   {
      //Number of IP multicast datagrams transmitted
      IPV4_SYSTEM_STATS_INC_COUNTER64(inMcastPkts, 1);
      IPV4_IF_STATS_INC_COUNTER64(inMcastPkts, 1);

      //Total number of octets transmitted in IP multicast datagrams
      IPV4_SYSTEM_STATS_INC_COUNTER64(inMcastOctets, length);
      IPV4_IF_STATS_INC_COUNTER64(inMcastOctets, length);
   }
   else
   {
      //The destination address is a unicast address
   }
}


/**
 * @brief Update IPv4 output statistics
 * @param[in] interface Underlying network interface
 * @param[in] destIpAddr Destination IP address
 * @param[in] length Length of the outgoing IP packet
 **/

/*@
   requires \valid(interface);
   requires \initialized(&interface->netContext);
   requires \valid(interface->netContext);
   requires \separated(interface, interface->netContext);
   requires \initialized(&interface->ipv4IfStats);
   requires \initialized(&interface->netContext->ipv4SystemStats);
   requires \forall integer k; 0 <= k < IPV4_ADDR_LIST_SIZE ==> \initialized(&interface->ipv4Context.addrList[k].state);
   requires \forall integer k; 0 <= k < IPV4_ADDR_LIST_SIZE ==> \initialized(&interface->ipv4Context.addrList[k].addr);
   requires \forall integer k; 0 <= k < IPV4_ADDR_LIST_SIZE ==> \initialized(&interface->ipv4Context.addrList[k].subnetMask);
   terminates \true;
   assigns interface->ipv4IfStats, interface->netContext->ipv4SystemStats;
*/
void ipv4UpdateOutStats(NetInterface *interface, Ipv4Addr destIpAddr,
   size_t length)
{
   //Check whether the destination address is a unicast, broadcast or multicast
   //address
   if(ipv4IsBroadcastAddr(interface, destIpAddr))
   {
      //Number of IP broadcast datagrams transmitted
      IPV4_SYSTEM_STATS_INC_COUNTER64(outBcastPkts, 1);
      IPV4_IF_STATS_INC_COUNTER64(outBcastPkts, 1);
   }
   else if(ipv4IsMulticastAddr(destIpAddr))
   {
      //Number of IP multicast datagrams transmitted
      IPV4_SYSTEM_STATS_INC_COUNTER64(outMcastPkts, 1);
      IPV4_IF_STATS_INC_COUNTER64(outMcastPkts, 1);

      //Total number of octets transmitted in IP multicast datagrams
      IPV4_SYSTEM_STATS_INC_COUNTER64(outMcastOctets, length);
      IPV4_IF_STATS_INC_COUNTER64(outMcastOctets, length);
   }
   else
   {
      //The destination address is a unicast address
   }

   //Total number of IP datagrams that this entity supplied to the lower layers
   //for transmission
   IPV4_SYSTEM_STATS_INC_COUNTER64(outTransmits, 1);
   IPV4_IF_STATS_INC_COUNTER64(outTransmits, 1);

   //Total number of octets in IP datagrams delivered to the lower layers for
   //transmission
   IPV4_SYSTEM_STATS_INC_COUNTER64(outOctets, length);
   IPV4_IF_STATS_INC_COUNTER64(outOctets, length);
}


/**
 * @brief Update Ethernet error statistics
 * @param[in] interface Underlying network interface
 * @param[in] error Status code describing the error
 **/

/*@
#if (IPV4_STATS_SUPPORT == ENABLED)
 requires (error==ERROR_INVALID_HEADER || error==ERROR_INVALID_ADDRESS || error==ERROR_PROTOCOL_UNREACHABLE || error==ERROR_INVALID_LENGTH) ==> \valid_read(&interface->netContext);
 requires (error==ERROR_INVALID_HEADER || error==ERROR_INVALID_ADDRESS || error==ERROR_PROTOCOL_UNREACHABLE || error==ERROR_INVALID_LENGTH) ==> \initialized(&interface->netContext);
 requires (error==ERROR_INVALID_HEADER || error==ERROR_INVALID_ADDRESS || error==ERROR_PROTOCOL_UNREACHABLE || error==ERROR_INVALID_LENGTH) ==> \object_pointer(interface->netContext);
 requires error==ERROR_INVALID_HEADER ==> \valid(&interface->ipv4IfStats.inHdrErrors) && \valid(&interface->netContext->ipv4SystemStats.inHdrErrors);
 requires error==ERROR_INVALID_HEADER ==> \initialized(&interface->ipv4IfStats.inHdrErrors) && \initialized(&interface->netContext->ipv4SystemStats.inHdrErrors);
 requires error==ERROR_INVALID_ADDRESS ==> \valid(&interface->ipv4IfStats.inAddrErrors) && \valid(&interface->netContext->ipv4SystemStats.inAddrErrors);
 requires error==ERROR_INVALID_ADDRESS ==> \initialized(&interface->ipv4IfStats.inAddrErrors) && \initialized(&interface->netContext->ipv4SystemStats.inAddrErrors);
 requires error==ERROR_PROTOCOL_UNREACHABLE ==> \valid(&interface->ipv4IfStats.inUnknownProtos) && \valid(&interface->netContext->ipv4SystemStats.inUnknownProtos);
 requires error==ERROR_PROTOCOL_UNREACHABLE ==> \initialized(&interface->ipv4IfStats.inUnknownProtos) && \initialized(&interface->netContext->ipv4SystemStats.inUnknownProtos);
 requires error==ERROR_INVALID_LENGTH ==> \valid(&interface->ipv4IfStats.inTruncatedPkts) && \valid(&interface->netContext->ipv4SystemStats.inTruncatedPkts);
 requires error==ERROR_INVALID_LENGTH ==> \initialized(&interface->ipv4IfStats.inTruncatedPkts) && \initialized(&interface->netContext->ipv4SystemStats.inTruncatedPkts);
 requires error==ERROR_INVALID_HEADER ==> (\separated(interface,interface->netContext) || &interface->ipv4IfStats.inHdrErrors==&interface->netContext->ipv4SystemStats.inHdrErrors);
 requires error==ERROR_INVALID_ADDRESS ==> (\separated(interface,interface->netContext) || &interface->ipv4IfStats.inAddrErrors==&interface->netContext->ipv4SystemStats.inAddrErrors);
 requires error==ERROR_PROTOCOL_UNREACHABLE ==> (\separated(interface,interface->netContext) || &interface->ipv4IfStats.inUnknownProtos==&interface->netContext->ipv4SystemStats.inUnknownProtos);
 requires error==ERROR_INVALID_LENGTH ==> (\separated(interface,interface->netContext) || &interface->ipv4IfStats.inTruncatedPkts==&interface->netContext->ipv4SystemStats.inTruncatedPkts);
 terminates \true;
 exits \false;
 behavior ignored:
  assumes !(error==ERROR_INVALID_HEADER || error==ERROR_INVALID_ADDRESS || error==ERROR_PROTOCOL_UNREACHABLE || error==ERROR_INVALID_LENGTH);
  assigns \nothing;
 behavior header:
  assumes error==ERROR_INVALID_HEADER;
  assigns interface->ipv4IfStats.inHdrErrors,interface->netContext->ipv4SystemStats.inHdrErrors \from interface->ipv4IfStats.inHdrErrors,interface->netContext->ipv4SystemStats.inHdrErrors,indirect:interface,indirect:interface->netContext,indirect:error;
  ensures interface->ipv4IfStats.inHdrErrors==(uint32_t)(\old(interface->ipv4IfStats.inHdrErrors)+1+((&interface->ipv4IfStats.inHdrErrors==\old(&interface->netContext->ipv4SystemStats.inHdrErrors))?1:0));
  ensures \old(interface->netContext)->ipv4SystemStats.inHdrErrors==(uint32_t)(\old(interface->netContext->ipv4SystemStats.inHdrErrors)+1+((&interface->ipv4IfStats.inHdrErrors==\old(&interface->netContext->ipv4SystemStats.inHdrErrors))?1:0));
  ensures \initialized(&interface->ipv4IfStats.inHdrErrors) && \initialized(&\old(interface->netContext)->ipv4SystemStats.inHdrErrors);
 behavior address:
  assumes error==ERROR_INVALID_ADDRESS;
  assigns interface->ipv4IfStats.inAddrErrors,interface->netContext->ipv4SystemStats.inAddrErrors \from interface->ipv4IfStats.inAddrErrors,interface->netContext->ipv4SystemStats.inAddrErrors,indirect:interface,indirect:interface->netContext,indirect:error;
  ensures interface->ipv4IfStats.inAddrErrors==(uint32_t)(\old(interface->ipv4IfStats.inAddrErrors)+1+((&interface->ipv4IfStats.inAddrErrors==\old(&interface->netContext->ipv4SystemStats.inAddrErrors))?1:0));
  ensures \old(interface->netContext)->ipv4SystemStats.inAddrErrors==(uint32_t)(\old(interface->netContext->ipv4SystemStats.inAddrErrors)+1+((&interface->ipv4IfStats.inAddrErrors==\old(&interface->netContext->ipv4SystemStats.inAddrErrors))?1:0));
  ensures \initialized(&interface->ipv4IfStats.inAddrErrors) && \initialized(&\old(interface->netContext)->ipv4SystemStats.inAddrErrors);
 behavior protocol:
  assumes error==ERROR_PROTOCOL_UNREACHABLE;
  assigns interface->ipv4IfStats.inUnknownProtos,interface->netContext->ipv4SystemStats.inUnknownProtos \from interface->ipv4IfStats.inUnknownProtos,interface->netContext->ipv4SystemStats.inUnknownProtos,indirect:interface,indirect:interface->netContext,indirect:error;
  ensures interface->ipv4IfStats.inUnknownProtos==(uint32_t)(\old(interface->ipv4IfStats.inUnknownProtos)+1+((&interface->ipv4IfStats.inUnknownProtos==\old(&interface->netContext->ipv4SystemStats.inUnknownProtos))?1:0));
  ensures \old(interface->netContext)->ipv4SystemStats.inUnknownProtos==(uint32_t)(\old(interface->netContext->ipv4SystemStats.inUnknownProtos)+1+((&interface->ipv4IfStats.inUnknownProtos==\old(&interface->netContext->ipv4SystemStats.inUnknownProtos))?1:0));
  ensures \initialized(&interface->ipv4IfStats.inUnknownProtos) && \initialized(&\old(interface->netContext)->ipv4SystemStats.inUnknownProtos);
 behavior length:
  assumes error==ERROR_INVALID_LENGTH;
  assigns interface->ipv4IfStats.inTruncatedPkts,interface->netContext->ipv4SystemStats.inTruncatedPkts \from interface->ipv4IfStats.inTruncatedPkts,interface->netContext->ipv4SystemStats.inTruncatedPkts,indirect:interface,indirect:interface->netContext,indirect:error;
  ensures interface->ipv4IfStats.inTruncatedPkts==(uint32_t)(\old(interface->ipv4IfStats.inTruncatedPkts)+1+((&interface->ipv4IfStats.inTruncatedPkts==\old(&interface->netContext->ipv4SystemStats.inTruncatedPkts))?1:0));
  ensures \old(interface->netContext)->ipv4SystemStats.inTruncatedPkts==(uint32_t)(\old(interface->netContext->ipv4SystemStats.inTruncatedPkts)+1+((&interface->ipv4IfStats.inTruncatedPkts==\old(&interface->netContext->ipv4SystemStats.inTruncatedPkts))?1:0));
  ensures \initialized(&interface->ipv4IfStats.inTruncatedPkts) && \initialized(&\old(interface->netContext)->ipv4SystemStats.inTruncatedPkts);
 complete behaviors;
 disjoint behaviors;
#else
 terminates \false;
 exits \true;
 //Disabled statistics profile is outside this reviewed proof.
#endif
*/
void ipv4UpdateErrorStats(NetInterface *interface, error_t error)
{
   //Check error code
   switch(error)
   {
   case ERROR_INVALID_HEADER:
      //Number of input datagrams discarded due to errors in their IP headers
      IPV4_SYSTEM_STATS_INC_COUNTER32(inHdrErrors, 1);
      IPV4_IF_STATS_INC_COUNTER32(inHdrErrors, 1);
      break;

   case ERROR_INVALID_ADDRESS:
      //Number of input datagrams discarded because the destination IP address
      //was not a valid address
      IPV4_SYSTEM_STATS_INC_COUNTER32(inAddrErrors, 1);
      IPV4_IF_STATS_INC_COUNTER32(inAddrErrors, 1);
      break;

   case ERROR_PROTOCOL_UNREACHABLE:
      //Number of locally-addressed datagrams received successfully but
      //discarded because of an unknown or unsupported protocol
      IPV4_SYSTEM_STATS_INC_COUNTER32(inUnknownProtos, 1);
      IPV4_IF_STATS_INC_COUNTER32(inUnknownProtos, 1);
      break;

   case ERROR_INVALID_LENGTH:
      //Number of input IP datagrams discarded because the datagram frame
      //didn't carry enough data
      IPV4_SYSTEM_STATS_INC_COUNTER32(inTruncatedPkts, 1);
      IPV4_IF_STATS_INC_COUNTER32(inTruncatedPkts, 1);
      break;

   default:
      //Just for sanity
      break;
   }
}

#endif
