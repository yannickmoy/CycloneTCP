/**
 * @file ndp_router_adv.c
 * @brief Router advertisement service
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
#define TRACE_LEVEL NDP_TRACE_LEVEL

//Dependencies
#include "core/net.h"
#include "ipv6/ipv6_multicast.h"
#include "ipv6/ndp_router_adv.h"
#include "ipv6/ndp_router_adv_misc.h"
#include "debug.h"

//Check TCP/IP stack configuration
#if (IPV6_SUPPORT == ENABLED && NDP_ROUTER_ADV_SUPPORT == ENABLED)


/**
 * @brief Initialize settings with default values
 * @param[out] settings Structure that contains the RA service configuration variables
 **/

/*@
   requires \valid(settings);
   terminates \true;
   exits \false;
   assigns settings->interface, settings->maxRtrAdvInterval, settings->minRtrAdvInterval, settings->curHopLimit, settings->managedFlag, settings->otherConfigFlag, settings->homeAgentFlag, settings->preference, settings->proxyFlag, settings->defaultLifetime, settings->reachableTime, settings->retransTimer, settings->linkMtu, settings->prefixList, settings->prefixListLength, settings->routeList, settings->routeListLength, settings->contextList, settings->contextListLength, settings->addOptionsCallback \from indirect:settings;
   ensures settings->interface==\null;
   ensures \initialized(&settings->interface);
   ensures settings->maxRtrAdvInterval==NDP_MAX_RTR_ADVERT_INTERVAL;
   ensures \initialized(&settings->maxRtrAdvInterval);
   ensures settings->minRtrAdvInterval==NDP_MAX_RTR_ADVERT_INTERVAL / 3;
   ensures \initialized(&settings->minRtrAdvInterval);
   ensures settings->curHopLimit==0;
   ensures \initialized(&settings->curHopLimit);
   ensures settings->managedFlag==FALSE;
   ensures \initialized(&settings->managedFlag);
   ensures settings->otherConfigFlag==FALSE;
   ensures \initialized(&settings->otherConfigFlag);
   ensures settings->homeAgentFlag==FALSE;
   ensures \initialized(&settings->homeAgentFlag);
   ensures settings->preference==NDP_ROUTER_SEL_PREFERENCE_MEDIUM;
   ensures \initialized(&settings->preference);
   ensures settings->proxyFlag==FALSE;
   ensures \initialized(&settings->proxyFlag);
   ensures settings->defaultLifetime==3 * (NDP_MAX_RTR_ADVERT_INTERVAL / 1000);
   ensures \initialized(&settings->defaultLifetime);
   ensures settings->reachableTime==0;
   ensures \initialized(&settings->reachableTime);
   ensures settings->retransTimer==0;
   ensures \initialized(&settings->retransTimer);
   ensures settings->linkMtu==0;
   ensures \initialized(&settings->linkMtu);
   ensures settings->prefixList==\null;
   ensures \initialized(&settings->prefixList);
   ensures settings->prefixListLength==0;
   ensures \initialized(&settings->prefixListLength);
   ensures settings->routeList==\null;
   ensures \initialized(&settings->routeList);
   ensures settings->routeListLength==0;
   ensures \initialized(&settings->routeListLength);
   ensures settings->contextList==\null;
   ensures \initialized(&settings->contextList);
   ensures settings->contextListLength==0;
   ensures \initialized(&settings->contextListLength);
   ensures settings->addOptionsCallback==\null;
   ensures \initialized(&settings->addOptionsCallback);
*/
void ndpRouterAdvGetDefaultSettings(NdpRouterAdvSettings *settings)
{
   //Underlying network interface
   settings->interface = NULL;

   //The maximum time allowed between sending unsolicited multicast Router
   //Advertisements from the interface
   settings->maxRtrAdvInterval = NDP_MAX_RTR_ADVERT_INTERVAL;

   //The minimum time allowed between sending unsolicited multicast Router
   //Advertisements from the interface
   settings->minRtrAdvInterval = NDP_MAX_RTR_ADVERT_INTERVAL / 3;

   //The default value to be placed in the Cur Hop Limit field in the Router
   //Advertisement messages sent by the router
   settings->curHopLimit = 0;

   //The value to be placed in the Managed Address Configuration flag in the
   //Router Advertisement
   settings->managedFlag = FALSE;

   //The value to be placed in the Other Configuration flag in the Router
   //Advertisement
   settings->otherConfigFlag = FALSE;

   //The value to be placed in the Mobile IPv6 Home Agent flag in the Router
   //Advertisement
   settings->homeAgentFlag = FALSE;

   //The value to be placed in the Router Selection Preferences field in the
   //Router Advertisement
   settings->preference = NDP_ROUTER_SEL_PREFERENCE_MEDIUM;

   //The value to be placed in the Neighbor Discovery Proxy flag in the Router
   //Advertisement
   settings->proxyFlag = FALSE;

   //The value to be placed in the Router Lifetime field of Router
   //Advertisements sent from the interface
   settings->defaultLifetime = 3 * (NDP_MAX_RTR_ADVERT_INTERVAL / 1000);

   //The value to be placed in the Reachable Time field in the Router
   //Advertisement messages sent by the router
   settings->reachableTime = 0;

   //The value to be placed in the Retrans Timer field in the Router
   //Advertisement messages sent by the router
   settings->retransTimer = 0;

   //The value to be placed in the MTU option sent by the router
   settings->linkMtu = 0;

   //A list of prefixes to be placed in Prefix Information options (PIO) in
   //Router Advertisement messages sent from the interface
   settings->prefixList = NULL;
   settings->prefixListLength = 0;

   //A list of routes to be placed in Route Information options (RIO) in
   //Router Advertisement messages sent from the interface
   settings->routeList = NULL;
   settings->routeListLength = 0;

   //A list of header compression contexts to be placed in the 6LoWPAN Context
   //options (6CO) in Router Advertisement messages sent from the interface
   settings->contextList = NULL;
   settings->contextListLength = 0;

   //Add Router Advertisement options callback
   settings->addOptionsCallback = NULL;
}


/**
 * @brief RA service initialization
 * @param[in] context Pointer to the RA service context
 * @param[in] settings RA service configuration variables
 * @return Error code
 **/

/*@
   requires context == \null || \valid(context);
   requires context == \null || settings == \null || \valid_read(settings);
   requires context == \null || settings == \null || \initialized(&settings->addOptionsCallback);
   requires context == \null || settings == \null || \initialized(&settings->contextList);
   requires context == \null || settings == \null || \initialized(&settings->contextListLength);
   requires context == \null || settings == \null || \initialized(&settings->curHopLimit);
   requires context == \null || settings == \null || \initialized(&settings->defaultLifetime);
   requires context == \null || settings == \null || \initialized(&settings->homeAgentFlag);
   requires context == \null || settings == \null || \initialized(&settings->interface);
   requires context == \null || settings == \null || \initialized(&settings->linkMtu);
   requires context == \null || settings == \null || \initialized(&settings->managedFlag);
   requires context == \null || settings == \null || \initialized(&settings->maxRtrAdvInterval);
   requires context == \null || settings == \null || \initialized(&settings->minRtrAdvInterval);
   requires context == \null || settings == \null || \initialized(&settings->otherConfigFlag);
   requires context == \null || settings == \null || \initialized(&settings->preference);
   requires context == \null || settings == \null || \initialized(&settings->prefixList);
   requires context == \null || settings == \null || \initialized(&settings->prefixListLength);
   requires context == \null || settings == \null || \initialized(&settings->proxyFlag);
   requires context == \null || settings == \null || \initialized(&settings->reachableTime);
   requires context == \null || settings == \null || \initialized(&settings->retransTimer);
   requires context == \null || settings == \null || \initialized(&settings->routeList);
   requires context == \null || settings == \null || \initialized(&settings->routeListLength);
   requires context == \null || settings == \null || settings->interface == \null || \valid(settings->interface);
   requires context == \null || settings == \null || settings->interface == \null || \initialized(&settings->interface->netContext);
   requires context == \null || settings == \null || settings->interface == \null || \valid(settings->interface->netContext);
   requires context == \null || settings == \null || settings->interface == \null || \separated(context, settings, settings->interface);
#if defined(_OS_PORT_NONE_H) && NDP_TRACE_LEVEL == 0
   terminates \true;
   exits \false;
   behavior null_parameters:
      assumes context == \null || settings == \null;
      assigns \nothing;
   behavior null_interface:
      assumes context != \null && settings != \null && settings->interface == \null;
      assigns \nothing;
   behavior initialized_interface:
      assumes context != \null && settings != \null && settings->interface != \null;
      assigns *context, settings->interface->ndpRouterAdvContext;
      ensures \result == NO_ERROR ==> \initialized(context);
   complete behaviors;
   disjoint behaviors;
#else
   terminates \false;
   exits \true;
#endif
*/
error_t ndpRouterAdvInit(NdpRouterAdvContext *context,
   const NdpRouterAdvSettings *settings)
{
   NetInterface *interface;

   //Debug message
   TRACE_INFO("Initializing Router Advertisement service...\r\n");

   //Ensure the parameters are valid
   if(context == NULL || settings == NULL)
   {
      return ERROR_INVALID_PARAMETER;
   }

   //Invalid network interface?
   if(settings->interface == NULL)
   {
      return ERROR_INVALID_PARAMETER;
   }

   //Point to the underlying network interface
   interface = settings->interface;

   //Clear the RA service context
   osMemset(context, 0, sizeof(NdpRouterAdvContext));

   //Attach TCP/IP stack context
   context->netContext = settings->interface->netContext;

   //Save user settings
   context->interface = settings->interface;
   context->maxRtrAdvInterval = settings->maxRtrAdvInterval;
   context->minRtrAdvInterval = settings->minRtrAdvInterval;
   context->curHopLimit = settings->curHopLimit;
   context->managedFlag = settings->managedFlag;
   context->otherConfigFlag = settings->otherConfigFlag;
   context->homeAgentFlag = settings->homeAgentFlag;
   context->preference = settings->preference;
   context->proxyFlag = settings->proxyFlag;
   context->defaultLifetime = settings->defaultLifetime;
   context->reachableTime = settings->reachableTime;
   context->retransTimer = settings->retransTimer;
   context->linkMtu = settings->linkMtu;
   context->prefixList = settings->prefixList;
   context->prefixListLength = settings->prefixListLength;
   context->routeList = settings->routeList;
   context->routeListLength = settings->routeListLength;
   context->contextList = settings->contextList;
   context->contextListLength = settings->contextListLength;
   context->addOptionsCallback = settings->addOptionsCallback;

   //The RA service is currently disabled on the interface
   context->running = FALSE;

   //Get exclusive access
   netLock(context->netContext);
   //Attach the RA service context to the network interface
   interface->ndpRouterAdvContext = context;
   //Release exclusive access
   netUnlock(context->netContext);

   //Successful initialization
   return NO_ERROR;
}


/**
 * @brief Start RA service
 * @param[in] context Pointer to the RA service context
 * @return Error code
 **/

/*@
   requires context == \null || \valid(context);
   requires context == \null || \initialized(&context->netContext);
   requires context == \null || \valid(context->netContext);
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t ndpRouterAdvStart(NdpRouterAdvContext *context)
{
   error_t error;
   NetInterface *interface;

   //Make sure the RA service context is valid
   if(context == NULL)
   {
      return ERROR_INVALID_PARAMETER;
   }

   //Debug message
   TRACE_INFO("Starting Router Advertisement service...\r\n");

   //Get exclusive access
   netLock(context->netContext);

   //Check whether the service is running
   if(!context->running)
   {
      //Point to the underlying network interface
      interface = context->interface;

      //Join the All-Routers multicast address
      error = ipv6JoinMulticastGroup(interface,
         &IPV6_LINK_LOCAL_ALL_ROUTERS_ADDR);

      //Successful membership registration?
      if(!error)
      {
         //Reset variables
         context->timestamp = osGetSystemTime();
         context->timeout = 0;
         context->routerAdvCount = 0;

         //Enable the router to forward packets to or from the interface
         interface->ipv6Context.isRouter = TRUE;

         //Default Hop Limit value
         if(context->curHopLimit != 0)
         {
            interface->ipv6Context.curHopLimit = context->curHopLimit;
         }

         //The time a node assumes a neighbor is reachable
         if(context->reachableTime != 0)
         {
            interface->ndpContext.reachableTime = context->reachableTime;
         }

         //The time between retransmissions of NS messages
         if(context->retransTimer != 0)
         {
            interface->ndpContext.retransTimer = context->retransTimer;
         }

         //Start transmitting Router Advertisements
         context->running = TRUE;
      }
   }
   else
   {
      //The service is already running...
      error = NO_ERROR;
   }

   //Release exclusive access
   netUnlock(context->netContext);

   //Return status code
   return error;
}


/**
 * @brief Stop RA service
 * @param[in] context Pointer to the RA service context
 * @return Error code
 **/

/*@
   requires context == \null || \valid(context);
   requires context == \null || \initialized(&context->netContext);
   requires context == \null || \valid(context->netContext);
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t ndpRouterAdvStop(NdpRouterAdvContext *context)
{
   error_t error;
   NetInterface *interface;

   //Make sure the RA service context is valid
   if(context == NULL)
   {
      return ERROR_INVALID_PARAMETER;
   }

   //Debug message
   TRACE_INFO("Stopping Router Advertisement service...\r\n");

   //Get exclusive access
   netLock(context->netContext);

   //Check whether the service is running
   if(context->running)
   {
      //Point to the underlying network interface
      interface = context->interface;

      //The router should transmit one or more final multicast Router
      //Advertisements with a Router Lifetime field of zero
      ndpSendRouterAdv(context, 0);

      //Leave the All-Routers multicast address
      error = ipv6LeaveMulticastGroup(interface,
         &IPV6_LINK_LOCAL_ALL_ROUTERS_ADDR);

      //Restore default parameters
      interface->ipv6Context.curHopLimit = interface->ipv6Context.defaultHopLimit;
      interface->ndpContext.reachableTime = NDP_REACHABLE_TIME;
      interface->ndpContext.retransTimer = NDP_RETRANS_TIMER;

      //Stop transmitting Router Advertisements
      context->running = FALSE;
   }
   else
   {
      //The service is not running...
      error = NO_ERROR;
   }

   //Release exclusive access
   netUnlock(context->netContext);

   //Return status code
   return error;
}


/**
 * @brief Release RA service
 * @param[in] context Pointer to the RA service context
 **/

/*@
   requires context == \null || \valid(context);
   requires context == \null || \initialized(&context->netContext);
   requires context == \null || \valid(context->netContext);
   requires context == \null || \initialized(&context->interface);
   requires context == \null || \valid(context->interface);
   requires context == \null || \separated(context, context->interface);
#if defined(_OS_PORT_NONE_H)
   terminates \true;
   exits \false;
   behavior null_context:
      assumes context == \null;
      assigns \nothing;
   behavior active_context:
      assumes context != \null;
      assigns *context, context->interface->ndpRouterAdvContext;
      ensures \initialized(context);
   complete behaviors;
   disjoint behaviors;
#else
   terminates \false;
   exits \true;
#endif
*/
void ndpRouterAdvDeinit(NdpRouterAdvContext *context)
{
   NetInterface *interface;

   //Make sure the RA service context is valid
   if(context != NULL)
   {
      //Get exclusive access
      netLock(context->netContext);

      //Point to the underlying network interface
      interface = context->interface;
      //Detach the RA service context from the network interface
      interface->ndpRouterAdvContext = NULL;

      //Release exclusive access
      netUnlock(context->netContext);

      //Clear RA service context
      osMemset(context, 0, sizeof(NdpRouterAdvContext));
      //@ assert cleared_bytes: \initialized((unsigned char *)context + (0 .. sizeof(*context) - 1));
      //@ assert cleared_context: \initialized(context);
   }
}

#endif
