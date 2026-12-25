/**
 * @file slaac.c
 * @brief IPv6 Stateless Address Autoconfiguration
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
 * @section Description
 *
 * Stateless Address Autoconfiguration is a facility to allow devices to
 * configure themselves independently. Refer to the following RFCs for
 * complete details:
 * - RFC 4862: IPv6 Stateless Address Autoconfiguration
 * - RFC 6106: IPv6 Router Advertisement Options for DNS Configuration
 *
 * @author Oryx Embedded SARL (www.oryx-embedded.com)
 * @version 2.6.8
 **/

//Switch to the appropriate trace level
#define TRACE_LEVEL SLAAC_TRACE_LEVEL

//Dependencies
#include "core/net.h"
#include "core/ethernet.h"
#include "ipv6/ipv6.h"
#include "ipv6/ipv6_misc.h"
#include "ipv6/slaac.h"
#include "ipv6/slaac_misc.h"
#include "debug.h"

//Check TCP/IP stack configuration
#if (IPV6_SUPPORT == ENABLED && SLAAC_SUPPORT == ENABLED)


/**
 * @brief Initialize settings with default values
 * @param[out] settings Structure that contains SLAAC settings
 **/

/*@
   requires \valid(settings);
   terminates \true;
   exits \false;
   assigns settings->interface, settings->manualDnsConfig, settings->linkChangeEvent, settings->parseRouterAdvCallback \from indirect:settings;
   ensures settings->interface==\null;
   ensures \initialized(&settings->interface);
   ensures settings->manualDnsConfig==FALSE;
   ensures \initialized(&settings->manualDnsConfig);
   ensures settings->linkChangeEvent==\null;
   ensures \initialized(&settings->linkChangeEvent);
   ensures settings->parseRouterAdvCallback==\null;
   ensures \initialized(&settings->parseRouterAdvCallback);
*/
void slaacGetDefaultSettings(SlaacSettings *settings)
{
   //Network interface to configure
   settings->interface = NULL;

   //Use the DNS servers specified by the RDNSS option
   settings->manualDnsConfig = FALSE;
   //Link state change event
   settings->linkChangeEvent = NULL;
   //Router Advertisement parsing callback
   settings->parseRouterAdvCallback = NULL;
}


/**
 * @brief SLAAC initialization
 * @param[in] context Pointer to the SLAAC context
 * @param[in] settings SLAAC specific settings
 * @return Error code
 **/

/*@
   requires context == \null || \valid(context);
   requires context == \null || settings == \null || \valid_read(settings);
   requires context == \null || settings == \null || \initialized(&settings->interface);
   requires context == \null || settings == \null || \initialized(&settings->linkChangeEvent);
   requires context == \null || settings == \null || \initialized(&settings->manualDnsConfig);
   requires context == \null || settings == \null || \initialized(&settings->parseRouterAdvCallback);
   requires context == \null || settings == \null || settings->interface == \null || \valid(settings->interface);
   requires context == \null || settings == \null || settings->interface == \null || \initialized(&settings->interface->netContext);
   requires context == \null || settings == \null || settings->interface == \null || \valid(settings->interface->netContext);
   requires context == \null || settings == \null || settings->interface == \null || \separated(context, settings, settings->interface);
#if defined(_OS_PORT_NONE_H) && SLAAC_TRACE_LEVEL == 0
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
      assigns *context, settings->interface->slaacContext;
      ensures \result == NO_ERROR ==> \initialized(context);
   complete behaviors;
   disjoint behaviors;
#else
   terminates \false;
   exits \true;
#endif
*/
error_t slaacInit(SlaacContext *context, const SlaacSettings *settings)
{
   NetInterface *interface;

   //Debug message
   TRACE_INFO("Initializing SLAAC...\r\n");

   //Ensure the parameters are valid
   if(context == NULL || settings == NULL)
   {
      return ERROR_INVALID_PARAMETER;
   }

   //The SLAAC service must be bound to a valid interface
   if(settings->interface == NULL)
   {
      return ERROR_INVALID_PARAMETER;
   }

   //Point to the underlying network interface
   interface = settings->interface;

   //Clear the SLAAC context
   osMemset(context, 0, sizeof(SlaacContext));

   //Attach TCP/IP stack context
   context->netContext = settings->interface->netContext;

   //Save user settings
   context->interface = settings->interface;
   context->manualDnsConfig = settings->manualDnsConfig;
   context->linkChangeEvent = settings->linkChangeEvent;
   context->parseRouterAdvCallback = settings->parseRouterAdvCallback;

   //SLAAC operation is currently suspended
   context->running = FALSE;

   //Get exclusive access
   netLock(context->netContext);
   //Attach the SLAAC context to the network interface
   interface->slaacContext = context;
   //Release exclusive access
   netUnlock(context->netContext);

   //Successful initialization
   return NO_ERROR;
}


/**
 * @brief Start SLAAC process
 * @param[in] context Pointer to the SLAAC context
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
error_t slaacStart(SlaacContext *context)
{
   NetInterface *interface;

   //Make sure the SLAAC context is valid
   if(context == NULL)
   {
      return ERROR_INVALID_PARAMETER;
   }

   //Debug message
   TRACE_INFO("Starting SLAAC...\r\n");

   //Get exclusive access
   netLock(context->netContext);

   //Point to the underlying network interface
   interface = context->interface;

   //Clear the list of IPv6 addresses
   ipv6FlushAddrList(interface);

   //Automatic DNS server configuration?
   if(!context->manualDnsConfig)
   {
      //Clear the list of DNS servers
      ipv6FlushDnsServerList(interface);
   }

   //Check if the link is up?
   if(interface->linkState)
   {
      //A link-local address is formed by combining the well-known
      //link-local prefix fe80::/10 with the interface identifier
      slaacGenerateLinkLocalAddr(context);
   }

   //Start SLAAC operation
   context->running = TRUE;

   //Release exclusive access
   netUnlock(context->netContext);

   //Successful processing
   return NO_ERROR;
}


/**
 * @brief Stop SLAAC process
 * @param[in] context Pointer to the SLAAC context
 * @return Error code
 **/

/*@
   requires context == \null || \valid(context);
   requires context == \null || \initialized(&context->netContext);
   requires context == \null || \valid(context->netContext);
#if defined(_OS_PORT_NONE_H) && SLAAC_TRACE_LEVEL == 0
   terminates \true;
   exits \false;
   behavior null_context:
      assumes context == \null;
      assigns \nothing;
      ensures \result == ERROR_INVALID_PARAMETER;
   behavior active_context:
      assumes context != \null;
      assigns context->running;
      ensures context->running == FALSE;
      ensures \result == NO_ERROR;
   complete behaviors;
   disjoint behaviors;
#else
   terminates \false;
   exits \true;
#endif
*/
error_t slaacStop(SlaacContext *context)
{
   //Make sure the SLAAC context is valid
   if(context == NULL)
   {
      return ERROR_INVALID_PARAMETER;
   }

   //Debug message
   TRACE_INFO("Stopping SLAAC...\r\n");

   //Get exclusive access
   netLock(context->netContext);
   //Suspend SLAAC operation
   context->running = FALSE;
   //Release exclusive access
   netUnlock(context->netContext);

   //Successful processing
   return NO_ERROR;
}


/**
 * @brief Release SLAAC context
 * @param[in] context Pointer to the SLAAC context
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
      assigns *context, context->interface->slaacContext;
      ensures \initialized(context);
   complete behaviors;
   disjoint behaviors;
#else
   terminates \false;
   exits \true;
#endif
*/
void slaacDeinit(SlaacContext *context)
{
   NetInterface *interface;

   //Make sure the SLAAC context is valid
   if(context != NULL)
   {
      //Get exclusive access
      netLock(context->netContext);

      //Point to the underlying network interface
      interface = context->interface;
      //Detach the SLAAC context from the network interface
      interface->slaacContext = NULL;

      //Release exclusive access
      netUnlock(context->netContext);

      //Clear SLAAC context
      osMemset(context, 0, sizeof(SlaacContext));
      //@ assert cleared_bytes: \initialized((unsigned char *)context + (0 .. sizeof(*context) - 1));
      //@ assert cleared_context: \initialized(context);
   }
}

#endif
