/**
 * @file nic.c
 * @brief Network interface controller abstraction layer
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
#define TRACE_LEVEL NIC_TRACE_LEVEL

//Dependencies
#include "core/net.h"
#include "core/nic.h"
#include "core/ethernet.h"
#include "ipv4/ipv4_multicast.h"
#include "ipv4/ipv4_misc.h"
#include "ipv6/ipv6_multicast.h"
#include "ipv6/ipv6_misc.h"
#include "debug.h"


/**
 * @brief Retrieve logical interface
 * @param[in] interface Pointer to the network interface
 * @return Pointer to the physical interface
 **/

/*@
#if (ETH_VLAN_SUPPORT == ENABLED)
   requires \valid_read(&interface->netContext);
   requires \initialized(&interface->netContext);
   requires \valid_read(&interface->netContext->numInterfaces);
   requires \initialized(&interface->netContext->numInterfaces);
   requires \forall NetInterface *node; \forall integer k;
      0<=k<interface->netContext->numInterfaces && nicLogicalReached(interface,node,k) ==>
      \valid_read((char *)&node->macAddr+(0..5)) &&
      \initialized((char *)&node->macAddr+(0..5));
   requires \forall NetInterface *node; \forall integer k;
      0<=k<interface->netContext->numInterfaces && nicLogicalReached(interface,node,k) && nicLogicalZero(node) ==>
      \valid_read(&node->parent) && \initialized(&node->parent) &&
      (node->parent==\null || \object_pointer(node->parent));
   terminates \true;
   exits \false;
   assigns \result;
   ensures \exists integer k; 0<=k<=\old(interface->netContext->numInterfaces) &&
      nicLogicalReached{Pre}(\old(interface),\result,k);
   ensures \old(interface->netContext->numInterfaces)==0 ==> \result==\old(interface);
#else
   terminates \true;
   exits \false;
   assigns \result \from interface;
   ensures \result==interface;
#endif
*/
NetInterface *nicGetLogicalInterface(NetInterface *interface)
{
#if (ETH_VLAN_SUPPORT == ENABLED)
   uint_t i;
   NetContext *context;

   //Point to the TCP/IP stack context
   context = interface->netContext;

   //A virtual interface can inherit from multiple parent interfaces
   /*@
      loop invariant logical_bound: 0<=i<=context->numInterfaces;
      loop invariant original_context: context==\at(interface,Pre)->netContext;
      loop invariant reached: nicLogicalReached{Pre}(\at(interface,Pre),interface,i);
      loop assigns i,interface;
      loop variant context->numInterfaces-i;
   */
   for(i = 0; i < context->numInterfaces; i++)
   {
      //Check whether a valid MAC address has been assigned to the interface
      if(!macCompAddr(&interface->macAddr, &MAC_UNSPECIFIED_ADDR))
      {
         break;
      }

      //Last interface in the list?
      if(interface->parent == NULL)
      {
         break;
      }

      //Point to the interface on top of which the virtual interface runs
      /*@ assert compared_zero: nicLogicalZero(interface); */
      /*@ assert next_reached: nicLogicalReached{Pre}(\at(interface,Pre),interface->parent,i+1); */
      interface = interface->parent;
   }
#endif

   //Return a pointer to the logical interface
   return interface;
}


/**
 * @brief Retrieve physical interface
 * @param[in] interface Pointer to the network interface
 * @return Pointer to the physical interface
 **/

/*@
   requires \valid(interface);
   requires \initialized(interface);
#if (ETH_VIRTUAL_IF_SUPPORT == ENABLED || ETH_VLAN_SUPPORT == ENABLED || ETH_PORT_TAGGING_SUPPORT == ENABLED)
   requires \initialized(&interface->netContext);
   requires \valid_read(interface->netContext);
   requires \initialized(&interface->netContext->interfaces);
   requires \initialized(&interface->netContext->numInterfaces);
   requires \valid(interface->netContext->interfaces +
      (0 .. interface->netContext->numInterfaces - 1));
   requires \initialized(interface->netContext->interfaces +
      (0 .. interface->netContext->numInterfaces - 1));
   requires interface->netContext->numInterfaces == 0 ||
      nicParentChain(interface, interface->netContext->interfaces,
         interface->netContext->numInterfaces);
   requires interface->netContext->numInterfaces == 0 ||
      nicParentPointersSafe(interface);
#endif
   terminates \true;
   exits \false;
#if (ETH_VIRTUAL_IF_SUPPORT == ENABLED || ETH_VLAN_SUPPORT == ENABLED || ETH_PORT_TAGGING_SUPPORT == ENABLED)
   assigns \result \from interface, interface->netContext,
      interface->netContext->numInterfaces, interface->netContext->interfaces,
      interface->netContext->interfaces[0 .. interface->netContext->numInterfaces - 1].parent,
      interface->netContext->interfaces[0 .. interface->netContext->numInterfaces - 1].nicDriver;
   ensures interface->netContext->numInterfaces == 0 ==> \result == interface;
   ensures interface->netContext->numInterfaces > 0 ==>
      (\exists integer k; 0 <= k < interface->netContext->numInterfaces &&
         \result == interface->netContext->interfaces + k);
#else
   assigns \result \from interface;
   ensures \result == interface;
#endif
   ensures \valid(\result);
   ensures \initialized(\result);
*/
NetInterface *nicGetPhysicalInterface(NetInterface *interface)
{
#if (ETH_VIRTUAL_IF_SUPPORT == ENABLED || ETH_VLAN_SUPPORT == ENABLED || \
   ETH_PORT_TAGGING_SUPPORT == ENABLED)
   uint_t i;
   NetContext *context;

   //Point to the TCP/IP stack context
   context = interface->netContext;
   //@ assert \valid_read(context);
   //@ assert \initialized(&context->numInterfaces);
   //@ assert \initialized(&context->interfaces);

   //A virtual interface can inherit from multiple parent interfaces
   /*@
      loop invariant 0 <= i <= context->numInterfaces;
      loop invariant context->numInterfaces == 0 ==>
         interface == \at(interface, Pre);
      loop invariant nicParentReachable(\at(interface, Pre), interface);
      loop invariant context->numInterfaces == 0 ||
         (\exists integer k; 0 <= k < context->numInterfaces &&
            interface == context->interfaces + k);
      loop invariant \valid(interface);
      loop invariant \initialized(interface);
      loop invariant context->numInterfaces == 0 ||
         (interface->parent == \null || \object_pointer(interface->parent));
      loop invariant context->numInterfaces == 0 ||
         (interface->nicDriver == \null || \object_pointer(interface->nicDriver));
      loop assigns i, interface;
      loop variant context->numInterfaces - i;
   */
   for(i = 0; i < context->numInterfaces; i++)
   {
      //Physical interface?
      if(interface->nicDriver != NULL || interface->parent == NULL)
      {
         break;
      }

      //@ assert nicParentReachable(\at(interface, Pre), interface->parent);

      //Point to the interface on top of which the virtual interface runs
      interface = interface->parent;
   }
#endif

   //Return a pointer to the physical interface
   return interface;
}


/**
 * @brief Retrieve switch port identifier
 * @param[in] interface Pointer to the network interface
 * @return Switch port identifier
 **/

/*@
#if (ETH_PORT_TAGGING_SUPPORT == ENABLED)
   requires \valid_read(interface);
   requires \initialized(&interface->port);
   requires \initialized(&interface->netContext);
   requires \valid_read(interface->netContext);
   requires \initialized(&interface->netContext->numInterfaces);
   requires interface->netContext->numInterfaces>0 ==> \initialized(&interface->netContext->interfaces);
   requires interface->netContext->numInterfaces>0 ==> \valid_read(interface->netContext->interfaces + (0 .. interface->netContext->numInterfaces-1));
   requires interface->netContext->numInterfaces>0 ==> (\exists integer k;0<=k<interface->netContext->numInterfaces && interface==interface->netContext->interfaces+k);
   requires \forall integer k;0<=k<interface->netContext->numInterfaces ==> \initialized(&interface->netContext->interfaces[k].parent) && \initialized(&interface->netContext->interfaces[k].port);
   requires \forall integer k;0<=k<interface->netContext->numInterfaces ==> (interface->netContext->interfaces[k].parent==\null || (\exists integer j;0<=j<interface->netContext->numInterfaces && interface->netContext->interfaces[k].parent==interface->netContext->interfaces+j));
   terminates \true;
   exits \false;
   ensures interface->port!=0 ==> \result==interface->port;
   ensures interface->netContext->numInterfaces>0 && interface->parent==\null ==> \result==interface->port;
   ensures \exists NetInterface *node;nicParentReachable(interface,node) && \valid_read(node) && \initialized(&node->port) && \result==node->port;
   behavior zero:
      assumes interface->netContext->numInterfaces==0;
      assigns \result \from interface->port,indirect:interface,indirect:interface->netContext,indirect:interface->netContext->numInterfaces;
      ensures \result==interface->port;
   behavior pool:
      assumes interface->netContext->numInterfaces>0;
      assigns \result \from interface->netContext->interfaces[0 .. interface->netContext->numInterfaces-1].port,indirect:interface->netContext->interfaces[0 .. interface->netContext->numInterfaces-1].port,indirect:interface,indirect:interface->netContext,indirect:interface->netContext->numInterfaces,indirect:interface->netContext->interfaces,indirect:interface->netContext->interfaces[0 .. interface->netContext->numInterfaces-1].parent;
      ensures \exists integer k;0<=k<interface->netContext->numInterfaces && \result==interface->netContext->interfaces[k].port;
   complete behaviors;
   disjoint behaviors;
#else
   terminates \true;
   exits \false;
   assigns \result \from \nothing;
   ensures \result==0;
#endif
*/
uint8_t nicGetSwitchPort(NetInterface *interface)
{
#if (ETH_PORT_TAGGING_SUPPORT == ENABLED)
   uint_t i;
   NetContext *context;

   //Point to the TCP/IP stack context
   context = interface->netContext;

   //A virtual interface can inherit from multiple parent interfaces
   /*@
      loop invariant 0<=i<=context->numInterfaces;
      loop invariant \valid_read(interface);
      loop invariant \initialized(&interface->port);
      loop invariant nicParentReachable(\at(interface,Pre),interface);
      loop invariant context->numInterfaces==0 ==> interface==\at(interface,Pre);
      loop invariant context->numInterfaces>0 ==> (\exists integer k;0<=k<context->numInterfaces && interface==context->interfaces+k);
      loop invariant context->numInterfaces>0 ==> \initialized(&interface->parent);
      loop invariant context->numInterfaces>0 ==> (interface->parent==\null || \object_pointer(interface->parent));
      loop invariant \at(interface->port,Pre)!=0 ==> interface==\at(interface,Pre);
      loop invariant context->numInterfaces>0 && \at(interface->parent,Pre)==\null ==> interface==\at(interface,Pre);
      loop assigns i,interface;
      loop variant context->numInterfaces-i;
   */
   for(i = 0; i < context->numInterfaces; i++)
   {
      //Valid switch port identifier?
      if(interface->port != 0 || interface->parent == NULL)
      {
         break;
      }

      //Point to the interface on top of which the virtual interface runs
      //@ assert nicParentReachable(\at(interface,Pre),interface->parent);
      interface = interface->parent;
   }

   //Return switch port identifier
   return interface->port;
#else
   //Ethernet port multiplication (VLAN or tail tagging) is not supported
   return 0;
#endif
}


/**
 * @brief Retrieve VLAN identifier
 * @param[in] interface Pointer to the network interface
 * @return VLAN identifier
 **/

/*@
#if (ETH_VLAN_SUPPORT == ENABLED)
   requires \valid_read(interface);
   requires \initialized(&interface->vlanId);
   requires \initialized(&interface->netContext);
   requires \valid_read(interface->netContext);
   requires \initialized(&interface->netContext->numInterfaces);
   requires interface->netContext->numInterfaces>0 ==> \initialized(&interface->netContext->interfaces);
   requires interface->netContext->numInterfaces>0 ==> \valid_read(interface->netContext->interfaces + (0 .. interface->netContext->numInterfaces-1));
   requires interface->netContext->numInterfaces>0 ==> (\exists integer k;0<=k<interface->netContext->numInterfaces && interface==interface->netContext->interfaces+k);
   requires \forall integer k;0<=k<interface->netContext->numInterfaces ==> \initialized(&interface->netContext->interfaces[k].parent) && \initialized(&interface->netContext->interfaces[k].vlanId);
   requires \forall integer k;0<=k<interface->netContext->numInterfaces ==> (interface->netContext->interfaces[k].parent==\null || (\exists integer j;0<=j<interface->netContext->numInterfaces && interface->netContext->interfaces[k].parent==interface->netContext->interfaces+j));
   terminates \true;
   exits \false;
   ensures interface->vlanId!=0 ==> \result==interface->vlanId;
   ensures interface->netContext->numInterfaces>0 && interface->parent==\null ==> \result==interface->vlanId;
   ensures \exists NetInterface *node;nicParentReachable(interface,node) && \valid_read(node) && \initialized(&node->vlanId) && \result==node->vlanId;
   behavior zero:
      assumes interface->netContext->numInterfaces==0;
      assigns \result \from interface->vlanId,indirect:interface,indirect:interface->netContext,indirect:interface->netContext->numInterfaces;
      ensures \result==interface->vlanId;
   behavior pool:
      assumes interface->netContext->numInterfaces>0;
      assigns \result \from interface->netContext->interfaces[0 .. interface->netContext->numInterfaces-1].vlanId,indirect:interface->netContext->interfaces[0 .. interface->netContext->numInterfaces-1].vlanId,indirect:interface,indirect:interface->netContext,indirect:interface->netContext->numInterfaces,indirect:interface->netContext->interfaces,indirect:interface->netContext->interfaces[0 .. interface->netContext->numInterfaces-1].parent;
      ensures \exists integer k;0<=k<interface->netContext->numInterfaces && \result==interface->netContext->interfaces[k].vlanId;
   complete behaviors;
   disjoint behaviors;
#else
   terminates \true;
   exits \false;
   assigns \result \from \nothing;
   ensures \result==0;
#endif
*/
uint16_t nicGetVlanId(NetInterface *interface)
{
#if (ETH_VLAN_SUPPORT == ENABLED)
   uint_t i;
   NetContext *context;

   //Point to the TCP/IP stack context
   context = interface->netContext;

   //A virtual interface can inherit from multiple parent interfaces
   /*@
      loop invariant 0<=i<=context->numInterfaces;
      loop invariant \valid_read(interface);
      loop invariant \initialized(&interface->vlanId);
      loop invariant nicParentReachable(\at(interface,Pre),interface);
      loop invariant context->numInterfaces==0 ==> interface==\at(interface,Pre);
      loop invariant context->numInterfaces>0 ==> (\exists integer k;0<=k<context->numInterfaces && interface==context->interfaces+k);
      loop invariant context->numInterfaces>0 ==> \initialized(&interface->parent);
      loop invariant context->numInterfaces>0 ==> (interface->parent==\null || \object_pointer(interface->parent));
      loop invariant \at(interface->vlanId,Pre)!=0 ==> interface==\at(interface,Pre);
      loop invariant context->numInterfaces>0 && \at(interface->parent,Pre)==\null ==> interface==\at(interface,Pre);
      loop assigns i,interface;
      loop variant context->numInterfaces-i;
   */
   for(i = 0; i < context->numInterfaces; i++)
   {
      //Valid VLAN identifier?
      if(interface->vlanId != 0 || interface->parent == NULL)
      {
         break;
      }

      //Point to the interface on top of which the virtual interface runs
      //@ assert nicParentReachable(\at(interface,Pre),interface->parent);
      interface = interface->parent;
   }

   //Return VLAN identifier
   return interface->vlanId;
#else
   //VLAN is not supported
   return 0;
#endif
}


/**
 * @brief Retrieve VMAN identifier
 * @param[in] interface Pointer to the network interface
 * @return VMAN identifier
 **/

/*@
#if (ETH_VMAN_SUPPORT == ENABLED)
   requires \valid_read(interface);
   requires \initialized(&interface->vmanId);
   requires \initialized(&interface->netContext);
   requires \valid_read(interface->netContext);
   requires \initialized(&interface->netContext->numInterfaces);
   requires interface->netContext->numInterfaces>0 ==> \initialized(&interface->netContext->interfaces);
   requires interface->netContext->numInterfaces>0 ==> \valid_read(interface->netContext->interfaces + (0 .. interface->netContext->numInterfaces-1));
   requires interface->netContext->numInterfaces>0 ==> (\exists integer k;0<=k<interface->netContext->numInterfaces && interface==interface->netContext->interfaces+k);
   requires \forall integer k;0<=k<interface->netContext->numInterfaces ==> \initialized(&interface->netContext->interfaces[k].parent) && \initialized(&interface->netContext->interfaces[k].vmanId);
   requires \forall integer k;0<=k<interface->netContext->numInterfaces ==> (interface->netContext->interfaces[k].parent==\null || (\exists integer j;0<=j<interface->netContext->numInterfaces && interface->netContext->interfaces[k].parent==interface->netContext->interfaces+j));
   terminates \true;
   exits \false;
   ensures interface->vmanId!=0 ==> \result==interface->vmanId;
   ensures interface->netContext->numInterfaces>0 && interface->parent==\null ==> \result==interface->vmanId;
   ensures \exists NetInterface *node;nicParentReachable(interface,node) && \valid_read(node) && \initialized(&node->vmanId) && \result==node->vmanId;
   behavior zero:
      assumes interface->netContext->numInterfaces==0;
      assigns \result \from interface->vmanId,indirect:interface,indirect:interface->netContext,indirect:interface->netContext->numInterfaces;
      ensures \result==interface->vmanId;
   behavior pool:
      assumes interface->netContext->numInterfaces>0;
      assigns \result \from interface->netContext->interfaces[0 .. interface->netContext->numInterfaces-1].vmanId,indirect:interface->netContext->interfaces[0 .. interface->netContext->numInterfaces-1].vmanId,indirect:interface,indirect:interface->netContext,indirect:interface->netContext->numInterfaces,indirect:interface->netContext->interfaces,indirect:interface->netContext->interfaces[0 .. interface->netContext->numInterfaces-1].parent;
      ensures \exists integer k;0<=k<interface->netContext->numInterfaces && \result==interface->netContext->interfaces[k].vmanId;
   complete behaviors;
   disjoint behaviors;
#else
   terminates \true;
   exits \false;
   assigns \result \from \nothing;
   ensures \result==0;
#endif
*/
uint16_t nicGetVmanId(NetInterface *interface)
{
#if (ETH_VMAN_SUPPORT == ENABLED)
   uint_t i;
   NetContext *context;

   //Point to the TCP/IP stack context
   context = interface->netContext;

   //A virtual interface can inherit from multiple parent interfaces
   /*@
      loop invariant 0<=i<=context->numInterfaces;
      loop invariant \valid_read(interface);
      loop invariant \initialized(&interface->vmanId);
      loop invariant nicParentReachable(\at(interface,Pre),interface);
      loop invariant context->numInterfaces==0 ==> interface==\at(interface,Pre);
      loop invariant context->numInterfaces>0 ==> (\exists integer k;0<=k<context->numInterfaces && interface==context->interfaces+k);
      loop invariant context->numInterfaces>0 ==> \initialized(&interface->parent);
      loop invariant context->numInterfaces>0 ==> (interface->parent==\null || \object_pointer(interface->parent));
      loop invariant \at(interface->vmanId,Pre)!=0 ==> interface==\at(interface,Pre);
      loop invariant context->numInterfaces>0 && \at(interface->parent,Pre)==\null ==> interface==\at(interface,Pre);
      loop assigns i,interface;
      loop variant context->numInterfaces-i;
   */
   for(i = 0; i < context->numInterfaces; i++)
   {
      //Valid VMAN identifier?
      if(interface->vmanId != 0 || interface->parent == NULL)
      {
         break;
      }

      //Point to the interface on top of which the virtual interface runs
      //@ assert nicParentReachable(\at(interface,Pre),interface->parent);
      interface = interface->parent;
   }

   //Return VMAN identifier
   return interface->vmanId;
#else
   //VMAN is not supported
   return 0;
#endif
}


/**
 * @brief Test parent/child relationship between 2 interfaces
 * @param[in] interface Pointer to the child interface
 * @param[in] parent Pointer to the parent interface
 * @return TRUE is an existing parent/child relationship is found, else FALSE
 **/

/*@
#if (ETH_VIRTUAL_IF_SUPPORT == ENABLED || ETH_VLAN_SUPPORT == ENABLED || ETH_PORT_TAGGING_SUPPORT == ENABLED)
   requires \valid_read(interface);
   requires \initialized(&interface->netContext);
   requires \valid_read(interface->netContext);
   requires \initialized(&interface->netContext->numInterfaces);
   requires interface->netContext->numInterfaces>0 ==> (parent==\null || \object_pointer(parent));
   requires interface->netContext->numInterfaces>0 ==> \initialized(&interface->netContext->interfaces);
   requires interface->netContext->numInterfaces>0 ==> \valid_read(interface->netContext->interfaces + (0 .. interface->netContext->numInterfaces-1));
   requires interface->netContext->numInterfaces>0 ==> (\exists integer k;0<=k<interface->netContext->numInterfaces && interface==interface->netContext->interfaces+k);
   requires \forall integer k;0<=k<interface->netContext->numInterfaces ==> \initialized(&interface->netContext->interfaces[k].parent);
   requires \forall integer k;0<=k<interface->netContext->numInterfaces ==> (interface->netContext->interfaces[k].parent==\null || (\exists integer j;0<=j<interface->netContext->numInterfaces && interface->netContext->interfaces[k].parent==interface->netContext->interfaces+j));
   terminates \true;
   exits \false;
   ensures \result==FALSE || \result==TRUE;
   ensures \result==TRUE ==> nicParentReachable(interface,parent);
   ensures parent==\null ==> \result==FALSE;
   ensures interface->netContext->numInterfaces>0 && interface==parent ==> \result==TRUE;
   ensures interface->netContext->numInterfaces>0 && interface->parent==\null ==> \result==(interface==parent ? TRUE : FALSE);
   behavior zero:
      assumes interface->netContext->numInterfaces==0;
      assigns \result \from indirect:interface,indirect:interface->netContext,indirect:interface->netContext->numInterfaces;
      ensures \result==FALSE;
   behavior pool:
      assumes interface->netContext->numInterfaces>0;
      assigns \result \from indirect:interface,indirect:parent,indirect:interface->netContext,indirect:interface->netContext->numInterfaces,indirect:interface->netContext->interfaces,indirect:interface->netContext->interfaces[0 .. interface->netContext->numInterfaces-1].parent;
   complete behaviors;
   disjoint behaviors;
#else
   requires interface==\null || \object_pointer(interface);
   requires parent==\null || \object_pointer(parent);
   terminates \true;
   exits \false;
   assigns \result \from indirect:interface,indirect:parent;
   ensures \result==(interface==parent ? TRUE : FALSE);
#endif
*/
bool_t nicIsParentInterface(NetInterface *interface, NetInterface *parent)
{
#if (ETH_VIRTUAL_IF_SUPPORT == ENABLED || ETH_VLAN_SUPPORT == ENABLED || \
   ETH_PORT_TAGGING_SUPPORT == ENABLED)
   uint_t i;
   bool_t flag;
   NetContext *context;

   //Point to the TCP/IP stack context
   context = interface->netContext;

   //Iterate through the parent interfaces
   /*@
      loop invariant 0<=i<=context->numInterfaces;
      loop invariant flag==FALSE;
      loop invariant \valid_read(interface);
      loop invariant nicParentReachable(\at(interface,Pre),interface);
      loop invariant context->numInterfaces==0 ==> interface==\at(interface,Pre);
      loop invariant context->numInterfaces>0 ==> (\exists integer k;0<=k<context->numInterfaces && interface==context->interfaces+k);
      loop invariant context->numInterfaces>0 ==> \initialized(&interface->parent);
      loop invariant context->numInterfaces>0 ==> (interface->parent==\null || \object_pointer(interface->parent));
      loop invariant parent==\at(interface,Pre) ==> i==0 && interface==\at(interface,Pre);
      loop invariant context->numInterfaces>0 && \at(interface->parent,Pre)==\null ==> i==0 && interface==\at(interface,Pre);
      loop assigns i,interface,flag;
      loop variant context->numInterfaces-i;
   */
   for(flag = FALSE, i = 0; i < context->numInterfaces; i++)
   {
      //Any parent/child relationship?
      if(interface == parent)
      {
         flag = TRUE;
         break;
      }

      //Last interface in the list?
      if(interface->parent == NULL)
      {
         break;
      }

      //Point to the interface on top of which the virtual interface runs
      //@ assert nicParentReachable(\at(interface,Pre),interface->parent);
      interface = interface->parent;
   }

   //Return TRUE is an existing parent/child relationship is found
   return flag;
#else
   //Virtual interfaces are not supported
   return (interface == parent) ? TRUE : FALSE;
#endif
}


/**
 * @brief Network controller timer handler
 *
 * This routine is periodically called by the TCP/IP stack to
 * handle periodic operations such as polling the link state
 *
 * @param[in] interface Underlying network interface
 **/

/*@
#ifdef FRAMAC_NIC_TICK_LOOPBACK_MODEL
   //Dispatch pilot using existing loopback implementations. Hardware callbacks
   //are outside this profile; a compatible C function type alone is insufficient.
   requires \valid_read(interface);
   requires \initialized(&interface->nicDriver);
   requires interface->nicDriver != \null ==> \initialized(&interface->configured);
   requires interface->nicDriver == \null || \valid_read(interface->nicDriver);
   requires interface->nicDriver != \null ==>
      \initialized(&interface->nicDriver->disableIrq) &&
      \initialized(&interface->nicDriver->tick) &&
      \initialized(&interface->nicDriver->enableIrq);
   requires interface->nicDriver != \null ==>
      interface->nicDriver->disableIrq == loopbackDriverDisableIrq &&
      interface->nicDriver->tick == loopbackDriverTick &&
      interface->nicDriver->enableIrq == loopbackDriverEnableIrq;
   terminates \true;
   exits \false;
   assigns \nothing;
#else
   terminates \false;
   exits \true;
#endif
*/
void nicTick(NetInterface *interface)
{
   //Valid NIC driver?
   if(interface->nicDriver != NULL)
   {
      //Disable interrupts
      /*@
#ifdef FRAMAC_NIC_TICK_LOOPBACK_MODEL
         calls loopbackDriverDisableIrq;
#else
         assert \true;
#endif
      */
      interface->nicDriver->disableIrq(interface);

      //Handle periodic operations
      /*@
#ifdef FRAMAC_NIC_TICK_LOOPBACK_MODEL
         calls loopbackDriverTick;
#else
         assert \true;
#endif
      */
      interface->nicDriver->tick(interface);

      //Re-enable interrupts if necessary
      if(interface->configured)
      {
         /*@
#ifdef FRAMAC_NIC_TICK_LOOPBACK_MODEL
         calls loopbackDriverEnableIrq;
#else
         assert \true;
#endif
      */
         interface->nicDriver->enableIrq(interface);
      }
   }
}


/**
 * @brief Send a packet to the network controller
 * @param[in] interface Underlying network interface
 * @param[in] buffer Multi-part buffer containing the data to send
 * @param[in] offset Offset to the first data byte
 * @param[in] ancillary Additional options passed to the stack along with
 *   the packet
 * @return Error code
 **/

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t nicSendPacket(NetInterface *interface, const NetBuffer *buffer,
   size_t offset, NetTxAncillary *ancillary)
{
   error_t error;
   bool_t status;
   NetContext *context;

#if (TRACE_LEVEL >= TRACE_LEVEL_DEBUG)
   //Retrieve the length of the packet
   size_t length = netBufferGetLength(buffer) - offset;

   //Debug message
   TRACE_DEBUG("Sending packet (%" PRIuSIZE " bytes)...\r\n", length);
   TRACE_DEBUG_NET_BUFFER("  ", buffer, offset, length);
#endif

   //Point to the TCP/IP stack context
   context = interface->netContext;

   //Gather entropy
   context->entropy += netGetSystemTickCount();

   //Check whether the interface is enabled for operation
   if(interface->configured && interface->nicDriver != NULL)
   {
      //Loopback interface?
      if(interface->nicDriver->type == NIC_TYPE_LOOPBACK)
      {
         //The loopback interface is always available
         status = TRUE;
      }
      else
      {
         //Wait for the transmitter to be ready to send
         status = osWaitForEvent(&interface->nicTxEvent, NIC_MAX_BLOCKING_TIME);
      }

      //Check whether the specified event is in signaled state
      if(status)
      {
         //Disable interrupts
         interface->nicDriver->disableIrq(interface);

         //Send the packet
         error = interface->nicDriver->sendPacket(interface, buffer, offset,
            ancillary);

         //Re-enable interrupts if necessary
         if(interface->configured)
         {
            interface->nicDriver->enableIrq(interface);
         }
      }
      else
      {
         //If the transmitter is busy, then drop the packet
         error = NO_ERROR;
      }
   }
   else
   {
      //Report an error
      error = ERROR_INVALID_INTERFACE;
   }

   //Return status code
   return error;
}


/**
 * @brief Configure MAC address filtering
 * @param[in] interface Underlying network interface
 * @return Error code
 **/

/*@
   requires \valid_read(&interface->nicDriver);
   requires \initialized(&interface->nicDriver);
   terminates interface->nicDriver == \null;
#ifdef FRAMAC_NIC_REGISTER_MODEL
   // A conditional default frame avoids losing the no-driver case when WP
   // combines behavior frames. The range is empty for a null driver.
   assigns (&proofNicDeviceState)[0 .. (interface->nicDriver == \null ? -1 : 0)],
      \result;
#endif
   behavior no_driver:
      assumes interface->nicDriver == \null;
      exits \false;
      assigns \result \from \nothing;
      ensures \result == ERROR_INVALID_INTERFACE;
   behavior driver:
      assumes interface->nicDriver != \null;
      exits \true;
#ifdef FRAMAC_NIC_REGISTER_MODEL
      // Explicit external assumption: device effects are represented by this
      // ghost token; callbacks preserve ordinary C memory. See nic_registers.h.
      // This frame is not a verification of any concrete MMIO driver.
      assigns proofNicDeviceState, \result;
      allocates \nothing;
      frees \nothing;
#else
      // Device callbacks need their own implementations/contracts.
#endif
   complete behaviors;
   disjoint behaviors;
*/
error_t nicUpdateMacAddrFilter(NetInterface *interface)
{
   error_t error;

   //Valid NIC driver?
   if(interface->nicDriver != NULL)
   {
      //Disable interrupts
      interface->nicDriver->disableIrq(interface);

      //Update MAC filter table
      error = interface->nicDriver->updateMacAddrFilter(interface);

      //Re-enable interrupts if necessary
      if(interface->configured)
      {
         interface->nicDriver->enableIrq(interface);
      }
   }
   else
   {
      //Report an error
      error = ERROR_INVALID_INTERFACE;
   }

   //Return status code
   return error;
}


/**
 * @brief Handle a packet received by the network controller
 * @param[in] interface Underlying network interface
 * @param[in] packet Incoming packet to process
 * @param[in] length Total packet length
 * @param[in] ancillary Additional options passed to the stack along with
 *   the packet
 **/

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void nicProcessPacket(NetInterface *interface, uint8_t *packet, size_t length,
   NetRxAncillary *ancillary)
{
   NicType type;
   NetContext *context;

   //Point to the TCP/IP stack context
   context = interface->netContext;

   //Gather entropy
   context->entropy += netGetSystemTickCount();

   //Check whether the interface is enabled for operation
   if(interface->configured)
   {
      //Re-enable interrupts
      interface->nicDriver->enableIrq(interface);

      //Debug message
      TRACE_DEBUG("Packet received (%" PRIuSIZE " bytes)...\r\n", length);
      TRACE_DEBUG_ARRAY("  ", packet, length);

      //Retrieve network interface type
      type = interface->nicDriver->type;

#if (ETH_SUPPORT == ENABLED)
      //Ethernet interface?
      if(type == NIC_TYPE_ETHERNET)
      {
         //Process incoming Ethernet frame
         ethProcessFrame(interface, packet, length, ancillary);
      }
      else
#endif
#if (PPP_SUPPORT == ENABLED)
      //PPP interface?
      if(type == NIC_TYPE_PPP)
      {
         //Process incoming PPP frame
         pppProcessFrame(interface, packet, length, ancillary);
      }
      else
#endif
#if (IPV4_SUPPORT == ENABLED)
      //IPv4 interface?
      if(type == NIC_TYPE_IPV4)
      {
         //Process incoming IPv4 packet
         ipv4ProcessPacket(interface, (Ipv4Header *) packet, length,
            ancillary);
      }
      else
#endif
#if (IPV6_SUPPORT == ENABLED)
      //6LoWPAN interface?
      if(type == NIC_TYPE_6LOWPAN)
      {
         NetBuffer1 buffer;

         //The incoming packet fits in a single chunk
         buffer.chunkCount = 1;
         buffer.maxChunkCount = 1;
         buffer.chunk[0].address = packet;
         buffer.chunk[0].length = (uint16_t) length;
         buffer.chunk[0].size = 0;

         //Process incoming IPv6 packet
         ipv6ProcessPacket(interface, (NetBuffer *) &buffer, 0, ancillary);
      }
      else
#endif
#if (NET_LOOPBACK_IF_SUPPORT == ENABLED)
      //Loopback interface?
      if(type == NIC_TYPE_LOOPBACK)
      {
#if (IPV4_SUPPORT == ENABLED)
         //IPv4 packet received?
         if(length >= sizeof(Ipv4Header) && (packet[0] >> 4) == 4)
         {
            error_t error;
            uint_t i;
            Ipv4Header *header;

            //Point to the IPv4 header
            header = (Ipv4Header *) packet;

            //Loop through network interfaces
            for(i = 0; i < context->numInterfaces; i++)
            {
               //Multicast packet?
               if(ipv4IsMulticastAddr(header->destAddr))
               {
                  //Multicast address filtering
                  error = ipv4MulticastFilter(&context->interfaces[i],
                     header->destAddr, header->srcAddr);
               }
               else
               {
                  //Unicast address filtering
                  error = ipv4CheckDestAddr(&context->interfaces[i],
                     header->destAddr);
               }

               //Valid destination address?
               if(!error)
               {
                  //Process incoming IPv4 packet
                  ipv4ProcessPacket(&context->interfaces[i],
                     (Ipv4Header *) packet, length, ancillary);
               }
            }
         }
         else
#endif
#if (IPV6_SUPPORT == ENABLED)
         //IPv6 packet received?
         if(length >= sizeof(Ipv6Header) && (packet[0] >> 4) == 6)
         {
            error_t error;
            uint_t i;
            NetBuffer1 buffer;
            Ipv6Header *header;

            //Point to the IPv6 header
            header = (Ipv6Header *) packet;

            //Loop through network interfaces
            for(i = 0; i < context->numInterfaces; i++)
            {
               //Multicast packet?
               if(ipv6IsMulticastAddr(&header->destAddr))
               {
                  //Multicast address filtering
                  error = ipv6MulticastFilter(&context->interfaces[i],
                     &header->destAddr, &header->srcAddr);
               }
               else
               {
                  //Unicast address filtering
                  error = ipv6CheckDestAddr(&context->interfaces[i],
                     &header->destAddr);
               }

               //Valid destination address?
               if(!error)
               {
                  //The incoming packet fits in a single chunk
                  buffer.chunkCount = 1;
                  buffer.maxChunkCount = 1;
                  buffer.chunk[0].address = packet;
                  buffer.chunk[0].length = (uint16_t) length;
                  buffer.chunk[0].size = 0;

                  //Process incoming IPv6 packet
                  ipv6ProcessPacket(&context->interfaces[i],
                     (NetBuffer *) &buffer, 0, ancillary);
               }
            }
         }
         else
#endif
         {
            //Invalid version number
         }
      }
      else
#endif
      //Unknown interface type?
      {
         //Silently discard the received packet
      }

      //Disable interrupts
      interface->nicDriver->disableIrq(interface);
   }
}


/**
 * @brief Process link state change notification
 * @param[in] interface Underlying network interface
 **/

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void nicNotifyLinkChange(NetInterface *interface)
{
   uint_t i;
   NetContext *context;
   NetInterface *physicalInterface;
   NetInterface *virtualInterface;

   //Point to the TCP/IP stack context
   context = interface->netContext;

   //Gather entropy
   context->entropy += netGetSystemTickCount();

   //Point to the physical interface
   physicalInterface = nicGetPhysicalInterface(interface);

   //Re-enable interrupts if necessary
   if(physicalInterface->configured)
   {
      physicalInterface->nicDriver->enableIrq(physicalInterface);
   }

   //Loop through network interfaces
   for(i = 0; i < context->numInterfaces; i++)
   {
      //Point to the current interface
      virtualInterface = &context->interfaces[i];

      //Check whether the current virtual interface is attached to the physical
      //interface
      if(nicIsParentInterface(virtualInterface, interface) &&
         nicGetSwitchPort(virtualInterface) == nicGetSwitchPort(interface))
      {
         //Set operation mode
         virtualInterface->linkSpeed = interface->linkSpeed;
         virtualInterface->duplexMode = interface->duplexMode;

         //Update link state
         virtualInterface->linkState = interface->linkState;

         //Process link state change event
         netProcessLinkChange(virtualInterface);
      }
   }

   //Disable interrupts
   physicalInterface->nicDriver->disableIrq(physicalInterface);
}
