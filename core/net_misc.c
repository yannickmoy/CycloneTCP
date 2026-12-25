/**
 * @file net_misc.c
 * @brief Helper functions for TCP/IP stack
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
#include "core/net_misc.h"
#include "core/socket.h"
#include "core/raw_socket.h"
#include "core/tcp_timer.h"
#include "core/tcp_misc.h"
#include "core/ethernet.h"
#include "ipv4/arp.h"
#include "ipv4/ipv4.h"
#include "ipv4/ipv4_routing.h"
#include "ipv4/auto_ip_misc.h"
#include "igmp/igmp_host.h"
#include "dhcp/dhcp_client_misc.h"
#include "dhcp/dhcp_server_misc.h"
#include "nat/nat_misc.h"
#include "ipv6/ipv6.h"
#include "ipv6/ipv6_routing.h"
#include "ipv6/ndp.h"
#include "ipv6/ndp_router_adv_misc.h"
#include "mld/mld_node.h"
#include "dhcpv6/dhcpv6_client_misc.h"
#include "dns/dns_cache.h"
#include "dns/dns_client.h"
#include "mdns/mdns_client.h"
#include "mdns/mdns_responder.h"
#include "mdns/mdns_common.h"
#include "dns_sd/dns_sd_responder.h"
#include "netbios/nbns_client.h"
#include "netbios/nbns_responder.h"
#include "netbios/nbns_common.h"
#include "llmnr/llmnr_client.h"
#include "llmnr/llmnr_responder.h"
#include "debug.h"

//Default options passed to the stack (TX path)
const NetTxAncillary NET_DEFAULT_TX_ANCILLARY =
{
#if (UDP_SUPPORT == ENABLED)
   FALSE,         //Disable UDP checksum generation
#endif
   0,             //Time-to-live value
   0,             //Type-of-service value
   IP_DEFAULT_DF, //Do not fragment the IP packet
   FALSE,         //Do not send the packet via a router
   FALSE,         //Do not add an IP Router Alert option
#if (ETH_SUPPORT == ENABLED)
   {{{0}}},       //Source MAC address
   {{{0}}},       //Destination MAC address
#endif
#if (ETH_VLAN_SUPPORT == ENABLED)
   -1,            //VLAN priority (802.1Q)
   -1,            //Drop eligible indicator
#endif
#if (ETH_VMAN_SUPPORT == ENABLED)
   -1,            //VMAN priority (802.1ad)
   -1,            //Drop eligible indicator
#endif
#if (ETH_PORT_TAGGING_SUPPORT == ENABLED)
   0,             //Egress port identifier
   0,             //Egress port map
   FALSE,         //Override port state
#endif
#if (ETH_TIMESTAMP_SUPPORT == ENABLED)
   -1             //Unique identifier for hardware time stamping
#endif
};

//Default options passed to the stack (RX path)
const NetRxAncillary NET_DEFAULT_RX_ANCILLARY =
{
   0,       //Time-to-live value
   0,       //Type-of-service value
#if (ETH_SUPPORT == ENABLED)
   {{{0}}}, //Source MAC address
   {{{0}}}, //Destination MAC address
   0,       //Ethernet type field
#endif
#if (ETH_PORT_TAGGING_SUPPORT == ENABLED)
   0,       //Ingress port identifier
#endif
#if (ETH_TIMESTAMP_SUPPORT == ENABLED)
   {0},     //Captured time stamp
#endif
   FALSE,   //Reassembled IP packet
   FALSE,   //IP Router Alert option present
   FALSE,   //Disable TCP checksum verification
   FALSE    //Disable UDP checksum verification
};


/**
 * @brief Register link change callback
 * @param[in] context Pointer to the TCP/IP stack context
 * @param[in] interface Underlying network interface
 * @param[in] callback Callback function to be called when the link state changed
 * @param[in] param Callback function parameter
 * @return Error code
 **/

/*@
   requires \valid_read(context);
   requires \forall integer k; 0 <= k < NET_MAX_LINK_CHANGE_CALLBACKS && (\forall integer j; 0 <= j < k ==> context->linkChangeCallbacks[j].callback != \null) ==> \initialized(&context->linkChangeCallbacks[k].callback);
   requires \forall integer k; 0 <= k < NET_MAX_LINK_CHANGE_CALLBACKS && context->linkChangeCallbacks[k].callback == \null && (\forall integer j; 0 <= j < k ==> context->linkChangeCallbacks[j].callback != \null) ==> \valid(&context->linkChangeCallbacks[k]);
   terminates \true;
   exits \false;
   assigns { context->linkChangeCallbacks[k].interface | integer k; 0 <= k < NET_MAX_LINK_CHANGE_CALLBACKS && context->linkChangeCallbacks[k].callback == \null && (\forall integer j; 0 <= j < k ==> context->linkChangeCallbacks[j].callback != \null) } \from indirect:context,indirect:context->linkChangeCallbacks[0 .. NET_MAX_LINK_CHANGE_CALLBACKS-1].callback,interface;
   assigns { context->linkChangeCallbacks[k].callback | integer k; 0 <= k < NET_MAX_LINK_CHANGE_CALLBACKS && context->linkChangeCallbacks[k].callback == \null && (\forall integer j; 0 <= j < k ==> context->linkChangeCallbacks[j].callback != \null) } \from indirect:context,indirect:context->linkChangeCallbacks[0 .. NET_MAX_LINK_CHANGE_CALLBACKS-1].callback,callback;
   assigns { context->linkChangeCallbacks[k].param | integer k; 0 <= k < NET_MAX_LINK_CHANGE_CALLBACKS && context->linkChangeCallbacks[k].callback == \null && (\forall integer j; 0 <= j < k ==> context->linkChangeCallbacks[j].callback != \null) } \from indirect:context,indirect:context->linkChangeCallbacks[0 .. NET_MAX_LINK_CHANGE_CALLBACKS-1].callback,param;
   assigns \result \from indirect:context,indirect:context->linkChangeCallbacks[0 .. NET_MAX_LINK_CHANGE_CALLBACKS-1].callback;
   ensures \result == (\old((\exists integer k; 0 <= k < NET_MAX_LINK_CHANGE_CALLBACKS && context->linkChangeCallbacks[k].callback == \null)) ? NO_ERROR : ERROR_OUT_OF_RESOURCES);
   ensures \forall integer k; 0 <= k < NET_MAX_LINK_CHANGE_CALLBACKS && \old(context->linkChangeCallbacks[k].callback == \null && (\forall integer j; 0 <= j < k ==> context->linkChangeCallbacks[j].callback != \null)) ==> context->linkChangeCallbacks[k].interface == interface;
   ensures \forall integer k; 0 <= k < NET_MAX_LINK_CHANGE_CALLBACKS && \old(context->linkChangeCallbacks[k].callback == \null && (\forall integer j; 0 <= j < k ==> context->linkChangeCallbacks[j].callback != \null)) ==> \initialized(&context->linkChangeCallbacks[k].interface);
   ensures \forall integer k; 0 <= k < NET_MAX_LINK_CHANGE_CALLBACKS && \old(context->linkChangeCallbacks[k].callback == \null && (\forall integer j; 0 <= j < k ==> context->linkChangeCallbacks[j].callback != \null)) ==> context->linkChangeCallbacks[k].callback == callback;
   ensures \forall integer k; 0 <= k < NET_MAX_LINK_CHANGE_CALLBACKS && \old(context->linkChangeCallbacks[k].callback == \null && (\forall integer j; 0 <= j < k ==> context->linkChangeCallbacks[j].callback != \null)) ==> \initialized(&context->linkChangeCallbacks[k].callback);
   ensures \forall integer k; 0 <= k < NET_MAX_LINK_CHANGE_CALLBACKS && \old(context->linkChangeCallbacks[k].callback == \null && (\forall integer j; 0 <= j < k ==> context->linkChangeCallbacks[j].callback != \null)) ==> context->linkChangeCallbacks[k].param == param;
   ensures \forall integer k; 0 <= k < NET_MAX_LINK_CHANGE_CALLBACKS && \old(context->linkChangeCallbacks[k].callback == \null && (\forall integer j; 0 <= j < k ==> context->linkChangeCallbacks[j].callback != \null)) ==> \initialized(&context->linkChangeCallbacks[k].param);
*/
error_t netAttachLinkChangeCallback(NetContext *context,
   NetInterface *interface, NetLinkChangeCallback callback, void *param)
{
   uint_t i;
   NetLinkChangeCallbackEntry *entry;

   //Loop through the table
   /*@
      loop invariant bounds: 0 <= i <= NET_MAX_LINK_CHANGE_CALLBACKS;
      loop invariant prefix: \forall integer k; 0 <= k < i ==> context->linkChangeCallbacks[k].callback != \null;
      loop assigns i,entry;
      loop variant NET_MAX_LINK_CHANGE_CALLBACKS-i;
   */
   for(i = 0; i < NET_MAX_LINK_CHANGE_CALLBACKS; i++)
   {
      //Point to the current entry
      entry = &context->linkChangeCallbacks[i];

      //Check whether the entry is available
      if(entry->callback == NULL)
      {
         //Create a new entry
         entry->interface = interface;
         entry->callback = callback;
         entry->param = param;

         //Successful processing
         return NO_ERROR;
      }
   }

   //The table runs out of space
   return ERROR_OUT_OF_RESOURCES;
}


/**
 * @brief Unregister link change callback
 * @param[in] context Pointer to the TCP/IP stack context
 * @param[in] interface Underlying network interface
 * @param[in] callback Callback function to be unregistered
 * @param[in] param Callback function parameter
 * @return Error code
 **/

/*@
   requires \valid(context);
   requires \forall integer k; 0 <= k < NET_MAX_LINK_CHANGE_CALLBACKS && (\true) ==> \initialized(&context->linkChangeCallbacks[k].interface);
   requires \forall integer k; 0 <= k < NET_MAX_LINK_CHANGE_CALLBACKS && (context->linkChangeCallbacks[k].interface == interface) ==> \initialized(&context->linkChangeCallbacks[k].callback);
   requires \forall integer k; 0 <= k < NET_MAX_LINK_CHANGE_CALLBACKS && (context->linkChangeCallbacks[k].interface == interface && context->linkChangeCallbacks[k].callback == callback) ==> \initialized(&context->linkChangeCallbacks[k].param);
   terminates \true;
   exits \false;
   assigns { context->linkChangeCallbacks[k].interface | integer k; 0 <= k < NET_MAX_LINK_CHANGE_CALLBACKS && (context->linkChangeCallbacks[k].interface == interface && context->linkChangeCallbacks[k].callback == callback && context->linkChangeCallbacks[k].param == param) } \from indirect:context,indirect:callback,indirect:param,indirect:interface,indirect:context->linkChangeCallbacks[0 .. NET_MAX_LINK_CHANGE_CALLBACKS-1].interface,indirect:context->linkChangeCallbacks[0 .. NET_MAX_LINK_CHANGE_CALLBACKS-1].callback,indirect:context->linkChangeCallbacks[0 .. NET_MAX_LINK_CHANGE_CALLBACKS-1].param;
   assigns { context->linkChangeCallbacks[k].callback | integer k; 0 <= k < NET_MAX_LINK_CHANGE_CALLBACKS && (context->linkChangeCallbacks[k].interface == interface && context->linkChangeCallbacks[k].callback == callback && context->linkChangeCallbacks[k].param == param) } \from indirect:context,indirect:callback,indirect:param,indirect:interface,indirect:context->linkChangeCallbacks[0 .. NET_MAX_LINK_CHANGE_CALLBACKS-1].interface,indirect:context->linkChangeCallbacks[0 .. NET_MAX_LINK_CHANGE_CALLBACKS-1].callback,indirect:context->linkChangeCallbacks[0 .. NET_MAX_LINK_CHANGE_CALLBACKS-1].param;
   assigns { context->linkChangeCallbacks[k].param | integer k; 0 <= k < NET_MAX_LINK_CHANGE_CALLBACKS && (context->linkChangeCallbacks[k].interface == interface && context->linkChangeCallbacks[k].callback == callback && context->linkChangeCallbacks[k].param == param) } \from indirect:context,indirect:callback,indirect:param,indirect:interface,indirect:context->linkChangeCallbacks[0 .. NET_MAX_LINK_CHANGE_CALLBACKS-1].interface,indirect:context->linkChangeCallbacks[0 .. NET_MAX_LINK_CHANGE_CALLBACKS-1].callback,indirect:context->linkChangeCallbacks[0 .. NET_MAX_LINK_CHANGE_CALLBACKS-1].param;
   assigns \result \from \nothing;
   ensures \result == NO_ERROR;
   ensures \forall integer k; 0 <= k < NET_MAX_LINK_CHANGE_CALLBACKS && \old((context->linkChangeCallbacks[k].interface == interface && context->linkChangeCallbacks[k].callback == callback && context->linkChangeCallbacks[k].param == param)) ==> context->linkChangeCallbacks[k].interface == \null;
   ensures \forall integer k; 0 <= k < NET_MAX_LINK_CHANGE_CALLBACKS && \old((context->linkChangeCallbacks[k].interface == interface && context->linkChangeCallbacks[k].callback == callback && context->linkChangeCallbacks[k].param == param)) ==> \initialized(&context->linkChangeCallbacks[k].interface);
   ensures \forall integer k; 0 <= k < NET_MAX_LINK_CHANGE_CALLBACKS && \old((context->linkChangeCallbacks[k].interface == interface && context->linkChangeCallbacks[k].callback == callback && context->linkChangeCallbacks[k].param == param)) ==> context->linkChangeCallbacks[k].callback == \null;
   ensures \forall integer k; 0 <= k < NET_MAX_LINK_CHANGE_CALLBACKS && \old((context->linkChangeCallbacks[k].interface == interface && context->linkChangeCallbacks[k].callback == callback && context->linkChangeCallbacks[k].param == param)) ==> \initialized(&context->linkChangeCallbacks[k].callback);
   ensures \forall integer k; 0 <= k < NET_MAX_LINK_CHANGE_CALLBACKS && \old((context->linkChangeCallbacks[k].interface == interface && context->linkChangeCallbacks[k].callback == callback && context->linkChangeCallbacks[k].param == param)) ==> context->linkChangeCallbacks[k].param == \null;
   ensures \forall integer k; 0 <= k < NET_MAX_LINK_CHANGE_CALLBACKS && \old((context->linkChangeCallbacks[k].interface == interface && context->linkChangeCallbacks[k].callback == callback && context->linkChangeCallbacks[k].param == param)) ==> \initialized(&context->linkChangeCallbacks[k].param);
*/
error_t netDetachLinkChangeCallback(NetContext *context,
   NetInterface *interface, NetLinkChangeCallback callback, void *param)
{
   uint_t i;
   NetLinkChangeCallbackEntry *entry;

   //Loop through the table
   /*@
      loop invariant bounds: 0 <= i <= NET_MAX_LINK_CHANGE_CALLBACKS;
      loop invariant cleared_interface: \forall integer k; 0 <= k < i && \at((context->linkChangeCallbacks[k].interface == interface && context->linkChangeCallbacks[k].callback == callback && context->linkChangeCallbacks[k].param == param),Pre) ==> context->linkChangeCallbacks[k].interface == \null;
      loop invariant initialized_interface: \forall integer k; 0 <= k < i && \at((context->linkChangeCallbacks[k].interface == interface && context->linkChangeCallbacks[k].callback == callback && context->linkChangeCallbacks[k].param == param),Pre) ==> \initialized(&context->linkChangeCallbacks[k].interface);
      loop invariant cleared_callback: \forall integer k; 0 <= k < i && \at((context->linkChangeCallbacks[k].interface == interface && context->linkChangeCallbacks[k].callback == callback && context->linkChangeCallbacks[k].param == param),Pre) ==> context->linkChangeCallbacks[k].callback == \null;
      loop invariant initialized_callback: \forall integer k; 0 <= k < i && \at((context->linkChangeCallbacks[k].interface == interface && context->linkChangeCallbacks[k].callback == callback && context->linkChangeCallbacks[k].param == param),Pre) ==> \initialized(&context->linkChangeCallbacks[k].callback);
      loop invariant cleared_param: \forall integer k; 0 <= k < i && \at((context->linkChangeCallbacks[k].interface == interface && context->linkChangeCallbacks[k].callback == callback && context->linkChangeCallbacks[k].param == param),Pre) ==> context->linkChangeCallbacks[k].param == \null;
      loop invariant initialized_param: \forall integer k; 0 <= k < i && \at((context->linkChangeCallbacks[k].interface == interface && context->linkChangeCallbacks[k].callback == callback && context->linkChangeCallbacks[k].param == param),Pre) ==> \initialized(&context->linkChangeCallbacks[k].param);
      loop invariant suffix_interface: \forall integer k; i <= k < NET_MAX_LINK_CHANGE_CALLBACKS && \at(\true,Pre) ==> context->linkChangeCallbacks[k].interface == \at(context->linkChangeCallbacks[k].interface,Pre);
      loop invariant suffix_callback: \forall integer k; i <= k < NET_MAX_LINK_CHANGE_CALLBACKS && \at(context->linkChangeCallbacks[k].interface == interface,Pre) ==> context->linkChangeCallbacks[k].callback == \at(context->linkChangeCallbacks[k].callback,Pre);
      loop invariant suffix_param: \forall integer k; i <= k < NET_MAX_LINK_CHANGE_CALLBACKS && \at(context->linkChangeCallbacks[k].interface == interface && context->linkChangeCallbacks[k].callback == callback,Pre) ==> context->linkChangeCallbacks[k].param == \at(context->linkChangeCallbacks[k].param,Pre);
      loop assigns i,entry,{ context->linkChangeCallbacks[k].interface | integer k; 0 <= k < i && \at((context->linkChangeCallbacks[k].interface == interface && context->linkChangeCallbacks[k].callback == callback && context->linkChangeCallbacks[k].param == param),Pre) },{ context->linkChangeCallbacks[k].callback | integer k; 0 <= k < i && \at((context->linkChangeCallbacks[k].interface == interface && context->linkChangeCallbacks[k].callback == callback && context->linkChangeCallbacks[k].param == param),Pre) },{ context->linkChangeCallbacks[k].param | integer k; 0 <= k < i && \at((context->linkChangeCallbacks[k].interface == interface && context->linkChangeCallbacks[k].callback == callback && context->linkChangeCallbacks[k].param == param),Pre) };
      loop variant NET_MAX_LINK_CHANGE_CALLBACKS-i;
   */
   for(i = 0; i < NET_MAX_LINK_CHANGE_CALLBACKS; i++)
   {
      //Point to the current entry
      entry = &context->linkChangeCallbacks[i];

      //Check whether the current entry matches the specified callback function
      if(entry->interface == interface && entry->callback == callback &&
         entry->param == param)
      {
         //Unregister callback function
         entry->interface = NULL;
         entry->callback = NULL;
         entry->param = NULL;
      }
   }

   //Successful processing
   return NO_ERROR;
}


/**
 * @brief Process link state change event
 * @param[in] interface Underlying network interface
 **/

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void netProcessLinkChange(NetInterface *interface)
{
   uint_t i;
   NetContext *context;
   Socket *socket;

   //Point to the TCP/IP stack context
   context = interface->netContext;

   //Check link state
   if(interface->linkState)
   {
      //Display link state
      TRACE_INFO("Link is up (%s)...\r\n", interface->name);

      //Display link speed
      if(interface->linkSpeed == NIC_LINK_SPEED_1GBPS)
      {
         //1000BASE-T
         TRACE_INFO("  Link speed = 1000 Mbps\r\n");
      }
      else if(interface->linkSpeed == NIC_LINK_SPEED_100MBPS)
      {
         //100BASE-TX
         TRACE_INFO("  Link speed = 100 Mbps\r\n");
      }
      else if(interface->linkSpeed == NIC_LINK_SPEED_10MBPS)
      {
         //10BASE-T
         TRACE_INFO("  Link speed = 10 Mbps\r\n");
      }
      else if(interface->linkSpeed != NIC_LINK_SPEED_UNKNOWN)
      {
         //10BASE-T
         TRACE_INFO("  Link speed = %" PRIu32 " bps\r\n",
            interface->linkSpeed);
      }

      //Display duplex mode
      if(interface->duplexMode == NIC_FULL_DUPLEX_MODE)
      {
         //1000BASE-T
         TRACE_INFO("  Duplex mode = Full-Duplex\r\n");
      }
      else if(interface->duplexMode == NIC_HALF_DUPLEX_MODE)
      {
         //100BASE-TX
         TRACE_INFO("  Duplex mode = Half-Duplex\r\n");
      }
   }
   else
   {
      //Display link state
      TRACE_INFO("Link is down (%s)...\r\n", interface->name);
   }

   //The time at which the interface entered its current operational state
   NET_IF_STATS_SET_TIME_TICKS(lastChange, osGetSystemTime64() / 10);

#if (IPV4_SUPPORT == ENABLED)
   //Notify IPv4 of link state changes
   ipv4LinkChangeEvent(interface);
#endif

#if (IPV6_SUPPORT == ENABLED)
   //Notify IPv6 of link state changes
   ipv6LinkChangeEvent(interface);
#endif

#if (DNS_CLIENT_SUPPORT == ENABLED || MDNS_CLIENT_SUPPORT == ENABLED || \
   NBNS_CLIENT_SUPPORT == ENABLED)
   //Flush DNS cache
   dnsFlushCache(interface);
#endif

#if (MDNS_RESPONDER_SUPPORT == ENABLED)
   //Perform probing and announcing
   mdnsResponderLinkChangeEvent(interface->mdnsResponderContext);
#endif

#if (DNS_SD_RESPONDER_SUPPORT == ENABLED)
   //Perform probing and announcing
   dnsSdResponderLinkChangeEvent(interface->dnsSdResponderContext);
#endif

   //Loop through the link change callback table
   for(i = 0; i < NET_MAX_LINK_CHANGE_CALLBACKS; i++)
   {
      NetLinkChangeCallbackEntry *entry;

      //Point to the current entry
      entry = &context->linkChangeCallbacks[i];

      //Any registered callback?
      if(entry->callback != NULL)
      {
         //Check whether the network interface matches the current entry
         if(entry->interface == NULL || entry->interface == interface)
         {
            //Invoke user callback function
            entry->callback(interface, interface->linkState, entry->param);
         }
      }
   }

   //Loop through opened sockets
   for(i = 0; i < SOCKET_MAX_COUNT; i++)
   {
      //Point to the current socket
      socket = &context->socketTable[i];

#if (TCP_SUPPORT == ENABLED)
      //Connection-oriented socket?
      if(socket->type == SOCKET_TYPE_STREAM)
      {
         tcpUpdateEvents(socket);
      }
#endif

#if (UDP_SUPPORT == ENABLED)
      //Connectionless socket?
      if(socket->type == SOCKET_TYPE_DGRAM)
      {
         udpUpdateEvents(socket);
      }
#endif

#if (RAW_SOCKET_SUPPORT == ENABLED)
      //Raw socket?
      if(socket->type == SOCKET_TYPE_RAW_IP ||
         socket->type == SOCKET_TYPE_RAW_ETH)
      {
         rawSocketUpdateEvents(socket);
      }
#endif
   }
}


/**
 * @brief Register timer callback
 * @param[in] context Pointer to the TCP/IP stack context
 * @param[in] period Timer reload value, in milliseconds
 * @param[in] callback Callback function to be called when the timer expires
 * @param[in] param Callback function parameter
 * @return Error code
 **/

/*@
   requires \valid_read(context);
   requires \forall integer k; 0 <= k < NET_MAX_TIMER_CALLBACKS && (\forall integer j; 0 <= j < k ==> context->timerCallbacks[j].callback != \null) ==> \initialized(&context->timerCallbacks[k].callback);
   requires \forall integer k; 0 <= k < NET_MAX_TIMER_CALLBACKS && context->timerCallbacks[k].callback == \null && (\forall integer j; 0 <= j < k ==> context->timerCallbacks[j].callback != \null) ==> \valid(&context->timerCallbacks[k]);
   terminates \true;
   exits \false;
   assigns { context->timerCallbacks[k].timerValue | integer k; 0 <= k < NET_MAX_TIMER_CALLBACKS && context->timerCallbacks[k].callback == \null && (\forall integer j; 0 <= j < k ==> context->timerCallbacks[j].callback != \null) } \from indirect:context,indirect:context->timerCallbacks[0 .. NET_MAX_TIMER_CALLBACKS-1].callback;
   assigns { context->timerCallbacks[k].timerPeriod | integer k; 0 <= k < NET_MAX_TIMER_CALLBACKS && context->timerCallbacks[k].callback == \null && (\forall integer j; 0 <= j < k ==> context->timerCallbacks[j].callback != \null) } \from indirect:context,indirect:context->timerCallbacks[0 .. NET_MAX_TIMER_CALLBACKS-1].callback,period;
   assigns { context->timerCallbacks[k].callback | integer k; 0 <= k < NET_MAX_TIMER_CALLBACKS && context->timerCallbacks[k].callback == \null && (\forall integer j; 0 <= j < k ==> context->timerCallbacks[j].callback != \null) } \from indirect:context,indirect:context->timerCallbacks[0 .. NET_MAX_TIMER_CALLBACKS-1].callback,callback;
   assigns { context->timerCallbacks[k].param | integer k; 0 <= k < NET_MAX_TIMER_CALLBACKS && context->timerCallbacks[k].callback == \null && (\forall integer j; 0 <= j < k ==> context->timerCallbacks[j].callback != \null) } \from indirect:context,indirect:context->timerCallbacks[0 .. NET_MAX_TIMER_CALLBACKS-1].callback,param;
   assigns \result \from indirect:context,indirect:context->timerCallbacks[0 .. NET_MAX_TIMER_CALLBACKS-1].callback;
   ensures \result == (\old((\exists integer k; 0 <= k < NET_MAX_TIMER_CALLBACKS && context->timerCallbacks[k].callback == \null)) ? NO_ERROR : ERROR_OUT_OF_RESOURCES);
   ensures \forall integer k; 0 <= k < NET_MAX_TIMER_CALLBACKS && \old(context->timerCallbacks[k].callback == \null && (\forall integer j; 0 <= j < k ==> context->timerCallbacks[j].callback != \null)) ==> context->timerCallbacks[k].timerValue == 0;
   ensures \forall integer k; 0 <= k < NET_MAX_TIMER_CALLBACKS && \old(context->timerCallbacks[k].callback == \null && (\forall integer j; 0 <= j < k ==> context->timerCallbacks[j].callback != \null)) ==> \initialized(&context->timerCallbacks[k].timerValue);
   ensures \forall integer k; 0 <= k < NET_MAX_TIMER_CALLBACKS && \old(context->timerCallbacks[k].callback == \null && (\forall integer j; 0 <= j < k ==> context->timerCallbacks[j].callback != \null)) ==> context->timerCallbacks[k].timerPeriod == period;
   ensures \forall integer k; 0 <= k < NET_MAX_TIMER_CALLBACKS && \old(context->timerCallbacks[k].callback == \null && (\forall integer j; 0 <= j < k ==> context->timerCallbacks[j].callback != \null)) ==> \initialized(&context->timerCallbacks[k].timerPeriod);
   ensures \forall integer k; 0 <= k < NET_MAX_TIMER_CALLBACKS && \old(context->timerCallbacks[k].callback == \null && (\forall integer j; 0 <= j < k ==> context->timerCallbacks[j].callback != \null)) ==> context->timerCallbacks[k].callback == callback;
   ensures \forall integer k; 0 <= k < NET_MAX_TIMER_CALLBACKS && \old(context->timerCallbacks[k].callback == \null && (\forall integer j; 0 <= j < k ==> context->timerCallbacks[j].callback != \null)) ==> \initialized(&context->timerCallbacks[k].callback);
   ensures \forall integer k; 0 <= k < NET_MAX_TIMER_CALLBACKS && \old(context->timerCallbacks[k].callback == \null && (\forall integer j; 0 <= j < k ==> context->timerCallbacks[j].callback != \null)) ==> context->timerCallbacks[k].param == param;
   ensures \forall integer k; 0 <= k < NET_MAX_TIMER_CALLBACKS && \old(context->timerCallbacks[k].callback == \null && (\forall integer j; 0 <= j < k ==> context->timerCallbacks[j].callback != \null)) ==> \initialized(&context->timerCallbacks[k].param);
*/
error_t netAttachTimerCallback(NetContext *context, systime_t period,
   NetTimerCallback callback, void *param)
{
   uint_t i;
   NetTimerCallbackEntry *entry;

   //Loop through the table
   /*@
      loop invariant bounds: 0 <= i <= NET_MAX_TIMER_CALLBACKS;
      loop invariant prefix: \forall integer k; 0 <= k < i ==> context->timerCallbacks[k].callback != \null;
      loop assigns i,entry;
      loop variant NET_MAX_TIMER_CALLBACKS-i;
   */
   for(i = 0; i < NET_MAX_TIMER_CALLBACKS; i++)
   {
      //Point to the current entry
      entry = &context->timerCallbacks[i];

      //Check whether the entry is available
      if(entry->callback == NULL)
      {
         //Create a new entry
         entry->timerValue = 0;
         entry->timerPeriod = period;
         entry->callback = callback;
         entry->param = param;

         //Successful processing
         return NO_ERROR;
      }
   }

   //The table runs out of space
   return ERROR_OUT_OF_RESOURCES;
}


/**
 * @brief Unregister timer callback
 * @param[in] context Pointer to the TCP/IP stack context
 * @param[in] callback Callback function to be unregistered
 * @param[in] param Callback function parameter
 * @return Error code
 **/

/*@
   requires \valid(context);
   requires \forall integer k; 0 <= k < NET_MAX_TIMER_CALLBACKS && (\true) ==> \initialized(&context->timerCallbacks[k].callback);
   requires \forall integer k; 0 <= k < NET_MAX_TIMER_CALLBACKS && (context->timerCallbacks[k].callback == callback) ==> \initialized(&context->timerCallbacks[k].param);
   terminates \true;
   exits \false;
   assigns { context->timerCallbacks[k].timerValue | integer k; 0 <= k < NET_MAX_TIMER_CALLBACKS && (context->timerCallbacks[k].callback == callback && context->timerCallbacks[k].param == param) } \from indirect:context,indirect:callback,indirect:param,indirect:context->timerCallbacks[0 .. NET_MAX_TIMER_CALLBACKS-1].callback,indirect:context->timerCallbacks[0 .. NET_MAX_TIMER_CALLBACKS-1].param;
   assigns { context->timerCallbacks[k].timerPeriod | integer k; 0 <= k < NET_MAX_TIMER_CALLBACKS && (context->timerCallbacks[k].callback == callback && context->timerCallbacks[k].param == param) } \from indirect:context,indirect:callback,indirect:param,indirect:context->timerCallbacks[0 .. NET_MAX_TIMER_CALLBACKS-1].callback,indirect:context->timerCallbacks[0 .. NET_MAX_TIMER_CALLBACKS-1].param;
   assigns { context->timerCallbacks[k].callback | integer k; 0 <= k < NET_MAX_TIMER_CALLBACKS && (context->timerCallbacks[k].callback == callback && context->timerCallbacks[k].param == param) } \from indirect:context,indirect:callback,indirect:param,indirect:context->timerCallbacks[0 .. NET_MAX_TIMER_CALLBACKS-1].callback,indirect:context->timerCallbacks[0 .. NET_MAX_TIMER_CALLBACKS-1].param;
   assigns { context->timerCallbacks[k].param | integer k; 0 <= k < NET_MAX_TIMER_CALLBACKS && (context->timerCallbacks[k].callback == callback && context->timerCallbacks[k].param == param) } \from indirect:context,indirect:callback,indirect:param,indirect:context->timerCallbacks[0 .. NET_MAX_TIMER_CALLBACKS-1].callback,indirect:context->timerCallbacks[0 .. NET_MAX_TIMER_CALLBACKS-1].param;
   assigns \result \from \nothing;
   ensures \result == NO_ERROR;
   ensures \forall integer k; 0 <= k < NET_MAX_TIMER_CALLBACKS && \old((context->timerCallbacks[k].callback == callback && context->timerCallbacks[k].param == param)) ==> context->timerCallbacks[k].timerValue == 0;
   ensures \forall integer k; 0 <= k < NET_MAX_TIMER_CALLBACKS && \old((context->timerCallbacks[k].callback == callback && context->timerCallbacks[k].param == param)) ==> \initialized(&context->timerCallbacks[k].timerValue);
   ensures \forall integer k; 0 <= k < NET_MAX_TIMER_CALLBACKS && \old((context->timerCallbacks[k].callback == callback && context->timerCallbacks[k].param == param)) ==> context->timerCallbacks[k].timerPeriod == 0;
   ensures \forall integer k; 0 <= k < NET_MAX_TIMER_CALLBACKS && \old((context->timerCallbacks[k].callback == callback && context->timerCallbacks[k].param == param)) ==> \initialized(&context->timerCallbacks[k].timerPeriod);
   ensures \forall integer k; 0 <= k < NET_MAX_TIMER_CALLBACKS && \old((context->timerCallbacks[k].callback == callback && context->timerCallbacks[k].param == param)) ==> context->timerCallbacks[k].callback == \null;
   ensures \forall integer k; 0 <= k < NET_MAX_TIMER_CALLBACKS && \old((context->timerCallbacks[k].callback == callback && context->timerCallbacks[k].param == param)) ==> \initialized(&context->timerCallbacks[k].callback);
   ensures \forall integer k; 0 <= k < NET_MAX_TIMER_CALLBACKS && \old((context->timerCallbacks[k].callback == callback && context->timerCallbacks[k].param == param)) ==> context->timerCallbacks[k].param == \null;
   ensures \forall integer k; 0 <= k < NET_MAX_TIMER_CALLBACKS && \old((context->timerCallbacks[k].callback == callback && context->timerCallbacks[k].param == param)) ==> \initialized(&context->timerCallbacks[k].param);
*/
error_t netDetachTimerCallback(NetContext *context, NetTimerCallback callback,
  void *param)
{
   uint_t i;
   NetTimerCallbackEntry *entry;

   //Loop through the table
   /*@
      loop invariant bounds: 0 <= i <= NET_MAX_TIMER_CALLBACKS;
      loop invariant cleared_timerValue: \forall integer k; 0 <= k < i && \at((context->timerCallbacks[k].callback == callback && context->timerCallbacks[k].param == param),Pre) ==> context->timerCallbacks[k].timerValue == 0;
      loop invariant initialized_timerValue: \forall integer k; 0 <= k < i && \at((context->timerCallbacks[k].callback == callback && context->timerCallbacks[k].param == param),Pre) ==> \initialized(&context->timerCallbacks[k].timerValue);
      loop invariant cleared_timerPeriod: \forall integer k; 0 <= k < i && \at((context->timerCallbacks[k].callback == callback && context->timerCallbacks[k].param == param),Pre) ==> context->timerCallbacks[k].timerPeriod == 0;
      loop invariant initialized_timerPeriod: \forall integer k; 0 <= k < i && \at((context->timerCallbacks[k].callback == callback && context->timerCallbacks[k].param == param),Pre) ==> \initialized(&context->timerCallbacks[k].timerPeriod);
      loop invariant cleared_callback: \forall integer k; 0 <= k < i && \at((context->timerCallbacks[k].callback == callback && context->timerCallbacks[k].param == param),Pre) ==> context->timerCallbacks[k].callback == \null;
      loop invariant initialized_callback: \forall integer k; 0 <= k < i && \at((context->timerCallbacks[k].callback == callback && context->timerCallbacks[k].param == param),Pre) ==> \initialized(&context->timerCallbacks[k].callback);
      loop invariant cleared_param: \forall integer k; 0 <= k < i && \at((context->timerCallbacks[k].callback == callback && context->timerCallbacks[k].param == param),Pre) ==> context->timerCallbacks[k].param == \null;
      loop invariant initialized_param: \forall integer k; 0 <= k < i && \at((context->timerCallbacks[k].callback == callback && context->timerCallbacks[k].param == param),Pre) ==> \initialized(&context->timerCallbacks[k].param);
      loop invariant suffix_callback: \forall integer k; i <= k < NET_MAX_TIMER_CALLBACKS && \at(\true,Pre) ==> context->timerCallbacks[k].callback == \at(context->timerCallbacks[k].callback,Pre);
      loop invariant suffix_param: \forall integer k; i <= k < NET_MAX_TIMER_CALLBACKS && \at(context->timerCallbacks[k].callback == callback,Pre) ==> context->timerCallbacks[k].param == \at(context->timerCallbacks[k].param,Pre);
      loop assigns i,entry,{ context->timerCallbacks[k].timerValue | integer k; 0 <= k < i && \at((context->timerCallbacks[k].callback == callback && context->timerCallbacks[k].param == param),Pre) },{ context->timerCallbacks[k].timerPeriod | integer k; 0 <= k < i && \at((context->timerCallbacks[k].callback == callback && context->timerCallbacks[k].param == param),Pre) },{ context->timerCallbacks[k].callback | integer k; 0 <= k < i && \at((context->timerCallbacks[k].callback == callback && context->timerCallbacks[k].param == param),Pre) },{ context->timerCallbacks[k].param | integer k; 0 <= k < i && \at((context->timerCallbacks[k].callback == callback && context->timerCallbacks[k].param == param),Pre) };
      loop variant NET_MAX_TIMER_CALLBACKS-i;
   */
   for(i = 0; i < NET_MAX_TIMER_CALLBACKS; i++)
   {
      //Point to the current entry
      entry = &context->timerCallbacks[i];

      //Check whether the current entry matches the specified callback function
      if(entry->callback == callback && entry->param == param)
      {
         //Unregister callback function
         entry->timerValue = 0;
         entry->timerPeriod = 0;
         entry->callback = NULL;
         entry->param = NULL;
      }
   }

   //Successful processing
   return NO_ERROR;
}


/**
 * @brief Manage TCP/IP timers
 * @param[in] context Pointer to the TCP/IP stack context
 **/

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void netTick(NetContext *context)
{
   uint_t i;
   NetTimerCallbackEntry *entry;

   //Increment tick counter
   context->nicTickCounter += NET_TICK_INTERVAL;

   //Handle periodic operations such as polling the link state
   if(context->nicTickCounter >= NIC_TICK_INTERVAL)
   {
      //Loop through network interfaces
      for(i = 0; i < context->numInterfaces; i++)
      {
         //Make sure the interface has been properly configured
         if(context->interfaces[i].configured)
         {
            nicTick(&context->interfaces[i]);
         }
      }

      //Reset tick counter
      context->nicTickCounter = 0;
   }

#if (PPP_SUPPORT == ENABLED)
   //Increment tick counter
   context->pppTickCounter += NET_TICK_INTERVAL;

   //Manage PPP related timers
   if(context->pppTickCounter >= PPP_TICK_INTERVAL)
   {
      //Loop through network interfaces
      for(i = 0; i < context->numInterfaces; i++)
      {
         //Make sure the interface has been properly configured
         if(context->interfaces[i].configured)
         {
            pppTick(&context->interfaces[i]);
         }
      }

      //Reset tick counter
      context->pppTickCounter = 0;
   }
#endif

#if (IPV4_SUPPORT == ENABLED && ETH_SUPPORT == ENABLED)
   //Increment tick counter
   context->arpTickCounter += NET_TICK_INTERVAL;

   //Manage ARP cache
   if(context->arpTickCounter >= ARP_TICK_INTERVAL)
   {
      //Loop through network interfaces
      for(i = 0; i < context->numInterfaces; i++)
      {
         //Make sure the interface has been properly configured
         if(context->interfaces[i].configured)
         {
            arpTick(&context->interfaces[i]);
         }
      }

      //Reset tick counter
      context->arpTickCounter = 0;
   }
#endif

#if (IPV4_SUPPORT == ENABLED && IPV4_FRAG_SUPPORT == ENABLED)
   //Increment tick counter
   context->ipv4FragTickCounter += NET_TICK_INTERVAL;

   //Handle IPv4 fragment reassembly timeout
   if(context->ipv4FragTickCounter >= IPV4_FRAG_TICK_INTERVAL)
   {
      //Loop through network interfaces
      for(i = 0; i < context->numInterfaces; i++)
      {
         //Make sure the interface has been properly configured
         if(context->interfaces[i].configured)
         {
            ipv4FragTick(&context->interfaces[i]);
         }
      }

      //Reset tick counter
      context->ipv4FragTickCounter = 0;
   }
#endif

#if (IPV4_SUPPORT == ENABLED && (IGMP_HOST_SUPPORT == ENABLED || \
   IGMP_ROUTER_SUPPORT == ENABLED || IGMP_SNOOPING_SUPPORT == ENABLED))
   //Increment tick counter
   context->igmpTickCounter += NET_TICK_INTERVAL;

   //Handle IGMP related timers
   if(context->igmpTickCounter >= IGMP_TICK_INTERVAL)
   {
      //Loop through network interfaces
      for(i = 0; i < context->numInterfaces; i++)
      {
         //Make sure the interface has been properly configured
         if(context->interfaces[i].configured)
         {
            igmpTick(&context->interfaces[i]);
         }
      }

      //Reset tick counter
      context->igmpTickCounter = 0;
   }
#endif

#if (IPV4_SUPPORT == ENABLED && AUTO_IP_SUPPORT == ENABLED)
   //Increment tick counter
   context->autoIpTickCounter += NET_TICK_INTERVAL;

   //Handle Auto-IP related timers
   if(context->autoIpTickCounter >= AUTO_IP_TICK_INTERVAL)
   {
      //Loop through network interfaces
      for(i = 0; i < context->numInterfaces; i++)
      {
         autoIpTick(context->interfaces[i].autoIpContext);
      }

      //Reset tick counter
      context->autoIpTickCounter = 0;
   }
#endif

#if (IPV4_SUPPORT == ENABLED && DHCP_CLIENT_SUPPORT == ENABLED)
   //Increment tick counter
   context->dhcpClientTickCounter += NET_TICK_INTERVAL;

   //Handle DHCP client related timers
   if(context->dhcpClientTickCounter >= DHCP_CLIENT_TICK_INTERVAL)
   {
      //Loop through network interfaces
      for(i = 0; i < context->numInterfaces; i++)
      {
         dhcpClientTick(context->interfaces[i].dhcpClientContext);
      }

      //Reset tick counter
      context->dhcpClientTickCounter = 0;
   }
#endif

#if (IPV4_SUPPORT == ENABLED && DHCP_SERVER_SUPPORT == ENABLED)
   //Increment tick counter
   context->dhcpServerTickCounter += NET_TICK_INTERVAL;

   //Handle DHCP server related timers
   if(context->dhcpServerTickCounter >= DHCP_SERVER_TICK_INTERVAL)
   {
      //Loop through network interfaces
      for(i = 0; i < context->numInterfaces; i++)
      {
         dhcpServerTick(context->interfaces[i].dhcpServerContext);
      }

      //Reset tick counter
      context->dhcpServerTickCounter = 0;
   }
#endif

#if (IPV4_SUPPORT == ENABLED && NAT_SUPPORT == ENABLED)
   //Increment tick counter
   context->natTickCounter += NET_TICK_INTERVAL;

   //Manage NAT related timers
   if(context->natTickCounter >= NAT_TICK_INTERVAL)
   {
      //NAT timer handler
      natTick(context->natContext);
      //Reset tick counter
      context->natTickCounter = 0;
   }
#endif

#if (IPV6_SUPPORT == ENABLED && IPV6_FRAG_SUPPORT == ENABLED)
   //Increment tick counter
   context->ipv6FragTickCounter += NET_TICK_INTERVAL;

   //Handle IPv6 fragment reassembly timeout
   if(context->ipv6FragTickCounter >= IPV6_FRAG_TICK_INTERVAL)
   {
      //Loop through network interfaces
      for(i = 0; i < context->numInterfaces; i++)
      {
         //Make sure the interface has been properly configured
         if(context->interfaces[i].configured)
         {
            ipv6FragTick(&context->interfaces[i]);
         }
      }

      //Reset tick counter
      context->ipv6FragTickCounter = 0;
   }
#endif

#if (IPV6_SUPPORT == ENABLED && MLD_NODE_SUPPORT == ENABLED)
   //Increment tick counter
   context->mldTickCounter += NET_TICK_INTERVAL;

   //Handle MLD related timers
   if(context->mldTickCounter >= MLD_TICK_INTERVAL)
   {
      //Loop through network interfaces
      for(i = 0; i < context->numInterfaces; i++)
      {
         //Make sure the interface has been properly configured
         if(context->interfaces[i].configured)
         {
            mldTick(&context->interfaces[i]);
         }
      }

      //Reset tick counter
      context->mldTickCounter = 0;
   }
#endif

#if (IPV6_SUPPORT == ENABLED && NDP_SUPPORT == ENABLED)
   //Increment tick counter
   context->ndpTickCounter += NET_TICK_INTERVAL;

   //Handle NDP related timers
   if(context->ndpTickCounter >= NDP_TICK_INTERVAL)
   {
      //Loop through network interfaces
      for(i = 0; i < context->numInterfaces; i++)
      {
         //Make sure the interface has been properly configured
         if(context->interfaces[i].configured)
         {
            ndpTick(&context->interfaces[i]);
         }
      }

      //Reset tick counter
      context->ndpTickCounter = 0;
   }
#endif

#if (IPV6_SUPPORT == ENABLED && NDP_ROUTER_ADV_SUPPORT == ENABLED)
   //Increment tick counter
   context->ndpRouterAdvTickCounter += NET_TICK_INTERVAL;

   //Handle RA service related timers
   if(context->ndpRouterAdvTickCounter >= NDP_ROUTER_ADV_TICK_INTERVAL)
   {
      //Loop through network interfaces
      for(i = 0; i < context->numInterfaces; i++)
      {
         ndpRouterAdvTick(context->interfaces[i].ndpRouterAdvContext);
      }

      //Reset tick counter
      context->ndpRouterAdvTickCounter = 0;
   }
#endif

#if (IPV6_SUPPORT == ENABLED && DHCPV6_CLIENT_SUPPORT == ENABLED)
   //Increment tick counter
   context->dhcpv6ClientTickCounter += NET_TICK_INTERVAL;

   //Handle DHCPv6 client related timers
   if(context->dhcpv6ClientTickCounter >= DHCPV6_CLIENT_TICK_INTERVAL)
   {
      //Loop through network interfaces
      for(i = 0; i < context->numInterfaces; i++)
      {
         dhcpv6ClientTick(context->interfaces[i].dhcpv6ClientContext);
      }

      //Reset tick counter
      context->dhcpv6ClientTickCounter = 0;
   }
#endif

#if (TCP_SUPPORT == ENABLED)
   //Increment tick counter
   context->tcpTickCounter += NET_TICK_INTERVAL;

   //Manage TCP related timers
   if(context->tcpTickCounter >= TCP_TICK_INTERVAL)
   {
      //TCP timer handler
      tcpTick(context);
      //Reset tick counter
      context->tcpTickCounter = 0;
   }
#endif

#if (DNS_CLIENT_SUPPORT == ENABLED || MDNS_CLIENT_SUPPORT == ENABLED || \
   NBNS_CLIENT_SUPPORT == ENABLED || LLMNR_CLIENT_SUPPORT == ENABLED)
   //Increment tick counter
   context->dnsTickCounter += NET_TICK_INTERVAL;

   //Manage DNS cache
   if(context->dnsTickCounter >= DNS_TICK_INTERVAL)
   {
      //DNS timer handler
      dnsTick(context);
      //Reset tick counter
      context->dnsTickCounter = 0;
   }
#endif

#if (MDNS_RESPONDER_SUPPORT == ENABLED)
   //Increment tick counter
   context->mdnsResponderTickCounter += NET_TICK_INTERVAL;

   //Manage mDNS probing and announcing
   if(context->mdnsResponderTickCounter >= MDNS_RESPONDER_TICK_INTERVAL)
   {
      //Loop through network interfaces
      for(i = 0; i < context->numInterfaces; i++)
      {
         mdnsResponderTick(context->interfaces[i].mdnsResponderContext);
      }

      //Reset tick counter
      context->mdnsResponderTickCounter = 0;
   }
#endif

#if (DNS_SD_RESPONDER_SUPPORT == ENABLED)
   //Increment tick counter
   context->dnsSdResponderTickCounter += NET_TICK_INTERVAL;

   //Manage DNS-SD probing and announcing
   if(context->dnsSdResponderTickCounter >= DNS_SD_RESPONDER_TICK_INTERVAL)
   {
      //Loop through network interfaces
      for(i = 0; i < context->numInterfaces; i++)
      {
         dnsSdResponderTick(context->interfaces[i].dnsSdResponderContext);
      }

      //Reset tick counter
      context->dnsSdResponderTickCounter = 0;
   }
#endif

   //Loop through the timer callback table
   for(i = 0; i < NET_MAX_TIMER_CALLBACKS; i++)
   {
      //Point to the current entry
      entry = &context->timerCallbacks[i];

      //Any registered callback?
      if(entry->callback != NULL)
      {
         //Increment timer value
         entry->timerValue += NET_TICK_INTERVAL;

         //Timer period elapsed?
         if(entry->timerValue >= entry->timerPeriod)
         {
            //Invoke user callback function
            entry->callback(entry->param);
            //Reload timer
            entry->timerValue = 0;
         }
      }
   }
}


/**
 * @brief Start timer
 * @param[in] timer Pointer to the timer structure
 * @param[in] interval Time interval
 **/

#if defined(_OS_PORT_NONE_H)
/*@
   requires \valid(timer);
   requires \initialized(&systemTicks);
   terminates \true;
   exits \false;
   assigns timer->startTime \from systemTicks,indirect:timer;
   assigns timer->interval \from interval,indirect:timer;
   assigns timer->running \from indirect:timer;
   ensures \initialized(&timer->startTime);
   ensures timer->interval == interval;
   ensures \initialized(&timer->interval);
   ensures timer->running == TRUE;
   ensures \initialized(&timer->running);
*/
#endif
void netStartTimer(NetTimer *timer, systime_t interval)
{
   //Start timer
   timer->startTime = osGetSystemTime();
   timer->interval = interval;
   timer->running = TRUE;
}


/**
 * @brief Stop timer
 * @param[in] timer Pointer to the timer structure
 **/

/*@
   requires valid: \valid(timer);
   terminates \true;
   exits \false;
   assigns timer->running \from indirect: timer;
   ensures stopped: timer->running == FALSE;
   ensures \initialized(&timer->running);
*/
void netStopTimer(NetTimer *timer)
{
   //Stop timer
   timer->running = FALSE;
}


/**
 * @brief Check whether the timer is running
 * @param[in] timer Pointer to the timer structure
 * @return TRUE if the timer is running, else FALSE
 **/

/*@
   requires valid: \valid_read(timer) && \initialized(&timer->running);
   assigns \nothing;
   ensures value: \result == timer->running;
*/
bool_t netTimerRunning(NetTimer *timer)
{
   //Return TRUE if the timer is running
   return timer->running;
}


/**
 * @brief Check whether the timer has expired
 * @param[in] timer Pointer to the timer structure
 * @return TRUE if the timer has expired, else FALSE
 **/

#if defined(_OS_PORT_NONE_H)
/*@
   requires \valid_read(timer);
   requires \initialized(&timer->running);
   requires timer->running != 0 ==> \initialized(&timer->startTime) && \initialized(&timer->interval);
   requires \initialized(&systemTicks);
   terminates \true;
   exits \false;
   assigns \result \from indirect:timer,indirect:timer->running,indirect:timer->startTime,indirect:timer->interval,indirect:systemTicks;
   ensures \result == FALSE || \result == TRUE;
   ensures timer->running == 0 ==> \result == FALSE;
   ensures timer->running != 0 && timer->interval == 0 ==> \result == TRUE;
*/
#endif
bool_t netTimerExpired(NetTimer *timer)
{
   bool_t expired;
   systime_t time;

   //Initialize flag
   expired = FALSE;
   //Get current time
   time = osGetSystemTime();

   //Check whether the timer is running
   if(timer->running)
   {
      //Check whether the specified time interval has elapsed
      if((time - timer->startTime) >= timer->interval)
      {
         expired = TRUE;
      }
   }

   //Return TRUE if the timer has expired
   return expired;
}


/**
 * @brief Get the remaining value of the running timer
 * @param[in] timer Pointer to the timer structure
 * @return Remaining time
 **/

#if defined(_OS_PORT_NONE_H)
/*@
   requires \valid_read(timer);
   requires \initialized(&timer->running);
   requires timer->running != 0 ==> \initialized(&timer->startTime) && \initialized(&timer->interval);
   requires \initialized(&systemTicks);
   terminates \true;
   exits \false;
   assigns \result \from timer->startTime,timer->interval,systemTicks,indirect:timer,indirect:timer->running,indirect:timer->startTime,indirect:timer->interval,indirect:systemTicks;
   ensures timer->running == 0 ==> \result == 0;
   ensures timer->running != 0 ==> 0 <= \result <= timer->interval;
*/
#endif
systime_t netGetRemainingTime(NetTimer *timer)
{
   systime_t time;
   systime_t remaining;

   //Initialize variable
   remaining = 0;
   //Get current time
   time = osGetSystemTime();

   //Check whether the timer is running
   if(timer->running)
   {
      //Calculate remaining time
      if((time - timer->startTime) < timer->interval)
      {
         remaining = timer->startTime + timer->interval - time;
      }
   }

   //Return remaining time
   return remaining;
}


/**
 * @brief Initialize random number generator
 * @param[in] context Pointer to the TCP/IP stack context
 **/

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void netInitRand(NetContext *context)
{
   uint_t i;
   NetRandState *state;
   uint8_t iv[10];

   //Point to the PRNG state
   state = &context->randState;

   //Increment invocation counter
   state->counter++;

   //Copy the EUI-64 identifier of the default interface
   eui64CopyAddr(iv, &context->interfaces[0].eui64);
   //Append the invocation counter
   STORE16BE(state->counter, iv + sizeof(Eui64));

   //Clear the 288-bit internal state
   osMemset(state->s, 0, 36);

   //Let (s1, s2, ..., s93) = (K1, ..., K80, 0, ..., 0)
   for(i = 0; i < 10; i++)
   {
      state->s[i] = context->randSeed[i];
   }

   //Load the 80-bit initialization vector
   for(i = 0; i < 10; i++)
   {
      state->s[12 + i] = iv[i];
   }

   //Let (s94, s95, ..., s177) = (IV1, ..., IV80, 0, ..., 0)
   for(i = 11; i < 22; i++)
   {
      state->s[i] = (state->s[i + 1] << 5) | (state->s[i] >> 3);
   }

   //Let (s178, s279, ..., s288) = (0, ..., 0, 1, 1, 1)
   NET_RAND_STATE_SET_BIT(state->s, 286, 1);
   NET_RAND_STATE_SET_BIT(state->s, 287, 1);
   NET_RAND_STATE_SET_BIT(state->s, 288, 1);

   //The state is rotated over 4 full cycles, without generating key stream bit
   for(i = 0; i < (4 * 288); i++)
   {
      netGenerateRandBit(state);
   }
}


/**
 * @brief Generate a random 32-bit value
 * @param[in] context Pointer to the TCP/IP stack context
 * @return Random value
 **/

/*@
   requires \valid(context);
   requires \initialized(context->randState.s + (0 .. 35));
   requires \initialized(&context->entropy);
   terminates \true;
   exits \false;
   assigns context->randState.s[0 .. 35], \result
      \from context->randState.s[0 .. 35], context->entropy, indirect:context;
   ensures \initialized(context->randState.s + (0 .. 35));
*/
uint32_t netGenerateRand(NetContext *context)
{
   uint_t i;
   uint32_t value;

   //Initialize value
   value = 0;

   //Generate a random 32-bit value
   /*@
      loop invariant 0 <= i <= 32;
      loop invariant \initialized(context->randState.s + (0 .. 35));
      loop assigns i, value, context->randState.s[0 .. 35];
      loop variant 32 - i;
   */
   for(i = 0; i < 32; i++)
   {
      value |= netGenerateRandBit(&context->randState) << i;
   }

   //Return the random value
   return value + context->entropy;
}


/**
 * @brief Generate a random value in the specified range
 * @param[in] context Pointer to the TCP/IP stack context
 * @param[in] min Lower bound
 * @param[in] max Upper bound
 * @return Random value in the specified range
 **/

/*@
   requires max > min ==> \valid(context);
   requires max > min ==> \initialized(context->randState.s + (0 .. 35));
   requires max > min ==> \initialized(&context->entropy);
   terminates \true;
   exits \false;
   assigns context->randState.s[0 .. (max > min ? 35 : -1)], \result
      \from min, max, context->randState.s[0 .. (max > min ? 35 : -1)],
         (&context->entropy)[0 .. (max > min ? 0 : -1)], indirect:context, indirect:min, indirect:max;
   ensures max <= min ==> \result == min;
   ensures max > min ==> min <= \result <= max;
   ensures max > min ==> \initialized(context->randState.s + (0 .. 35));
*/
uint32_t netGenerateRandRange(NetContext *context, uint32_t min, uint32_t max)
{
   uint32_t value;

   //The full uint32_t range cannot be represented by a 32-bit modulus
   if(min == 0 && max == UINT32_MAX)
   {
      value = netGenerateRand(context);
   }
   //Valid parameters?
   else if(max > min)
   {
      //Pick up a random value in the given range
      value = min + (netGenerateRand(context) % (max - min + 1));
   }
   else
   {
      //Use default value
      value = min;
   }

   //Return the random value
   return value;
}


/**
 * @brief Get a string of random data
 * @param[in] context Pointer to the TCP/IP stack context
 * @param[out] data Buffer where to store random data
 * @param[in] length Number of random bytes to generate
 **/

/*@
   requires length > 0 ==> \valid(context);
   requires length > 0 ==> \valid(data + (0 .. length - 1));
   requires length > 0 ==> \initialized(context->randState.s + (0 .. 35));
   requires length > 0 ==> \initialized(&context->entropy);
   terminates \true;
   exits \false;
   assigns context->randState.s[0 .. (length > 0 ? 35 : -1)], data[0 .. length - 1]
      \from context->randState.s[0 .. (length > 0 ? 35 : -1)],
         (&context->entropy)[0 .. (length > 0 ? 0 : -1)],
         indirect:context, indirect:data, indirect:length;
   ensures length > 0 ==> \initialized(context->randState.s + (0 .. 35));
   ensures \initialized(data + (0 .. length - 1));
   ensures length > 0 && \initialized{Pre}(&context->running) ==> \initialized(&context->running);
*/
void netGenerateRandData(NetContext *context, uint8_t *data, size_t length)
{
   size_t i;
   size_t j;

   //Generate a string of random data
   /*@
      loop invariant 0 <= i <= length;
      loop invariant length > 0 ==> \initialized(context->randState.s + (0 .. 35));
      loop invariant length > 0 ==> \initialized(&context->entropy);
      loop invariant \initialized(data + (0 .. i - 1));
      loop invariant length > 0 && \initialized{Pre}(&context->running) ==> \initialized(&context->running);
      loop assigns i, j, data[0 .. length - 1],
         context->randState.s[0 .. (length > 0 ? 35 : -1)];
      loop variant length - i;
   */
   for(i = 0; i < length; i++)
   {
      //Initialize value
      data[i] = 0;

      /*@ assert byte_state_partition:
         \forall integer k; 0 <= k <= i ==>
            (\separated(data + k, context->randState.s + (0 .. 35)) ||
             (\exists integer q; 0 <= q < 36 && data + k == context->randState.s + q));
      */
      //Generate a random 8-bit value
      /*@
         loop invariant 0 <= j <= 8;
         loop invariant \initialized(context->randState.s + (0 .. 35));
         loop invariant \initialized(&context->entropy);
         loop invariant \initialized(data + (0 .. i));
         loop invariant \initialized{Pre}(&context->running) ==> \initialized(&context->running);
         loop assigns j, data[i], context->randState.s[0 .. 35];
         loop variant 8 - j;
      */
      for(j = 0; j < 8; j++)
      {
         data[i] |= netGenerateRandBit(&context->randState) << j;
      }

      data[i] += context->entropy;
   }
}


/**
 * @brief Generate one random bit
 * @param[in] state Pointer to the PRNG state
 * @return Key stream bit
 **/

/*@
   requires \valid(state);
   requires \initialized(state->s + (0 .. 35));
   terminates \true;
   exits \false;
   assigns state->s[0 .. 35], \result \from state->s[0 .. 35], indirect:state;
   ensures \initialized(state->s + (0 .. 35));
   ensures \result <= 1;
*/
uint32_t netGenerateRandBit(NetRandState *state)
{
   uint_t i;
   uint8_t t1;
   uint8_t t2;
   uint8_t t3;
   uint8_t z;

   //Let t1 = s66 + s93
   t1 = NET_RAND_GET_BIT(state->s, 66);
   t1 ^= NET_RAND_GET_BIT(state->s, 93);
   //@ assert rand_pair_1: t1 <= 1;

   //Let t2 = s162 + s177
   t2 = NET_RAND_GET_BIT(state->s, 162);
   t2 ^= NET_RAND_GET_BIT(state->s, 177);
   //@ assert rand_pair_2: t2 <= 1;

   //Let t3 = s243 + s288
   t3 = NET_RAND_GET_BIT(state->s, 243);
   t3 ^= NET_RAND_GET_BIT(state->s, 288);
   //@ assert rand_pair_3: t3 <= 1;

   //Generate a key stream bit z
   z = t1 ^ t2 ^ t3;
   //@ assert rand_output_bit: z <= 1;

   //Let t1 = t1 + s91.s92 + s171
   t1 ^= NET_RAND_GET_BIT(state->s, 91) & NET_RAND_GET_BIT(state->s, 92);
   t1 ^= NET_RAND_GET_BIT(state->s, 171);
   //@ assert rand_feedback_1: t1 <= 1;
   //@ assert rand_feedback_1_cases: t1 == 0 || t1 == 1;

   //Let t2 = t2 + s175.s176 + s264
   t2 ^= NET_RAND_GET_BIT(state->s, 175) & NET_RAND_GET_BIT(state->s, 176);
   t2 ^= NET_RAND_GET_BIT(state->s, 264);
   //@ assert rand_feedback_2: t2 <= 1;

   //Let t3 = t3 + s286.s287 + s69
   t3 ^= NET_RAND_GET_BIT(state->s, 286) & NET_RAND_GET_BIT(state->s, 287);
   t3 ^= NET_RAND_GET_BIT(state->s, 69);
   //@ assert rand_feedback_3: t3 <= 1;

   //Rotate the internal state
   /*@
      loop invariant 0 <= i <= 35;
      loop invariant \initialized(state->s + (0 .. 35));
      loop assigns i, state->s[1 .. 35];
      loop variant i;
   */
   for(i = 35; i > 0; i--)
   {
      state->s[i] = (state->s[i] << 1) | (state->s[i - 1] >> 7);
   }

   state->s[0] = state->s[0] << 1;

   //Let s1 = t3
   NET_RAND_STATE_SET_BIT(state->s, 1, t3);
   //Let s94 = t1
   NET_RAND_STATE_SET_BIT(state->s, 94, t1);
   //Let s178 = t2
   NET_RAND_STATE_SET_BIT(state->s, 178, t2);

   //Return one bit of key stream
   return z;
}
