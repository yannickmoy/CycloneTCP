/**
 * @file net.h
 * @brief TCP/IP stack core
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

#ifndef _NET_H
#define _NET_H

//Forward declaration of NetContext structure
struct _NetContext;
#define NetContext struct _NetContext

//Forward declaration of NetInterface structure
struct _NetInterface;
#define NetInterface struct _NetInterface

//Dependencies
#include "os_port.h"
#include "net_config.h"
#include "core/net_legacy.h"
#include "core/net_mem.h"
#include "core/net_misc.h"
#include "core/nic.h"
#include "core/ethernet.h"
#include "core/ip.h"
#include "ipv4/ipv4.h"
#include "ipv4/ipv4_frag.h"
#include "ipv4/ipv4_routing.h"
#include "ipv4/icmp.h"
#include "ipv4/arp.h"
#include "ipv4/auto_ip.h"
#include "igmp/igmp_host.h"
#include "igmp/igmp_router.h"
#include "igmp/igmp_snooping.h"
#include "dhcp/dhcp_client.h"
#include "dhcp/dhcp_server.h"
#include "nat/nat.h"
#include "ipv6/ipv6.h"
#include "ipv6/ipv6_frag.h"
#include "ipv6/ipv6_routing.h"
#include "ipv6/icmpv6.h"
#include "ipv6/ndp.h"
#include "ipv6/ndp_router_adv.h"
#include "ipv6/slaac.h"
#include "mld/mld_node.h"
#include "dhcpv6/dhcpv6_client.h"
#include "dns/dns_client.h"
#include "mdns/mdns_responder.h"
#include "mdns/mdns_common.h"
#include "dns_sd/dns_sd_responder.h"
#include "ppp/ppp.h"
#include "cpu_endian.h"
#include "error.h"


/*
 * CycloneTCP Open is licensed under GPL version 2. In particular:
 *
 * - If you link your program to CycloneTCP Open, the result is a derivative
 *   work that can only be distributed under the same GPL license terms.
 *
 * - If additions or changes to CycloneTCP Open are made, the result is a
 *   derivative work that can only be distributed under the same license terms.
 *
 * - The GPL license requires that you make the source code available to
 *   whoever you make the binary available to.
 *
 * - If you sell or distribute a hardware product that runs CycloneTCP Open,
 *   the GPL license requires you to provide public and full access to all
 *   source code on a nondiscriminatory basis.
 *
 * If you fully understand and accept the terms of the GPL license, then edit
 * the os_port_config.h header and add the following directive:
 *
 * #define GPL_LICENSE_TERMS_ACCEPTED
 */

#ifndef GPL_LICENSE_TERMS_ACCEPTED
   #error Before compiling CycloneTCP Open, you must accept the terms of the GPL license
#endif

//Version string
#define CYCLONE_TCP_VERSION_STRING "2.6.8"
//Major version
#define CYCLONE_TCP_MAJOR_VERSION 2
//Minor version
#define CYCLONE_TCP_MINOR_VERSION 6
//Revision number
#define CYCLONE_TCP_REV_NUMBER 8

//RTOS support
#ifndef NET_RTOS_SUPPORT
   #define NET_RTOS_SUPPORT ENABLED
#elif (NET_RTOS_SUPPORT != ENABLED && NET_RTOS_SUPPORT != DISABLED)
   #error NET_RTOS_SUPPORT parameter is not valid
#endif

//Network interface statistics support
#ifndef NET_IF_STATS_SUPPORT
#if (MIB2_SUPPORT == ENABLED || IF_MIB_SUPPORT == ENABLED)
   #define NET_IF_STATS_SUPPORT ENABLED
#else
   #define NET_IF_STATS_SUPPORT DISABLED
#endif
#elif (NET_IF_STATS_SUPPORT != ENABLED && NET_IF_STATS_SUPPORT != DISABLED)
   #error NET_IF_STATS_SUPPORT parameter is not valid
#endif

//Loopback interface support
#ifndef NET_LOOPBACK_IF_SUPPORT
   #define NET_LOOPBACK_IF_SUPPORT DISABLED
#elif (NET_LOOPBACK_IF_SUPPORT != ENABLED && NET_LOOPBACK_IF_SUPPORT != DISABLED)
   #error NET_LOOPBACK_IF_SUPPORT parameter is not valid
#endif

//Maximum number of link change callback functions that can be registered
#ifndef NET_MAX_LINK_CHANGE_CALLBACKS
   #define NET_MAX_LINK_CHANGE_CALLBACKS 6
#elif (NET_MAX_LINK_CHANGE_CALLBACKS < 1)
   #error NET_MAX_LINK_CHANGE_CALLBACKS parameter is not valid
#endif

//Maximum number of timer callback functions that can be registered
#ifndef NET_MAX_TIMER_CALLBACKS
   #define NET_MAX_TIMER_CALLBACKS 6
#elif (NET_MAX_TIMER_CALLBACKS < 1)
   #error NET_MAX_TIMER_CALLBACKS parameter is not valid
#endif

//Maximum length of interface name
#ifndef NET_MAX_IF_NAME_LEN
   #define NET_MAX_IF_NAME_LEN 8
#elif (NET_MAX_IF_NAME_LEN < 6)
   #error NET_MAX_IF_NAME_LEN parameter is not valid
#endif

//Maximum length of host name
#ifndef NET_MAX_HOSTNAME_LEN
   #define NET_MAX_HOSTNAME_LEN 24
#elif (NET_MAX_HOSTNAME_LEN < 1)
   #error NET_MAX_HOSTNAME_LEN parameter is not valid
#endif

//Size of the seed
#ifndef NET_RAND_SEED_SIZE
   #define NET_RAND_SEED_SIZE 16
#elif (NET_RAND_SEED_SIZE < 10)
   #error NET_RAND_SEED_SIZE parameter is not valid
#endif

//Stack size required to run the TCP/IP task
#ifndef NET_TASK_STACK_SIZE
   #define NET_TASK_STACK_SIZE 650
#elif (NET_TASK_STACK_SIZE < 1)
   #error NET_TASK_STACK_SIZE parameter is not valid
#endif

//Priority at which the TCP/IP task should run
#ifndef NET_TASK_PRIORITY
   #define NET_TASK_PRIORITY OS_TASK_PRIORITY_HIGH
#endif

//TCP/IP stack tick interval
#ifndef NET_TICK_INTERVAL
   #define NET_TICK_INTERVAL 100
#elif (NET_TICK_INTERVAL < 10)
   #error NET_TICK_INTERVAL parameter is not valid
#endif

//Get system tick count
#ifndef netGetSystemTickCount
   #define netGetSystemTickCount() osGetSystemTime()
#endif

//Network interface statistics
#if (NET_IF_STATS_SUPPORT == ENABLED)
   #define NET_IF_STATS_SET_TIME_TICKS(name, value) interface->ifStats.name = value
   #define NET_IF_STATS_INC_COUNTER32(name, value) interface->ifStats.name += value
   #define NET_IF_STATS_INC_COUNTER64(name, value) interface->ifStats.name += value
#else
   #define NET_IF_STATS_SET_TIME_TICKS(name, value)
   #define NET_IF_STATS_INC_COUNTER32(name, value)
   #define NET_IF_STATS_INC_COUNTER64(name, value)
#endif

//C++ guard
#ifdef __cplusplus
extern "C" {
#endif


/**
 * @brief Network interface statistics
 **/

typedef struct
{
   uint32_t lastChange;
   uint64_t inOctets;
   uint64_t inUcastPkts;
   uint32_t inNUcastPkts;
   uint64_t inMulticastPkts;
   uint64_t inBroadcastPkts;
   uint32_t inUnknownProtos;
   uint32_t inDiscards;
   uint32_t inErrors;
   uint64_t outOctets;
   uint64_t outUcastPkts;
   uint32_t outNUcastPkts;
   uint64_t outMulticastPkts;
   uint64_t outBroadcastPkts;
   uint32_t outDiscards;
   uint32_t outErrors;
} NetIfStats;


/**
 * @brief Network interface
 **/

struct _NetInterface
{
   NetContext *netContext;                        ///<TCP/IP stack context
   uint_t index;                                  ///<Zero-based index
   uint32_t id;                                   ///<A unique number identifying the interface
   Eui64 eui64;                                   ///<EUI-64 interface identifier
   char_t name[NET_MAX_IF_NAME_LEN + 1];          ///<A unique name identifying the interface
   char_t hostname[NET_MAX_HOSTNAME_LEN + 1];     ///<Host name
   const NicDriver *nicDriver;                    ///<NIC driver
   const SpiDriver *spiDriver;                    ///<Underlying SPI driver
   const UartDriver *uartDriver;                  ///<Underlying UART driver
   const ExtIntDriver *extIntDriver;              ///<External interrupt line driver
   uint8_t nicContext[NIC_CONTEXT_SIZE];          ///<Driver specific context
   OsEvent nicTxEvent;                            ///<Network controller TX event
   bool_t nicEvent;                               ///<A NIC event is pending
   NicLinkState adminLinkState;                   ///<Administrative link state
   bool_t linkState;                              ///<Link state
   uint32_t linkSpeed;                            ///<Link speed
   NicDuplexMode duplexMode;                      ///<Duplex mode
   bool_t configured;                             ///<Configuration done
   systime_t initialRto;                          ///<TCP initial retransmission timeout
#if (ETH_SUPPORT == ENABLED)
   const PhyDriver *phyDriver;                    ///<Ethernet PHY driver
   uint8_t phyAddr;                               ///<PHY address
   bool_t phyEvent;                               ///<A PHY event is pending
   const SwitchDriver *switchDriver;              ///<Ethernet switch driver
   const SmiDriver *smiDriver;                    ///<SMI driver
   MacAddr macAddr;                               ///<Link-layer address
   MacFilterEntry macAddrFilter[MAC_ADDR_FILTER_SIZE]; ///<MAC filter table
   bool_t promiscuous;                            ///<Promiscuous mode
   bool_t acceptAllMulticast;                     ///<Accept all frames with a multicast destination address
#endif
#if (ETH_VLAN_SUPPORT == ENABLED)
   uint16_t vlanId;                               ///<VLAN identifier (802.1Q)
#endif
#if (ETH_VMAN_SUPPORT == ENABLED)
   uint16_t vmanId;                               ///<VMAN identifier (802.1ad)
#endif
#if (ETH_LLC_SUPPORT == ENABLED)
   LlcRxCallback llcRxCallback;                   ///<LLC frame received callback (802.2)
   void *llcRxParam;                              ///<Callback parameter
#endif
#if (ETH_PORT_TAGGING_SUPPORT == ENABLED)
   uint8_t port;                                  ///<Switch port identifier
#endif
#if (ETH_VIRTUAL_IF_SUPPORT == ENABLED || ETH_VLAN_SUPPORT == ENABLED || \
   ETH_PORT_TAGGING_SUPPORT == ENABLED)
   NetInterface *parent;                          ///<Interface on top of which the virtual interface runs
#endif
#if (PPP_SUPPORT == ENABLED)
   PppContext *pppContext;                        ///<PPP context
#endif
#if (IPV4_SUPPORT == ENABLED)
   Ipv4Context ipv4Context;                       ///<IPv4 context
#endif
#if (IPV4_SUPPORT == ENABLED && IPV4_STATS_SUPPORT == ENABLED)
   IpIfStats ipv4IfStats;                         ///<Per-interface IPv4 statistics
#endif
#if (IPV4_SUPPORT == ENABLED && ETH_SUPPORT == ENABLED)
   bool_t enableArp;                              ///<Enable address resolution using ARP
   systime_t arpReachableTime;                    ///<ARP reachable time
   systime_t arpProbeTimeout;                     ///<ARP probe timeout
   ArpCacheEntry arpCache[ARP_CACHE_SIZE];        ///<ARP cache
#endif
#if (IPV4_SUPPORT == ENABLED && IGMP_HOST_SUPPORT == ENABLED)
   IgmpHostContext igmpHostContext;               ///<IGMP host context
#endif
#if (IPV4_SUPPORT == ENABLED && IGMP_ROUTER_SUPPORT == ENABLED)
   IgmpRouterContext *igmpRouterContext;          ///<IGMP router context
#endif
#if (IPV4_SUPPORT == ENABLED && IGMP_SNOOPING_SUPPORT == ENABLED)
   IgmpSnoopingContext *igmpSnoopingContext;      ///<IGMP snooping switch context
#endif
#if (IPV4_SUPPORT == ENABLED && AUTO_IP_SUPPORT == ENABLED)
   AutoIpContext *autoIpContext;                  ///<Auto-IP context
#endif
#if (IPV4_SUPPORT == ENABLED && DHCP_CLIENT_SUPPORT == ENABLED)
   DhcpClientContext *dhcpClientContext;          ///<DHCP client context
#endif
#if (IPV4_SUPPORT == ENABLED && DHCP_SERVER_SUPPORT == ENABLED)
   DhcpServerContext *dhcpServerContext;          ///<DHCP server context
#endif
#if (IPV6_SUPPORT == ENABLED)
   Ipv6Context ipv6Context;                       ///<IPv6 context
#endif
#if (IPV6_SUPPORT == ENABLED && IPV6_STATS_SUPPORT == ENABLED)
   IpIfStats ipv6IfStats;                         ///<Per-interface IPv6 statistics
#endif
#if (IPV6_SUPPORT == ENABLED && NDP_SUPPORT == ENABLED)
   NdpContext ndpContext;                         ///<NDP context
#endif
#if (IPV6_SUPPORT == ENABLED && NDP_ROUTER_ADV_SUPPORT == ENABLED)
   NdpRouterAdvContext *ndpRouterAdvContext;      ///<RA service context
#endif
#if (IPV6_SUPPORT == ENABLED && MLD_NODE_SUPPORT == ENABLED)
   MldNodeContext mldNodeContext;                 ///<MLD node context
#endif
#if (IPV6_SUPPORT == ENABLED && SLAAC_SUPPORT == ENABLED)
   SlaacContext *slaacContext;                    ///<SLAAC context
#endif
#if (IPV6_SUPPORT == ENABLED && DHCPV6_CLIENT_SUPPORT == ENABLED)
   Dhcpv6ClientContext *dhcpv6ClientContext;      ///<DHCPv6 client context
#endif
#if (MDNS_RESPONDER_SUPPORT == ENABLED)
   MdnsResponderContext *mdnsResponderContext;    ///<mDNS responder context
#endif
#if (DNS_SD_RESPONDER_SUPPORT == ENABLED)
   DnsSdResponderContext *dnsSdResponderContext;  ///<DNS-SD responder context
#endif
#if (NET_IF_STATS_SUPPORT == ENABLED)
   NetIfStats ifStats;                            ///<Network interface statistics
#endif
};


/**
 * @brief TCP/IP stack settings
 **/

typedef struct
{
   OsTaskParameters task;    ///<Task parameters
   NetInterface *interfaces; ///<Network interfaces
   uint_t numInterfaces;     ///<Number of network interfaces
} NetSettings;


/**
 * @brief TCP/IP stack context
 **/

struct _NetContext
{
   bool_t running;                       ///<Operational state of the TCP/IP stack
   bool_t stop;                          ///<Stop request
   OsMutex mutex;                        ///<Mutex preventing simultaneous access to the TCP/IP stack
   OsEvent event;                        ///<Event object to receive notifications from drivers
   OsTaskParameters taskParams;          ///<Task parameters
   OsTaskId taskId;                      ///<Task identifier
   uint32_t entropy;
   systime_t timestamp;
   uint8_t randSeed[NET_RAND_SEED_SIZE]; ///<Random seed
   NetRandState randState;               ///<Pseudo-random number generator state
   NetInterface *interfaces;             ///<Network interfaces
   uint_t numInterfaces;                 ///<Number of network interfaces
   NetLinkChangeCallbackEntry linkChangeCallbacks[NET_MAX_LINK_CHANGE_CALLBACKS];
   NetTimerCallbackEntry timerCallbacks[NET_MAX_TIMER_CALLBACKS];
   systime_t nicTickCounter;             ///<Tick counter to handle periodic operations
   Socket socketTable[SOCKET_MAX_COUNT]; ///<Socket table
#if (PPP_SUPPORT == ENABLED)
   systime_t pppTickCounter;
#endif
#if (IPV4_SUPPORT == ENABLED && ETH_SUPPORT == ENABLED)
   systime_t arpTickCounter;
#endif
#if (IPV4_SUPPORT == ENABLED && IPV4_FRAG_SUPPORT == ENABLED)
   systime_t ipv4FragTickCounter;
#endif
#if (IPV4_SUPPORT == ENABLED && IPV4_ROUTING_SUPPORT == ENABLED)
   Ipv4RoutingTableEntry ipv4RoutingTable[IPV4_ROUTING_TABLE_SIZE];
#endif
#if (IPV4_SUPPORT == ENABLED && (IGMP_HOST_SUPPORT == ENABLED || \
   IGMP_ROUTER_SUPPORT == ENABLED || IGMP_SNOOPING_SUPPORT == ENABLED))
   systime_t igmpTickCounter;
#endif
#if (IPV4_SUPPORT == ENABLED && AUTO_IP_SUPPORT == ENABLED)
   systime_t autoIpTickCounter;
#endif
#if (IPV4_SUPPORT == ENABLED && DHCP_CLIENT_SUPPORT == ENABLED)
   systime_t dhcpClientTickCounter;
#endif
#if (IPV4_SUPPORT == ENABLED && DHCP_SERVER_SUPPORT == ENABLED)
   systime_t dhcpServerTickCounter;
#endif
#if (IPV4_SUPPORT == ENABLED && NAT_SUPPORT == ENABLED)
   NatContext *natContext;               ///<NAT context
   systime_t natTickCounter;
#endif
#if (IPV4_SUPPORT == ENABLED && IPV4_IPSEC_SUPPORT == ENABLED)
   void *ipsecContext;                   ///<IPsec context
   void *ikeContext;                     ///<IKE context
#endif
#if (IPV6_SUPPORT == ENABLED && IPV6_FRAG_SUPPORT == ENABLED)
   systime_t ipv6FragTickCounter;
#endif
#if (IPV6_SUPPORT == ENABLED && IPV6_ROUTING_SUPPORT == ENABLED)
   Ipv6RoutingTableEntry ipv6RoutingTable[IPV6_ROUTING_TABLE_SIZE];
#endif
#if (IPV6_SUPPORT == ENABLED && MLD_NODE_SUPPORT == ENABLED)
   systime_t mldTickCounter;
#endif
#if (IPV6_SUPPORT == ENABLED && NDP_SUPPORT == ENABLED)
   systime_t ndpTickCounter;
#endif
#if (IPV6_SUPPORT == ENABLED && NDP_ROUTER_ADV_SUPPORT == ENABLED)
   systime_t ndpRouterAdvTickCounter;
#endif
#if (IPV6_SUPPORT == ENABLED && DHCPV6_CLIENT_SUPPORT == ENABLED)
   systime_t dhcpv6ClientTickCounter;
#endif
#if (TCP_SUPPORT == ENABLED)
   systime_t tcpTickCounter;
#endif
#if (UDP_SUPPORT == ENABLED)
   UdpRxCallbackEntry udpCallbackTable[UDP_CALLBACK_TABLE_SIZE];
#endif
#if (DNS_CLIENT_SUPPORT == ENABLED || MDNS_CLIENT_SUPPORT == ENABLED || \
   NBNS_CLIENT_SUPPORT == ENABLED || LLMNR_CLIENT_SUPPORT == ENABLED)
   systime_t dnsTickCounter;
   DnsCacheEntry dnsCache[DNS_CACHE_SIZE];
#endif
#if (MDNS_RESPONDER_SUPPORT == ENABLED)
   systime_t mdnsResponderTickCounter;
#endif
#if (DNS_SD_RESPONDER_SUPPORT == ENABLED)
   systime_t dnsSdResponderTickCounter;
#endif
#if (IPV4_SUPPORT == ENABLED && IPV4_STATS_SUPPORT == ENABLED)
   IpSystemStats ipv4SystemStats;        ///<System-wide IPv4 statistics
#endif
#if (IPV4_SUPPORT == ENABLED && ICMP_STATS_SUPPORT == ENABLED)
   IcmpStats icmpStats;                  ///<ICMP statistics
#endif
#if (IPV6_SUPPORT == ENABLED && IPV6_STATS_SUPPORT == ENABLED)
   IpSystemStats ipv6SystemStats;        ///<System-wide IPv6 statistics
#endif
#if (IPV6_SUPPORT == ENABLED && ICMPV6_STATS_SUPPORT == ENABLED)
   IcmpStats icmpv6Stats;                ///<ICMPv6 statistics
#endif
};


/*@
#if (ETH_VIRTUAL_IF_SUPPORT == ENABLED || ETH_VLAN_SUPPORT == ENABLED || ETH_PORT_TAGGING_SUPPORT == ENABLED)
   // Reflexive reachability through any finite number of parent links.
   // This definition permits cycles; traversal is bounded by numInterfaces.
   // Keep reachability structural: validity and pointer safety are separate
   // requirements, so allocating unrelated locals does not change this relation.
   inductive nicParentReachable{L}(NetInterface *root, NetInterface *node) {
      case nic_parent_self{L}:
         \forall NetInterface *root; nicParentReachable(root, root);
      case nic_parent_step{L}:
         \forall NetInterface *root, *node;
            nicParentReachable(root, node) && node->parent != \null ==>
            nicParentReachable(root, node->parent);
   }

   predicate nicParentChain{L}(NetInterface *root, NetInterface *pool,
      integer count) =
      \forall NetInterface *node; nicParentReachable(root, node) ==>
         (\exists integer k; 0 <= k < count && node == pool + k);

   // Allocation-dependent pointer checks are kept outside the structural
   // predicate. Pool validity and initialization are required separately.
   predicate nicParentPointersSafe{L}(NetInterface *root) =
      \forall NetInterface *node; nicParentReachable(root, node) ==>
         ((node->parent == \null || \object_pointer(node->parent)) &&
          (node->nicDriver == \null || \object_pointer(node->nicDriver)));
#endif
*/


/*@
#if (ETH_VLAN_SUPPORT == ENABLED)
   predicate nicLogicalZero{L}(NetInterface *node) =
      \forall integer k; 0<=k<6 ==> node->macAddr.b[k]==0;
#endif

   // Exact number of parent steps taken while addresses remain unspecified.
   // This relation permits cycles and does not assume storage validity.
   inductive nicLogicalReached{L}(NetInterface *root, NetInterface *node, integer steps) {
      case nic_logical_self{L}:
         \forall NetInterface *root; nicLogicalReached(root,root,0);
#if (ETH_VLAN_SUPPORT == ENABLED)
      case nic_logical_step{L}:
         \forall NetInterface *root,*node; \forall integer steps;
            steps>=0 && nicLogicalReached(root,node,steps) &&
            nicLogicalZero(node) && node->parent!=\null ==>
            nicLogicalReached(root,node->parent,steps+1);
#endif
   }
*/

//TCP/IP stack related functions
void netGetDefaultSettings(NetSettings *settings);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t netInit(NetContext *context, const NetSettings *settings);

#if defined(_OS_PORT_NONE_H)
/*@
   requires \valid_read(context);
   terminates \true;
   exits \false;
   assigns \nothing;
*/
#endif
void netLock(NetContext *context);
#if defined(_OS_PORT_NONE_H)
/*@
   requires \valid_read(context);
   terminates \true;
   exits \false;
   assigns \nothing;
*/
#endif
void netUnlock(NetContext *context);

/*@
#if defined(_OS_PORT_NONE_H) && (NET_RTOS_SUPPORT == DISABLED)
 requires context!=\null ==> \valid_read(&context->running);
 requires context!=\null ==> \initialized(&context->running);
 requires (context!=\null && context->running==0) ==> \valid(&context->running);
 requires (context!=\null && context->running==0) ==> \valid(&context->stop);
 requires (context!=\null && context->running==0) ==> \valid(&context->taskId);
 requires (context!=\null && context->running==0) ==> \object_pointer(&context->taskParams);
 terminates \true;
 exits \false;
 assigns \result \from indirect:context,indirect:context[0 .. (context!=\null?0:-1)].running;
 assigns context[0 .. ((context!=\null && context->running==0)?0:-1)].running,context[0 .. ((context!=\null && context->running==0)?0:-1)].stop,context[0 .. ((context!=\null && context->running==0)?0:-1)].taskId \from indirect:context,indirect:context[0 .. (context!=\null?0:-1)].running;
 ensures context==\null ==> \result==ERROR_INVALID_PARAMETER;
 ensures context!=\null && \old(context->running)!=0 ==> \result==ERROR_ALREADY_RUNNING;
 ensures (context!=\null && \old(context->running)==0) ==> \result==NO_ERROR;
 ensures (context!=\null && \old(context->running)==0) ==> context->running==TRUE;
 ensures (context!=\null && \old(context->running)==0) ==> \initialized(&context->running);
 ensures (context!=\null && \old(context->running)==0) ==> context->stop==FALSE;
 ensures (context!=\null && \old(context->running)==0) ==> \initialized(&context->stop);
 ensures (context!=\null && \old(context->running)==0) ==> context->taskId==1;
 ensures (context!=\null && \old(context->running)==0) ==> \initialized(&context->taskId);
#else
 terminates \false;
 exits \true;
 //Other task backends remain unproved.
#endif
*/
error_t netStart(NetContext *context);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t netSeedRand(NetContext *context, const uint8_t *seed, size_t length);
/*@
#if defined(_OS_PORT_NONE_H)
   requires \valid(context);
   requires \initialized(&context->running);
   requires \initialized(context->randState.s + (0 .. 35));
   requires \initialized(&context->entropy);
   terminates \true;
   exits \false;
   assigns context->randState.s[0 .. 35] \from context->randState.s[0 .. 35],indirect:context;
   assigns \result \from context->randState.s[0 .. 35],context->entropy,indirect:context;
   ensures \initialized(context->randState.s + (0 .. 35));
#else
   terminates \false;
   exits \true;
#endif
*/
uint32_t netGetRand(NetContext *context);
/*@
#if defined(_OS_PORT_NONE_H)
   requires \valid(context);
   requires \initialized(&context->running);
   requires max > min ==> \initialized(context->randState.s + (0 .. 35));
   requires max > min ==> \initialized(&context->entropy);
   terminates \true;
   exits \false;
   behavior fallback:
      assumes max <= min;
      assigns \result \from min,indirect:min,indirect:max;
      ensures \result == min;
   behavior generated:
      assumes max > min;
      assigns context->randState.s[0 .. 35] \from context->randState.s[0 .. 35],indirect:context,indirect:min,indirect:max;
      assigns \result \from context->randState.s[0 .. 35],context->entropy,min,max,indirect:context,indirect:min,indirect:max;
      ensures min <= \result <= max;
      ensures \initialized(context->randState.s + (0 .. 35));
   complete behaviors;
   disjoint behaviors;
#else
   terminates \false;
   exits \true;
#endif
*/
uint32_t netGetRandRange(NetContext *context, uint32_t min, uint32_t max);
/*@
#if defined(_OS_PORT_NONE_H)
   requires \valid_read(context);
   requires \initialized(&context->running);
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
#else
   terminates \false;
   exits \true;
#endif
*/
void netGetRandData(NetContext *context, uint8_t *data, size_t length);

NetContext *netGetDefaultContext(void);
NetInterface *netGetDefaultInterface(NetContext *context);

#if defined(_OS_PORT_NONE_H) && (ETH_SUPPORT == ENABLED)
/*@
   requires interface != \null && macAddr != \null ==> \valid_read(&interface->netContext);
   requires interface != \null && macAddr != \null ==> \initialized(&interface->netContext);
   requires interface != \null && macAddr != \null ==> \valid_read(interface->netContext);
   requires interface != \null && macAddr != \null ==> \valid(&interface->macAddr);
   requires interface != \null && macAddr != \null ==> \valid(&interface->eui64);
   requires interface != \null && macAddr != \null ==> \valid_read(macAddr);
   requires interface != \null && macAddr != \null ==> \initialized(macAddr);
   requires interface != \null && macAddr != \null ==> \initialized(macAddr->b+(0..5));
   //Only the structure assignment requires exact self-copy or disjoint objects.
   requires interface != \null && macAddr != \null ==> (macAddr==&interface->macAddr || \separated(macAddr,&interface->macAddr));
   terminates \true;
   exits \false;
   behavior invalid:
      assumes interface==\null || macAddr==\null;
      assigns \result \from indirect:interface,indirect:macAddr;
      ensures \result==ERROR_INVALID_PARAMETER;
   behavior copy:
      assumes interface != \null && macAddr != \null;
      assigns interface->macAddr \from *macAddr,indirect:interface,indirect:macAddr,indirect:interface->netContext;
      assigns interface->eui64.b[0..7] \from macAddr->b[0..5],indirect:interface,indirect:macAddr,indirect:interface->netContext;
      assigns \result \from indirect:interface,indirect:macAddr;
      ensures \result==NO_ERROR;
      ensures \initialized(&interface->macAddr);
      ensures \initialized(interface->eui64.b+(0..7));
      ensures \forall integer k;0<=k<6 ==> interface->macAddr.b[k]==\old(macAddr->b[k]);
      ensures interface->eui64.b[0]==(\old(macAddr->b[0])^2);
      ensures interface->eui64.b[3]==255 && interface->eui64.b[4]==254;
      //When source and EUI output overlap, later reads observe earlier writes.
      ensures \separated(macAddr,&interface->eui64) ==> interface->eui64.b[1]==\old(macAddr->b[1]);
      ensures \separated(macAddr,&interface->eui64) ==> interface->eui64.b[2]==\old(macAddr->b[2]);
      ensures \separated(macAddr,&interface->eui64) ==> interface->eui64.b[5]==\old(macAddr->b[3]);
      ensures \separated(macAddr,&interface->eui64) ==> interface->eui64.b[6]==\old(macAddr->b[4]);
      ensures \separated(macAddr,&interface->eui64) ==> interface->eui64.b[7]==\old(macAddr->b[5]);
   complete behaviors;
   disjoint behaviors;
*/
#endif
error_t netSetMacAddr(NetInterface *interface, const MacAddr *macAddr);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t netGetMacAddr(NetInterface *interface, MacAddr *macAddr);

#if defined(_OS_PORT_NONE_H)
/*@
   requires interface != \null && eui64 != \null ==> \valid_read(&interface->netContext);
   requires interface != \null && eui64 != \null ==> \initialized(&interface->netContext);
   requires interface != \null && eui64 != \null ==> \valid_read(interface->netContext);
   requires interface != \null && eui64 != \null ==> \valid(&interface->eui64);
   requires interface != \null && eui64 != \null ==> \valid_read(eui64);
   requires interface != \null && eui64 != \null ==> \initialized(eui64);
   //Structure assignment permits exact self-copy or disjoint objects.
   requires interface != \null && eui64 != \null ==> (eui64 == &interface->eui64 || \separated(eui64,&interface->eui64));
   terminates \true;
   exits \false;
   behavior invalid:
      assumes interface == \null || eui64 == \null;
      assigns \result \from indirect:interface,indirect:eui64;
      ensures \result == ERROR_INVALID_PARAMETER;
   behavior copy:
      assumes interface != \null && eui64 != \null;
      assigns interface->eui64 \from *eui64,indirect:interface,indirect:eui64,indirect:interface->netContext;
      assigns \result \from indirect:interface,indirect:eui64;
      ensures \result == NO_ERROR;
      ensures \initialized(&interface->eui64);
      ensures \forall integer k;0<=k<8 ==> interface->eui64.b[k]==\old(eui64->b[k]);
   complete behaviors;
   disjoint behaviors;
*/
#endif
error_t netSetEui64(NetInterface *interface, const Eui64 *eui64);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t netGetEui64(NetInterface *interface, Eui64 *eui64);

#if defined(_OS_PORT_NONE_H)
/*@
   requires interface != \null ==> \valid(interface);
   requires interface != \null ==> \initialized(&interface->netContext);
   requires interface != \null ==> \valid(interface->netContext);
   terminates \true;
   exits \false;
   behavior invalid:
      assumes interface == \null;
      assigns \result \from indirect:interface;
      ensures \result == ERROR_INVALID_PARAMETER;
   behavior success:
      assumes interface != \null;
      assigns interface->id \from id, indirect:interface;
      assigns \result \from indirect:interface;
      ensures \result == NO_ERROR;
      ensures interface->id == id;
      ensures \initialized(&interface->id);
   complete behaviors;
   disjoint behaviors;
*/
#endif
error_t netSetInterfaceId(NetInterface *interface, uint32_t id);
#if defined(_OS_PORT_NONE_H)
/*@
   requires interface != \null && name != \null ==> valid_read_string(name);
   requires interface != \null && name != \null ==> \initialized(name + (0 .. strlen(name)));
   requires interface != \null && name != \null && strlen(name) <= NET_MAX_IF_NAME_LEN ==> \valid(interface);
   requires interface != \null && name != \null && strlen(name) <= NET_MAX_IF_NAME_LEN ==> \initialized(&interface->netContext);
   requires interface != \null && name != \null && strlen(name) <= NET_MAX_IF_NAME_LEN ==> \valid(interface->netContext);
   //strcpy requires disjoint source/destination regions on the copying path.
   requires interface != \null && name != \null && strlen(name) <= NET_MAX_IF_NAME_LEN ==> \separated(name + (0 .. strlen(name)), interface->name + (0 .. strlen(name)));
   terminates \true;
   exits \false;
   behavior invalid:
      assumes interface == \null || name == \null;
      assigns \result \from indirect:interface, indirect:name;
      ensures \result == ERROR_INVALID_PARAMETER;
   behavior too_long:
      assumes interface != \null && name != \null && strlen(name) > NET_MAX_IF_NAME_LEN;
      assigns \result \from indirect:interface, indirect:name, indirect:name[0 .. strlen(name)];
      ensures \result == ERROR_INVALID_LENGTH;
   behavior copy:
      assumes interface != \null && name != \null && strlen(name) <= NET_MAX_IF_NAME_LEN;
      assigns { interface->name[k] | integer k; interface != \null && name != \null && strlen(name) <= NET_MAX_IF_NAME_LEN && 0 <= k <= strlen(name) } \from name[0 .. strlen(name)], indirect:interface, indirect:name, indirect:interface->netContext, indirect:name[0 .. strlen(name)];
      assigns \result \from indirect:interface, indirect:name, indirect:name[0 .. strlen(name)];
      ensures \result == NO_ERROR;
      ensures \initialized(interface->name + (0 .. \old(strlen(name))));
      ensures \forall integer k; 0 <= k <= \old(strlen(name)) ==> interface->name[k] == \old(name[k]);
      ensures interface->name[\old(strlen(name))] == 0;
   complete behaviors;
   disjoint behaviors;
*/
#endif
error_t netSetInterfaceName(NetInterface *interface, const char_t *name);
#if defined(_OS_PORT_NONE_H)
/*@
   requires interface != \null && name != \null ==> valid_read_string(name);
   requires interface != \null && name != \null ==> \initialized(name + (0 .. strlen(name)));
   requires interface != \null && name != \null && strlen(name) <= NET_MAX_HOSTNAME_LEN ==> \valid(interface);
   requires interface != \null && name != \null && strlen(name) <= NET_MAX_HOSTNAME_LEN ==> \initialized(&interface->netContext);
   requires interface != \null && name != \null && strlen(name) <= NET_MAX_HOSTNAME_LEN ==> \valid(interface->netContext);
   //strcpy requires disjoint source/destination regions on the copying path.
   requires interface != \null && name != \null && strlen(name) <= NET_MAX_HOSTNAME_LEN ==> \separated(name + (0 .. strlen(name)), interface->hostname + (0 .. strlen(name)));
   terminates \true;
   exits \false;
   behavior invalid:
      assumes interface == \null || name == \null;
      assigns \result \from indirect:interface, indirect:name;
      ensures \result == ERROR_INVALID_PARAMETER;
   behavior too_long:
      assumes interface != \null && name != \null && strlen(name) > NET_MAX_HOSTNAME_LEN;
      assigns \result \from indirect:interface, indirect:name, indirect:name[0 .. strlen(name)];
      ensures \result == ERROR_INVALID_LENGTH;
   behavior copy:
      assumes interface != \null && name != \null && strlen(name) <= NET_MAX_HOSTNAME_LEN;
      assigns { interface->hostname[k] | integer k; interface != \null && name != \null && strlen(name) <= NET_MAX_HOSTNAME_LEN && 0 <= k <= strlen(name) } \from name[0 .. strlen(name)], indirect:interface, indirect:name, indirect:interface->netContext, indirect:name[0 .. strlen(name)];
      assigns \result \from indirect:interface, indirect:name, indirect:name[0 .. strlen(name)];
      ensures \result == NO_ERROR;
      ensures \initialized(interface->hostname + (0 .. \old(strlen(name))));
      ensures \forall integer k; 0 <= k <= \old(strlen(name)) ==> interface->hostname[k] == \old(name[k]);
      ensures interface->hostname[\old(strlen(name))] == 0;
   complete behaviors;
   disjoint behaviors;
*/
#endif
error_t netSetHostname(NetInterface *interface, const char_t *name);

#if defined(_OS_PORT_NONE_H)
/*@
#if (ETH_VLAN_SUPPORT == ENABLED)
   requires interface != \null && !((vlanId & VLAN_VID_MASK) == VLAN_VID_MASK) ==> \valid(interface);
   requires interface != \null && !((vlanId & VLAN_VID_MASK) == VLAN_VID_MASK) ==> \initialized(&interface->netContext);
   requires interface != \null && !((vlanId & VLAN_VID_MASK) == VLAN_VID_MASK) ==> \valid(interface->netContext);
   terminates \true;
   exits \false;
   behavior null_interface:
      assumes interface == \null;
      assigns \result \from indirect:interface, indirect:vlanId;
      ensures \result == ERROR_INVALID_PARAMETER;
   behavior rejected_value:
      assumes interface != \null && ((vlanId & VLAN_VID_MASK) == VLAN_VID_MASK);
      assigns \result \from indirect:interface, indirect:vlanId;
      ensures \result == ERROR_INVALID_PARAMETER;
   behavior success:
      assumes interface != \null && !((vlanId & VLAN_VID_MASK) == VLAN_VID_MASK);
      assigns interface->vlanId \from vlanId, indirect:interface, indirect:vlanId;
      assigns \result \from indirect:interface, indirect:vlanId;
      ensures \result == NO_ERROR;
      ensures interface->vlanId == vlanId;
      ensures \initialized(&interface->vlanId);
   complete behaviors;
   disjoint behaviors;
#else
   terminates \true;
   exits \false;
   assigns \result \from \nothing;
   ensures \result == ERROR_NOT_IMPLEMENTED;
#endif
*/
#endif
error_t netSetVlanId(NetInterface *interface, uint16_t vlanId);
#if defined(_OS_PORT_NONE_H)
/*@
#if (ETH_VMAN_SUPPORT == ENABLED)
   requires interface != \null && !((vmanId & VLAN_VID_MASK) == VLAN_VID_MASK) ==> \valid(interface);
   requires interface != \null && !((vmanId & VLAN_VID_MASK) == VLAN_VID_MASK) ==> \initialized(&interface->netContext);
   requires interface != \null && !((vmanId & VLAN_VID_MASK) == VLAN_VID_MASK) ==> \valid(interface->netContext);
   terminates \true;
   exits \false;
   behavior null_interface:
      assumes interface == \null;
      assigns \result \from indirect:interface, indirect:vmanId;
      ensures \result == ERROR_INVALID_PARAMETER;
   behavior rejected_value:
      assumes interface != \null && ((vmanId & VLAN_VID_MASK) == VLAN_VID_MASK);
      assigns \result \from indirect:interface, indirect:vmanId;
      ensures \result == ERROR_INVALID_PARAMETER;
   behavior success:
      assumes interface != \null && !((vmanId & VLAN_VID_MASK) == VLAN_VID_MASK);
      assigns interface->vmanId \from vmanId, indirect:interface, indirect:vmanId;
      assigns \result \from indirect:interface, indirect:vmanId;
      ensures \result == NO_ERROR;
      ensures interface->vmanId == vmanId;
      ensures \initialized(&interface->vmanId);
   complete behaviors;
   disjoint behaviors;
#else
   terminates \true;
   exits \false;
   assigns \result \from \nothing;
   ensures \result == ERROR_NOT_IMPLEMENTED;
#endif
*/
#endif
error_t netSetVmanId(NetInterface *interface, uint16_t vmanId);

#if defined(_OS_PORT_NONE_H)
/*@
#if (ETH_VIRTUAL_IF_SUPPORT == ENABLED || ETH_VLAN_SUPPORT == ENABLED || ETH_PORT_TAGGING_SUPPORT == ENABLED)
   requires interface != \null ==> \valid(interface);
   requires interface != \null ==> \initialized(&interface->netContext);
   requires interface != \null ==> \valid(interface->netContext);
   terminates \true;
   exits \false;
   behavior null_interface:
      assumes interface == \null;
      assigns \result \from indirect:interface;
      ensures \result == ERROR_INVALID_PARAMETER;
   behavior success:
      assumes interface != \null;
      assigns interface->parent \from physicalInterface, indirect:interface;
      assigns \result \from indirect:interface;
      ensures \result == NO_ERROR;
      ensures interface->parent == physicalInterface;
      ensures \initialized(&interface->parent);
   complete behaviors;
   disjoint behaviors;
#else
   terminates \true;
   exits \false;
   assigns \result \from \nothing;
   ensures \result == ERROR_NOT_IMPLEMENTED;
#endif
*/
#endif
error_t netSetParentInterface(NetInterface *interface,
   NetInterface *physicalInterface);

#if defined(_OS_PORT_NONE_H)
/*@
   requires interface != \null && driver != \null ==> \valid(interface);
   requires interface != \null && driver != \null ==> \initialized(&interface->netContext);
   requires interface != \null && driver != \null ==> \valid(interface->netContext);
   terminates \true;
   exits \false;
   behavior invalid:
      assumes interface == \null || driver == \null;
      assigns \result \from indirect:interface, indirect:driver;
      ensures \result == ERROR_INVALID_PARAMETER;
   behavior success:
      assumes interface != \null && driver != \null;
      assigns interface->nicDriver \from driver, indirect:interface, indirect:driver;
      assigns \result \from indirect:interface, indirect:driver;
      ensures \result == NO_ERROR;
      ensures interface->nicDriver == driver;
      ensures \initialized(&interface->nicDriver);
   complete behaviors;
   disjoint behaviors;
*/
#endif
error_t netSetDriver(NetInterface *interface, const NicDriver *driver);

#if defined(_OS_PORT_NONE_H)
/*@
#if (ETH_SUPPORT == ENABLED)
   requires interface != \null && driver != \null ==> \valid(interface);
   requires interface != \null && driver != \null ==> \initialized(&interface->netContext);
   requires interface != \null && driver != \null ==> \valid(interface->netContext);
   terminates \true;
   exits \false;
   behavior invalid:
      assumes interface == \null || driver == \null;
      assigns \result \from indirect:interface, indirect:driver;
      ensures \result == ERROR_INVALID_PARAMETER;
   behavior success:
      assumes interface != \null && driver != \null;
      assigns interface->phyDriver \from driver, indirect:interface, indirect:driver;
      assigns \result \from indirect:interface, indirect:driver;
      ensures \result == NO_ERROR;
      ensures interface->phyDriver == driver;
      ensures \initialized(&interface->phyDriver);
   complete behaviors;
   disjoint behaviors;
#else
   terminates \true;
   exits \false;
   assigns \result \from \nothing;
   ensures \result == ERROR_NOT_IMPLEMENTED;
#endif
*/
#endif
error_t netSetPhyDriver(NetInterface *interface, const PhyDriver *driver);
#if defined(_OS_PORT_NONE_H)
/*@
#if (ETH_SUPPORT == ENABLED)
   requires interface != \null && !(phyAddr >= 32) ==> \valid(interface);
   requires interface != \null && !(phyAddr >= 32) ==> \initialized(&interface->netContext);
   requires interface != \null && !(phyAddr >= 32) ==> \valid(interface->netContext);
   terminates \true;
   exits \false;
   behavior null_interface:
      assumes interface == \null;
      assigns \result \from indirect:interface, indirect:phyAddr;
      ensures \result == ERROR_INVALID_PARAMETER;
   behavior rejected_value:
      assumes interface != \null && (phyAddr >= 32);
      assigns \result \from indirect:interface, indirect:phyAddr;
      ensures \result == ERROR_OUT_OF_RANGE;
   behavior success:
      assumes interface != \null && !(phyAddr >= 32);
      assigns interface->phyAddr \from phyAddr, indirect:interface, indirect:phyAddr;
      assigns \result \from indirect:interface, indirect:phyAddr;
      ensures \result == NO_ERROR;
      ensures interface->phyAddr == phyAddr;
      ensures \initialized(&interface->phyAddr);
   complete behaviors;
   disjoint behaviors;
#else
   terminates \true;
   exits \false;
   assigns \result \from \nothing;
   ensures \result == ERROR_NOT_IMPLEMENTED;
#endif
*/
#endif
error_t netSetPhyAddr(NetInterface *interface, uint8_t phyAddr);

#if defined(_OS_PORT_NONE_H)
/*@
#if (ETH_SUPPORT == ENABLED)
   requires interface != \null && driver != \null ==> \valid(interface);
   requires interface != \null && driver != \null ==> \initialized(&interface->netContext);
   requires interface != \null && driver != \null ==> \valid(interface->netContext);
   terminates \true;
   exits \false;
   behavior invalid:
      assumes interface == \null || driver == \null;
      assigns \result \from indirect:interface, indirect:driver;
      ensures \result == ERROR_INVALID_PARAMETER;
   behavior success:
      assumes interface != \null && driver != \null;
      assigns interface->switchDriver \from driver, indirect:interface, indirect:driver;
      assigns \result \from indirect:interface, indirect:driver;
      ensures \result == NO_ERROR;
      ensures interface->switchDriver == driver;
      ensures \initialized(&interface->switchDriver);
   complete behaviors;
   disjoint behaviors;
#else
   terminates \true;
   exits \false;
   assigns \result \from \nothing;
   ensures \result == ERROR_NOT_IMPLEMENTED;
#endif
*/
#endif
error_t netSetSwitchDriver(NetInterface *interface, const SwitchDriver *driver);
#if defined(_OS_PORT_NONE_H)
/*@
#if (ETH_PORT_TAGGING_SUPPORT == ENABLED)
   requires interface != \null ==> \valid(interface);
   requires interface != \null ==> \initialized(&interface->netContext);
   requires interface != \null ==> \valid(interface->netContext);
   terminates \true;
   exits \false;
   behavior null_interface:
      assumes interface == \null;
      assigns \result \from indirect:interface;
      ensures \result == ERROR_INVALID_PARAMETER;
   behavior success:
      assumes interface != \null;
      assigns interface->port \from port, indirect:interface;
      assigns \result \from indirect:interface;
      ensures \result == NO_ERROR;
      ensures interface->port == port;
      ensures \initialized(&interface->port);
   complete behaviors;
   disjoint behaviors;
#else
   terminates \true;
   exits \false;
   assigns \result \from \nothing;
   ensures \result == ERROR_NOT_IMPLEMENTED;
#endif
*/
#endif
error_t netSetSwitchPort(NetInterface *interface, uint8_t port);

#if defined(_OS_PORT_NONE_H)
/*@
#if (ETH_SUPPORT == ENABLED)
   requires interface != \null && driver != \null ==> \valid(interface);
   requires interface != \null && driver != \null ==> \initialized(&interface->netContext);
   requires interface != \null && driver != \null ==> \valid(interface->netContext);
   terminates \true;
   exits \false;
   behavior invalid:
      assumes interface == \null || driver == \null;
      assigns \result \from indirect:interface, indirect:driver;
      ensures \result == ERROR_INVALID_PARAMETER;
   behavior success:
      assumes interface != \null && driver != \null;
      assigns interface->smiDriver \from driver, indirect:interface, indirect:driver;
      assigns \result \from indirect:interface, indirect:driver;
      ensures \result == NO_ERROR;
      ensures interface->smiDriver == driver;
      ensures \initialized(&interface->smiDriver);
   complete behaviors;
   disjoint behaviors;
#else
   terminates \true;
   exits \false;
   assigns \result \from \nothing;
   ensures \result == ERROR_NOT_IMPLEMENTED;
#endif
*/
#endif
error_t netSetSmiDriver(NetInterface *interface, const SmiDriver *driver);
#if defined(_OS_PORT_NONE_H)
/*@
   requires interface != \null && driver != \null ==> \valid(interface);
   requires interface != \null && driver != \null ==> \initialized(&interface->netContext);
   requires interface != \null && driver != \null ==> \valid(interface->netContext);
   terminates \true;
   exits \false;
   behavior invalid:
      assumes interface == \null || driver == \null;
      assigns \result \from indirect:interface, indirect:driver;
      ensures \result == ERROR_INVALID_PARAMETER;
   behavior success:
      assumes interface != \null && driver != \null;
      assigns interface->spiDriver \from driver, indirect:interface, indirect:driver;
      assigns \result \from indirect:interface, indirect:driver;
      ensures \result == NO_ERROR;
      ensures interface->spiDriver == driver;
      ensures \initialized(&interface->spiDriver);
   complete behaviors;
   disjoint behaviors;
*/
#endif
error_t netSetSpiDriver(NetInterface *interface, const SpiDriver *driver);
#if defined(_OS_PORT_NONE_H)
/*@
   requires interface != \null && driver != \null ==> \valid(interface);
   requires interface != \null && driver != \null ==> \initialized(&interface->netContext);
   requires interface != \null && driver != \null ==> \valid(interface->netContext);
   terminates \true;
   exits \false;
   behavior invalid:
      assumes interface == \null || driver == \null;
      assigns \result \from indirect:interface, indirect:driver;
      ensures \result == ERROR_INVALID_PARAMETER;
   behavior success:
      assumes interface != \null && driver != \null;
      assigns interface->uartDriver \from driver, indirect:interface, indirect:driver;
      assigns \result \from indirect:interface, indirect:driver;
      ensures \result == NO_ERROR;
      ensures interface->uartDriver == driver;
      ensures \initialized(&interface->uartDriver);
   complete behaviors;
   disjoint behaviors;
*/
#endif
error_t netSetUartDriver(NetInterface *interface, const UartDriver *driver);
#if defined(_OS_PORT_NONE_H)
/*@
   requires interface != \null && driver != \null ==> \valid(interface);
   requires interface != \null && driver != \null ==> \initialized(&interface->netContext);
   requires interface != \null && driver != \null ==> \valid(interface->netContext);
   terminates \true;
   exits \false;
   behavior invalid:
      assumes interface == \null || driver == \null;
      assigns \result \from indirect:interface, indirect:driver;
      ensures \result == ERROR_INVALID_PARAMETER;
   behavior success:
      assumes interface != \null && driver != \null;
      assigns interface->extIntDriver \from driver, indirect:interface, indirect:driver;
      assigns \result \from indirect:interface, indirect:driver;
      ensures \result == NO_ERROR;
      ensures interface->extIntDriver == driver;
      ensures \initialized(&interface->extIntDriver);
   complete behaviors;
   disjoint behaviors;
*/
#endif
error_t netSetExtIntDriver(NetInterface *interface, const ExtIntDriver *driver);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t netSetLinkState(NetInterface *interface, bool_t linkState);
#if defined(_OS_PORT_NONE_H)
/*@
   requires interface == \null || \valid_read(interface);
   requires interface != \null ==> \initialized(&interface->netContext);
   requires interface != \null ==> \valid(interface->netContext);
   requires interface != \null ==> \initialized(&interface->linkState);
   terminates \true;
   exits \false;
   behavior null_interface:
      assumes interface == \null;
      assigns \result \from indirect:interface;
      ensures \result == FALSE;
   behavior success:
      assumes interface != \null;
      assigns \result \from interface->linkState, indirect:interface;
      ensures \result == \old(interface->linkState);
   complete behaviors;
   disjoint behaviors;
*/
#endif
bool_t netGetLinkState(NetInterface *interface);

#if defined(_OS_PORT_NONE_H)
/*@
   requires interface == \null || \valid_read(interface);
   requires interface != \null ==> \initialized(&interface->netContext);
   requires interface != \null ==> \valid(interface->netContext);
   requires interface != \null ==> \initialized(&interface->linkSpeed);
   terminates \true;
   exits \false;
   behavior null_interface:
      assumes interface == \null;
      assigns \result \from indirect:interface;
      ensures \result == NIC_LINK_SPEED_UNKNOWN;
   behavior success:
      assumes interface != \null;
      assigns \result \from interface->linkSpeed, indirect:interface;
      ensures \result == \old(interface->linkSpeed);
   complete behaviors;
   disjoint behaviors;
*/
#endif
uint_t netGetLinkSpeed(NetInterface *interface);
#if defined(_OS_PORT_NONE_H)
/*@
   requires interface == \null || \valid_read(interface);
   requires interface != \null ==> \initialized(&interface->netContext);
   requires interface != \null ==> \valid(interface->netContext);
   requires interface != \null ==> \initialized(&interface->duplexMode);
   terminates \true;
   exits \false;
   behavior null_interface:
      assumes interface == \null;
      assigns \result \from indirect:interface;
      ensures \result == NIC_UNKNOWN_DUPLEX_MODE;
   behavior success:
      assumes interface != \null;
      assigns \result \from interface->duplexMode, indirect:interface;
      ensures \result == \old(interface->duplexMode);
   complete behaviors;
   disjoint behaviors;
*/
#endif
NicDuplexMode netGetDuplexMode(NetInterface *interface);

#if defined(_OS_PORT_NONE_H)
/*@
#if (ETH_SUPPORT == ENABLED)
   requires interface != \null ==> \valid(interface);
   requires interface != \null ==> \initialized(&interface->netContext);
   requires interface != \null ==> \valid(interface->netContext);
   terminates \true;
   exits \false;
   behavior null_interface:
      assumes interface == \null;
      assigns \result \from indirect:interface;
      ensures \result == ERROR_INVALID_PARAMETER;
   behavior success:
      assumes interface != \null;
      assigns interface->promiscuous \from enable, indirect:interface;
      assigns \result \from indirect:interface;
      ensures \result == NO_ERROR;
      ensures interface->promiscuous == enable;
      ensures \initialized(&interface->promiscuous);
   complete behaviors;
   disjoint behaviors;
#else
   terminates \true;
   exits \false;
   assigns \result \from indirect:interface;
   ensures \result == (interface == \null ? ERROR_INVALID_PARAMETER : NO_ERROR);
#endif
*/
#endif
error_t netEnablePromiscuousMode(NetInterface *interface, bool_t enable);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t netConfigInterface(NetInterface *interface);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t netStartInterface(NetInterface *interface);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t netStopInterface(NetInterface *interface);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void netTask(NetContext *context);

//C++ guard
#ifdef __cplusplus
}
#endif

#endif
