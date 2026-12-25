/**
 * @file net_misc.h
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

#ifndef _NET_MISC_H
#define _NET_MISC_H

//Forward declaration of NetTxAncillary structure
struct _NetTxAncillary;
#define NetTxAncillary struct _NetTxAncillary

//Forward declaration of NetRxAncillary structure
struct _NetRxAncillary;
#define NetRxAncillary struct _NetRxAncillary

//Dependencies
#include "core/net.h"
#include "core/ethernet.h"
#include "core/ip.h"

//Get a given bit of the PRNG internal state
#define NET_RAND_GET_BIT(s, n) ((s[(n - 1) / 8] >> ((n - 1) % 8)) & 1)

//Set a given bit of the PRNG internal state
#define NET_RAND_STATE_SET_BIT(s, n, v) s[(n - 1) / 8] = \
   (s[(n - 1) / 8] & ~(1 << ((n - 1) % 8))) | (v) << ((n - 1) % 8)

//C++ guard
#ifdef __cplusplus
extern "C" {
#endif


/**
 * @brief Link change callback
 **/

typedef void (*NetLinkChangeCallback)(NetInterface *interface,
   bool_t linkState, void *param);


/**
 * @brief Link change callback entry
 **/

typedef struct
{
   NetInterface *interface;
   NetLinkChangeCallback callback;
   void *param;
} NetLinkChangeCallbackEntry;


/**
 * @brief Timer callback
 **/

typedef void (*NetTimerCallback)(void *param);


/**
 * @brief Timer callback entry
 **/

typedef struct
{
   systime_t timerValue;
   systime_t timerPeriod;
   NetTimerCallback callback;
   void *param;
} NetTimerCallbackEntry;


/**
 * @brief Timestamp
 **/

typedef struct
{
   uint32_t s;
   uint32_t ns;
} NetTimestamp;


/**
 * @brief Additional options passed to the stack (TX path)
 **/

struct _NetTxAncillary
{
#if (UDP_SUPPORT == ENABLED)
   bool_t noChecksum;   ///<Disable UDP checksum generation
#endif
   uint8_t ttl;         ///<Time-to-live value
   uint8_t tos;         ///<Type-of-service value
   bool_t dontFrag;     ///<Do not fragment the IP packet
   bool_t dontRoute;    ///<Do not send the packet via a router
   bool_t routerAlert;  ///<Add an IP Router Alert option
#if (ETH_SUPPORT == ENABLED)
   MacAddr srcMacAddr;  ///<Source MAC address
   MacAddr destMacAddr; ///<Destination MAC address
#endif
#if (ETH_VLAN_SUPPORT == ENABLED)
   int8_t vlanPcp;      ///<VLAN priority (802.1Q)
   int8_t vlanDei;      ///<Drop eligible indicator
#endif
#if (ETH_VMAN_SUPPORT == ENABLED)
   int8_t vmanPcp;      ///<VMAN priority (802.1ad)
   int8_t vmanDei;      ///<Drop eligible indicator
#endif
#if (ETH_PORT_TAGGING_SUPPORT == ENABLED)
   uint8_t port;        ///<Egress port identifier
   uint32_t ports;      ///<Egress port map
   bool_t override;     ///<Override port state
#endif
#if (ETH_TIMESTAMP_SUPPORT == ENABLED)
   int32_t timestampId; ///<Unique identifier for hardware time stamping
#endif
};


/**
 * @brief Additional options passed to the stack (RX path)
 **/

struct _NetRxAncillary
{
   uint8_t ttl;              ///<Time-to-live value
   uint8_t tos;              ///<Type-of-service value
#if (ETH_SUPPORT == ENABLED)
   MacAddr srcMacAddr;       ///<Source MAC address
   MacAddr destMacAddr;      ///<Destination MAC address
   uint16_t ethType;         ///<Ethernet type field
#endif
#if (ETH_PORT_TAGGING_SUPPORT == ENABLED)
   uint8_t port;             ///<Ingress port identifier
#endif
#if (ETH_TIMESTAMP_SUPPORT == ENABLED)
   NetTimestamp timestamp;   ///<Captured time stamp
#endif
   bool_t reassembled;       ///<Reassembled IP packet
   bool_t routerAlert;       ///<IP Router Alert option present
   bool_t ignoreTcpChecksum; ///<Disable TCP checksum verification
   bool_t ignoreUdpChecksum; ///<Disable UDP checksum verification
};


/**
 * @brief Timer
 **/

typedef struct
{
   bool_t running;
   systime_t startTime;
   systime_t interval;
} NetTimer;


/**
 * @brief Pseudo-random number generator state
 **/

typedef struct
{
   uint16_t counter;
   uint8_t s[36];
} NetRandState;


//Global constants
extern const NetTxAncillary NET_DEFAULT_TX_ANCILLARY;
extern const NetRxAncillary NET_DEFAULT_RX_ANCILLARY;

//TCP/IP stack related functions
/* Detailed contract: core/net_misc.c. Imported after complete structure
 * definitions by --contract-interfaces. */
error_t netAttachLinkChangeCallback(NetContext *context,
   NetInterface *interface, NetLinkChangeCallback callback, void *param);

/* Detailed contract: core/net_misc.c. Imported after complete structure
 * definitions by --contract-interfaces. */
error_t netDetachLinkChangeCallback(NetContext *context,
   NetInterface *interface, NetLinkChangeCallback callback, void *param);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void netProcessLinkChange(NetInterface *interface);

/* Detailed contract: core/net_misc.c. Imported after complete structure
 * definitions by --contract-interfaces. */
error_t netAttachTimerCallback(NetContext *context, systime_t period,
   NetTimerCallback callback, void *param);

/* Detailed contract: core/net_misc.c. Imported after complete structure
 * definitions by --contract-interfaces. */
error_t netDetachTimerCallback(NetContext *context, NetTimerCallback callback,
  void *param);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void netTick(NetContext *context);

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
void netStartTimer(NetTimer *timer, systime_t interval);
/*@
   requires valid: \valid(timer);
   terminates \true;
   exits \false;
   assigns timer->running \from indirect: timer;
   ensures stopped: timer->running == FALSE;
   ensures \initialized(&timer->running);
*/
void netStopTimer(NetTimer *timer);
bool_t netTimerRunning(NetTimer *timer);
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
bool_t netTimerExpired(NetTimer *timer);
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
systime_t netGetRemainingTime(NetTimer *timer);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void netInitRand(NetContext *context);
/*@
   terminates \true;
   exits \false;
   // Field-level contract follows the definition after NetContext is complete.
*/
uint32_t netGenerateRand(NetContext *context);
/*@
   terminates \true;
   exits \false;
   // Field-level contract follows the definition after NetContext is complete.
*/
uint32_t netGenerateRandRange(NetContext *context, uint32_t min, uint32_t max);
/*@
   terminates \true;
   exits \false;
   // Field-level contract follows the definition after NetContext is complete.
*/
void netGenerateRandData(NetContext *context, uint8_t *data, size_t length);
/*@
   terminates \true;
   exits \false;
   // Field-level contract follows the definition after NetContext is complete.
*/
uint32_t netGenerateRandBit(NetRandState *state);

//C++ guard
#ifdef __cplusplus
}
#endif

#endif
