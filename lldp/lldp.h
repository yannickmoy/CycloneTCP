/**
 * @file lldp.h
 * @brief LLDP (Link Layer Discovery Protocol)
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

#ifndef _LLDP_H
#define _LLDP_H

//Forward declaration of LldpDataUnit structure
struct _LldpDataUnit;
#define LldpDataUnit struct _LldpDataUnit

//Forward declaration of LldpAgentContext structure
struct _LldpAgentContext;
#define LldpAgentContext struct _LldpAgentContext

//Forward declaration of LldpPortEntry structure
struct _LldpPortEntry;
#define LldpPortEntry struct _LldpPortEntry

//Dependencies
#include "core/net.h"
#include "lldp/lldp_rx_fsm.h"
#include "lldp/lldp_tx_fsm.h"
#include "lldp/lldp_tlv.h"

//LLDP agent support
#ifndef LLDP_SUPPORT
   #define LLDP_SUPPORT DISABLED
#elif (LLDP_SUPPORT != ENABLED && LLDP_SUPPORT != DISABLED)
   #error LLDP_SUPPORT parameter is not valid
#endif

//LLDP TX mode support
#ifndef LLDP_TX_MODE_SUPPORT
   #define LLDP_TX_MODE_SUPPORT ENABLED
#elif (LLDP_TX_MODE_SUPPORT != ENABLED && LLDP_TX_MODE_SUPPORT != DISABLED)
   #error LLDP_TX_MODE_SUPPORT parameter is not valid
#endif

//LLDP RX mode support
#ifndef LLDP_RX_MODE_SUPPORT
   #define LLDP_RX_MODE_SUPPORT ENABLED
#elif (LLDP_RX_MODE_SUPPORT != ENABLED && LLDP_RX_MODE_SUPPORT != DISABLED)
   #error LLDP_RX_MODE_SUPPORT parameter is not valid
#endif

//Stack size required to run the LLDP agent
#ifndef LLDP_TASK_STACK_SIZE
   #define LLDP_TASK_STACK_SIZE 500
#elif (LLDP_TASK_STACK_SIZE < 1)
   #error LLDP_TASK_STACK_SIZE parameter is not valid
#endif

//Priority at which the LLDP agent should run
#ifndef LLDP_TASK_PRIORITY
   #define LLDP_TASK_PRIORITY OS_TASK_PRIORITY_NORMAL
#endif

//LLDP tick interval (in milliseconds)
#ifndef LLDP_TICK_INTERVAL
   #define LLDP_TICK_INTERVAL 1000
#elif (LLDP_TICK_INTERVAL < 10)
   #error LLDP_TICK_INTERVAL parameter is not valid
#endif

//Maximum LLDP data unit size
#ifndef LLDP_MAX_LLDPDU_SIZE
   #define LLDP_MAX_LLDPDU_SIZE 500
#elif (LLDP_MAX_LLDPDU_SIZE < 100 || LLDP_MAX_LLDPDU_SIZE > 1500)
   #error LLDP_MAX_LLDPDU_SIZE parameter is not valid
#endif

//Maximum number of management addresses
#ifndef LLDP_MAX_MGMT_ADDRS
   #define LLDP_MAX_MGMT_ADDRS 10
#elif (LLDP_MAX_MGMT_ADDRS < 1 || LLDP_MAX_MGMT_ADDRS > 32)
   #error LLDP_MAX_MGMT_ADDRS parameter is not valid
#endif

//Minimum msgTxInterval value
#define LLDP_MIN_MSG_TX_INTERVAL 1
//Default msgTxInterval value
#define LLDP_DEFAULT_MSG_TX_INTERVAL 30
//Maximum msgTxInterval value
#define LLDP_MAX_MSG_TX_INTERVAL 3600

//Minimum msgTxHold value
#define LLDP_MIN_MSG_TX_HOLD 1
//Default msgTxHold value
#define LLDP_DEFAULT_MSG_TX_HOLD 4
//Maximum msgTxHold value
#define LLDP_MAX_MSG_TX_HOLD 100

//Minimum reinitDelay value
#define LLDP_MIN_REINIT_DELAY 1
//Default reinitDelay value
#define LLDP_DEFAULT_REINIT_DELAY 2
//Maximum reinitDelay value
#define LLDP_MAX_REINIT_DELAY 10

//Minimum txDelay value
#define LLDP_MIN_TX_DELAY 1
//Default txDelay value
#define LLDP_DEFAULT_TX_DELAY 2
//Maximum txDelay value
#define LLDP_MAX_TX_DELAY 900

//Minimum notification interval
#define LLDP_MIN_NOTIFICATION_INTERVAL 5
//Default notification interval
#define LLDP_DEFAULT_NOTIFICATION_INTERVAL 5
//Maximum notification interval
#define LLDP_MAX_NOTIFICATION_INTERVAL 3600

//Management address filter
#define LLDP_MGMT_ADDR_FILTER_0   0x00000001
#define LLDP_MGMT_ADDR_FILTER_1   0x00000002
#define LLDP_MGMT_ADDR_FILTER_2   0x00000004
#define LLDP_MGMT_ADDR_FILTER_3   0x00000008
#define LLDP_MGMT_ADDR_FILTER_4   0x00000010
#define LLDP_MGMT_ADDR_FILTER_5   0x00000020
#define LLDP_MGMT_ADDR_FILTER_6   0x00000040
#define LLDP_MGMT_ADDR_FILTER_7   0x00000080
#define LLDP_MGMT_ADDR_FILTER_8   0x00000100
#define LLDP_MGMT_ADDR_FILTER_9   0x00000200
#define LLDP_MGMT_ADDR_FILTER_10  0x00000400
#define LLDP_MGMT_ADDR_FILTER_11  0x00000800
#define LLDP_MGMT_ADDR_FILTER_12  0x00001000
#define LLDP_MGMT_ADDR_FILTER_13  0x00002000
#define LLDP_MGMT_ADDR_FILTER_14  0x00004000
#define LLDP_MGMT_ADDR_FILTER_15  0x00008000
#define LLDP_MGMT_ADDR_FILTER_16  0x00010000
#define LLDP_MGMT_ADDR_FILTER_17  0x00020000
#define LLDP_MGMT_ADDR_FILTER_18  0x00040000
#define LLDP_MGMT_ADDR_FILTER_19  0x00080000
#define LLDP_MGMT_ADDR_FILTER_20  0x00100000
#define LLDP_MGMT_ADDR_FILTER_21  0x00200000
#define LLDP_MGMT_ADDR_FILTER_22  0x00400000
#define LLDP_MGMT_ADDR_FILTER_23  0x00800000
#define LLDP_MGMT_ADDR_FILTER_24  0x01000000
#define LLDP_MGMT_ADDR_FILTER_25  0x02000000
#define LLDP_MGMT_ADDR_FILTER_26  0x04000000
#define LLDP_MGMT_ADDR_FILTER_27  0x08000000
#define LLDP_MGMT_ADDR_FILTER_28  0x10000000
#define LLDP_MGMT_ADDR_FILTER_29  0x20000000
#define LLDP_MGMT_ADDR_FILTER_30  0x40000000
#define LLDP_MGMT_ADDR_FILTER_31  0x80000000
#define LLDP_MGMT_ADDR_FILTER_ALL 0xFFFFFFFF

//C++ guard
#ifdef __cplusplus
extern "C" {
#endif


/**
 * @brief Administrative status
 **/

typedef enum
{
   LLDP_ADMIN_STATUS_DISABLED        = 0, ///<The local LLDP agent can neither transmit or receive LLDP frames
   LLDP_ADMIN_STATUS_ENABLED_TX_ONLY = 1, ///<The local LLDP agent can only transmit LLDP frames
   LLDP_ADMIN_STATUS_ENABLED_RX_ONLY = 2, ///<The local LLDP agent can only receive LLDP frames
   LLDP_ADMIN_STATUS_ENABLED_TX_RX   = 3, ////The local LLDP agent can both transmit and receive LLDP frames
} LldpAdminStatus;


/**
 * @brief Basic TLV filter
 **/

typedef enum
{
   LLDP_BASIC_TLV_FILTER_PORT_DESC = 0x01, ///<Port Description TLV
   LLDP_BASIC_TLV_FILTER_SYS_NAME  = 0x02, ///<System Name TLV
   LLDP_BASIC_TLV_FILTER_SYS_DESC  = 0x04, ///<System Description TLV
   LLDP_BASIC_TLV_FILTER_SYS_CAP   = 0x08, ///<System Capabilities TLV
   LLDP_BASIC_TLV_FILTER_ALL       = 0x0F  ///<All Basic TLVs
} LldpBasicTlvFilter;


/**
 * @brief LLDP frame transmission callback function
 **/

typedef void (*LldpSendCallback)(LldpPortEntry *port, LldpDataUnit *lldpdu);


/**
 * @brief LLDP frame reception callback function
 **/

typedef void (*LldpReceiveCallback)(LldpPortEntry *port, LldpDataUnit *lldpdu);


/**
 * @brief Tick callback function
 **/

typedef void (*LldpTickCallback)(LldpAgentContext *context);


/**
 * @brief LLDP data unit
 **/

struct _LldpDataUnit
{
   uint8_t data[LLDP_MAX_LLDPDU_SIZE];
   size_t length;
   size_t pos;
};


/**
 * @brief MSAP identifier
 **/

typedef struct
{
   const uint8_t *chassisId; ///<Chassis identifier
   size_t chassisIdLen;      ///<Length of the chassis identifier, in bytes
   const uint8_t *portId;    ///<Port identifier
   size_t portIdLen;         ///<Length of the port identifier, in bytes
} LldpMsapId;


/**
 * @brief LLDP neighbor entry
 **/

typedef struct
{
   uint32_t index;      ///<Arbitrary local integer value used to identify the entry
   uint32_t timeMark;   ///<Timestamp used to implement time-filtered rows
   uint_t portIndex;    ///<Port on which the LLDPDU was received
   uint_t rxInfoTTL;    ///<Time remaining until the information is no longer valid
   LldpDataUnit rxInfo; ///<Remote system information
} LldpNeighborEntry;


/**
 * @brief LLDP port entry
 **/

struct _LldpPortEntry
{
   LldpAgentContext *context;           ///<LLDP agent context

   uint8_t portIndex;                   ///<Port index
   LldpAdminStatus adminStatus;         ///<Indicates whether the local LLDP agent is enabled
   bool_t portEnabled;                  ///<Operational state of the MAC service supporting the port

#if (LLDP_TX_MODE_SUPPORT == ENABLED)
   MacAddr macAddr;                     ///<MAC address of the port
   LldpDataUnit txInfo;                 ///<Local system information
   uint8_t basicTlvFilter;              ///<Bit-map indicating the basic TLVs enabled for transmission
   uint32_t mgmtAddrFilter;             ///<Bit-map indicating the management addresses enabled for transmission
   LldpTxState txState;                 ///<LLDP transmit state
   uint_t txShutdownWhile;              ///<Number of seconds remaining until LLDP re-initialization can occur
   uint_t txDelayWhile;                 ///<Minimum delay between transmission of successive LLDP frames
   uint_t txTTR;                        ///<Transmit time to refresh timer
   bool_t somethingChangedLocal;        ///<Status/value of one or more objects in the LLDP local system MIB has changed
   uint_t txTTL;                        ///<Time remaining before information in the outgoing LLDPDU will no longer be valid
   uint32_t statsFramesOutTotal;        ///<Count of all LLDP frames transmitted
   uint32_t lldpduLengthErrors;         ///<The number of LLDPDU length errors recorded for the port
#endif

#if (LLDP_RX_MODE_SUPPORT == ENABLED)
   LldpRxState rxState;                 ///<LLDP receive state
   bool_t notificationEnable;           ///<Enable or disable notifications
   bool_t rcvFrame;                     ///<An LLDP frame has been recognized by the LLDP LSAP function
   uint_t rxInfoAge;                    ///<The rxInfoTTL timing counter has expired
   uint32_t statsFramesDiscardedTotal;  ///<Count of all LLDPDUs received and then discarded
   uint32_t statsFramesInErrorsTotal;   ///<Count of all LLDPDUs received with one or more detectable errors
   uint32_t statsFramesInTotal;         ///<Count of all LLDP frames received
   uint32_t statsTLVsDiscardedTotal;    ///<Count of all TLVs received and then discarded for any reason
   uint32_t statsTLVsUnrecognizedTotal; ///<Count of all TLVs received on the port that are not recognized
   uint32_t statsAgeoutsTotal;          ///<Count of the times that a neighbor's information has been aged out
#endif
};


/**
 * @brief LLDP agent settings
 **/

typedef struct
{
   OsTaskParameters task;               ///<Task parameters
   NetInterface *interface;             ///<Underlying network interface
   uint_t numPorts;                     ///<Number of ports
   LldpPortEntry *ports;                ///<Port table
   uint_t numNeighbors;                 ///<Maximum number of entries in the neighbor table
   LldpNeighborEntry *neighbors;        ///<Neighbor table
   LldpSendCallback sendCallback;       ///<LLDP frame transmission callback function
   LldpReceiveCallback receiveCallback; ///<LLDP frame reception callback function
   LldpTickCallback tickCallback;       ///<Tick callback function
} LldpAgentSettings;


/**
 * @brief LLDP agent context
 **/

struct _LldpAgentContext
{
   NetContext *netContext;                      ///<TCP/IP stack context
   NetInterface *interface;                     ///<Underlying network interface
   uint_t numPorts;                             ///<Number of ports
   LldpPortEntry *ports;                        ///<Port table
   uint_t numNeighbors;                         ///<Maximum number of entries in the neighbor table
   LldpNeighborEntry *neighbors;                ///<Neighbor table
   LldpSendCallback sendCallback;               ///<LLDP frame transmission callback function
   LldpReceiveCallback receiveCallback;         ///<LLDP frame reception callback function
   LldpTickCallback tickCallback;               ///<Tick callback function

   bool_t running;                              ///<Operational state of the LLDP agent
   bool_t stop;                                 ///<Stop request
   OsMutex mutex;                               ///<Mutex preventing simultaneous access to LLDP agent context
   OsEvent event;                               ///<Event object used to poll the underlying socket
   OsTaskParameters taskParams;                 ///<Task parameters
   OsTaskId taskId;                             ///<Task identifier
   Socket *socket;                              ///<Underlying socket
   systime_t timestamp;                         ///<Timestamp to manage timeout
   LldpDataUnit lldpdu;                         ///<Incoming/outgoing LLDP data unit

#if (LLDP_TX_MODE_SUPPORT == ENABLED)
   LldpDataUnit txInfo;                         ///<Local system information
   uint_t msgTxInterval;                        ///<Interval at which LLDP frames are transmitted
   uint_t msgTxHold;                            ///<Transmit hold multiplier
   uint_t reinitDelay;                          ///<Delay before re-initialization will be attempted
   uint_t txDelay;                              ///<Delay between successive LLDP frame transmissions
   uint32_t mgmtAddrMap;                        ///<Bit-map indicating the management addresses that are configured
#endif

#if (LLDP_RX_MODE_SUPPORT == ENABLED)
   uint32_t index;                              ///<Monotonically increasing index used to identify entries
   uint_t notificationInterval;                 ///<Notification interval
   uint_t tooManyNeighborsTimer;                ///<Too many neighbors timer
   bool_t badFrame;                             ///<Incoming failed validation and was discarded
   bool_t rxChanges;                            ///<The incoming LLDPDU has been received with different TLV values
   uint_t rxTTL;                                ///<The TTL extracted from the received LLDPDU
   bool_t somethingChangedRemote;               ///<Per-MSAP variable set after all the information has been updated
   bool_t tooManyNeighbors;                     ///<Insufficient space to store information from all neighbors
   uint32_t statsRemTablesLastChangeTime;
   uint32_t statsRemTablesInserts;
   uint32_t statsRemTablesDeletes;
   uint32_t statsRemTablesDrops;
   uint32_t statsRemTablesAgeouts;
#endif

   bool_t busy;                                 ///<Busy flag
};


//LLDP agent related functions
#if defined(_OS_PORT_NONE_H)
/*@
   requires \valid(settings);
   terminates \true;
   exits \false;
   assigns settings->task \from OS_TASK_DEFAULT_PARAMS, indirect:settings;
   assigns settings->interface, settings->numPorts, settings->ports, settings->numNeighbors, settings->neighbors, settings->sendCallback, settings->receiveCallback, settings->tickCallback \from indirect:settings;
   ensures settings->task.stackSize==LLDP_TASK_STACK_SIZE;
   ensures \initialized(&settings->task.stackSize);
   ensures settings->task.priority==LLDP_TASK_PRIORITY;
   ensures \initialized(&settings->task.priority);
   ensures settings->interface==\null;
   ensures \initialized(&settings->interface);
   ensures settings->numPorts==0;
   ensures \initialized(&settings->numPorts);
   ensures settings->ports==\null;
   ensures \initialized(&settings->ports);
   ensures settings->numNeighbors==0;
   ensures \initialized(&settings->numNeighbors);
   ensures settings->neighbors==\null;
   ensures \initialized(&settings->neighbors);
   ensures settings->sendCallback==\null;
   ensures \initialized(&settings->sendCallback);
   ensures settings->receiveCallback==\null;
   ensures \initialized(&settings->receiveCallback);
   ensures settings->tickCallback==\null;
   ensures \initialized(&settings->tickCallback);
*/
#endif
void lldpGetDefaultSettings(LldpAgentSettings *settings);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t lldpInit(LldpAgentContext *context,
   const LldpAgentSettings *settings);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t lldpStart(LldpAgentContext *context);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t lldpStop(LldpAgentContext *context);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t lldpSetPortAddr(LldpAgentContext *context, uint_t portIndex,
   const MacAddr *macAddr);

/*@
   requires context != \null ==> \valid_read(context);
#if (LLDP_TX_MODE_SUPPORT == ENABLED)
   requires context != \null && portIndex > 0 ==> \valid_read(context);
   requires context != \null && portIndex > 0 ==> \initialized(&context->numPorts);
   requires context != \null && 1 <= portIndex <= context->numPorts && (adminStatus == LLDP_ADMIN_STATUS_DISABLED || adminStatus == LLDP_ADMIN_STATUS_ENABLED_TX_ONLY || adminStatus == LLDP_ADMIN_STATUS_ENABLED_RX_ONLY || adminStatus == LLDP_ADMIN_STATUS_ENABLED_TX_RX) ==> \initialized(&context->ports);
   requires context != \null && 1 <= portIndex <= context->numPorts && (adminStatus == LLDP_ADMIN_STATUS_DISABLED || adminStatus == LLDP_ADMIN_STATUS_ENABLED_TX_ONLY || adminStatus == LLDP_ADMIN_STATUS_ENABLED_RX_ONLY || adminStatus == LLDP_ADMIN_STATUS_ENABLED_TX_RX) ==> \valid_read(context->ports + (0 .. portIndex-1));
   requires context != \null && 1 <= portIndex <= context->numPorts && (adminStatus == LLDP_ADMIN_STATUS_DISABLED || adminStatus == LLDP_ADMIN_STATUS_ENABLED_TX_ONLY || adminStatus == LLDP_ADMIN_STATUS_ENABLED_RX_ONLY || adminStatus == LLDP_ADMIN_STATUS_ENABLED_TX_RX) ==> \valid(context->ports + (0 .. context->numPorts-1));
   requires context != \null && 1 <= portIndex <= context->numPorts && (adminStatus == LLDP_ADMIN_STATUS_DISABLED || adminStatus == LLDP_ADMIN_STATUS_ENABLED_TX_ONLY || adminStatus == LLDP_ADMIN_STATUS_ENABLED_RX_ONLY || adminStatus == LLDP_ADMIN_STATUS_ENABLED_TX_RX) ==>
      \separated(&context->numPorts, &context->ports, context->ports + (0 .. context->numPorts-1));
   terminates \true;
   exits \false;
   behavior null_context:
      assumes context == \null;
      assigns \result \from indirect: context;
      ensures \result == ERROR_INVALID_PARAMETER;
   behavior zero_index:
      assumes context != \null && portIndex == 0;
      assigns \result \from indirect: context, indirect: portIndex;
      ensures \result == ERROR_INVALID_PORT;
   behavior high_index:
      assumes context != \null && portIndex > 0 && portIndex > context->numPorts;
      assigns \result \from indirect: context, indirect: portIndex, indirect: context->numPorts;
      ensures \result == ERROR_INVALID_PORT;
   behavior wrong_value:
      assumes context != \null && 1 <= portIndex <= context->numPorts && !(adminStatus == LLDP_ADMIN_STATUS_DISABLED || adminStatus == LLDP_ADMIN_STATUS_ENABLED_TX_ONLY || adminStatus == LLDP_ADMIN_STATUS_ENABLED_RX_ONLY || adminStatus == LLDP_ADMIN_STATUS_ENABLED_TX_RX);
      assigns \result \from indirect: context, indirect: portIndex, indirect: context->numPorts, indirect: adminStatus;
      ensures \result == ERROR_WRONG_VALUE;
   behavior update:
      assumes context != \null && 1 <= portIndex <= context->numPorts && (adminStatus == LLDP_ADMIN_STATUS_DISABLED || adminStatus == LLDP_ADMIN_STATUS_ENABLED_TX_ONLY || adminStatus == LLDP_ADMIN_STATUS_ENABLED_RX_ONLY || adminStatus == LLDP_ADMIN_STATUS_ENABLED_TX_RX);
      assigns context->ports[portIndex-1].adminStatus \from adminStatus, indirect: adminStatus,
         indirect: context, indirect: portIndex, indirect: context->ports,
         indirect: context->numPorts;
      assigns context->ports[0 .. context->numPorts-1].somethingChangedLocal
         \from indirect: context, indirect: context->ports, indirect: context->numPorts,
            indirect: portIndex, indirect: adminStatus;
      assigns \result \from indirect: context, indirect: portIndex, indirect: context->numPorts, indirect: adminStatus;
      ensures \result == NO_ERROR;
      ensures \initialized(&context->ports[portIndex-1].adminStatus);
      ensures context->ports[portIndex-1].adminStatus == adminStatus;
      ensures \forall integer k; 0 <= k < context->numPorts ==> context->ports[k].somethingChangedLocal == TRUE;
      ensures \forall integer k; 0 <= k < context->numPorts ==> \initialized(&context->ports[k].somethingChangedLocal);
   complete behaviors;
   disjoint behaviors;
#else
   terminates \true;
   exits \false;
   assigns \result \from indirect: context;
   ensures \result == (context == \null ? ERROR_INVALID_PARAMETER : ERROR_WRITE_FAILED);
#endif
*/
error_t lldpSetAdminStatus(LldpAgentContext *context, uint_t portIndex,
   LldpAdminStatus adminStatus);

/*@
   requires context != \null ==> \valid_read(context);
#if (LLDP_TX_MODE_SUPPORT == ENABLED)
   requires context != \null && portIndex > 0 ==> \valid_read(context);
   requires context != \null && portIndex > 0 ==> \initialized(&context->numPorts);
   requires context != \null && 1 <= portIndex <= context->numPorts && \true ==> \initialized(&context->ports);
   requires context != \null && 1 <= portIndex <= context->numPorts && \true ==> \valid_read(context->ports + (0 .. portIndex-1));
   requires context != \null && 1 <= portIndex <= context->numPorts && \true ==> \valid(context->ports + (0 .. context->numPorts-1));
   requires context != \null && 1 <= portIndex <= context->numPorts && \true ==>
      \separated(&context->numPorts, &context->ports, context->ports + (0 .. context->numPorts-1));
   terminates \true;
   exits \false;
   behavior null_context:
      assumes context == \null;
      assigns \result \from indirect: context;
      ensures \result == ERROR_INVALID_PARAMETER;
   behavior zero_index:
      assumes context != \null && portIndex == 0;
      assigns \result \from indirect: context, indirect: portIndex;
      ensures \result == ERROR_INVALID_PORT;
   behavior high_index:
      assumes context != \null && portIndex > 0 && portIndex > context->numPorts;
      assigns \result \from indirect: context, indirect: portIndex, indirect: context->numPorts;
      ensures \result == ERROR_INVALID_PORT;

   behavior update:
      assumes context != \null && 1 <= portIndex <= context->numPorts && \true;
      assigns context->ports[portIndex-1].basicTlvFilter \from mask,
         indirect: context, indirect: portIndex, indirect: context->ports,
         indirect: context->numPorts;
      assigns context->ports[0 .. context->numPorts-1].somethingChangedLocal
         \from indirect: context, indirect: context->ports, indirect: context->numPorts,
            indirect: portIndex, indirect: mask;
      assigns \result \from indirect: context, indirect: portIndex, indirect: context->numPorts, indirect: mask;
      ensures \result == NO_ERROR;
      ensures \initialized(&context->ports[portIndex-1].basicTlvFilter);
      ensures context->ports[portIndex-1].basicTlvFilter == (mask & LLDP_BASIC_TLV_FILTER_ALL);
      ensures \forall integer k; 0 <= k < context->numPorts ==> context->ports[k].somethingChangedLocal == TRUE;
      ensures \forall integer k; 0 <= k < context->numPorts ==> \initialized(&context->ports[k].somethingChangedLocal);
   complete behaviors;
   disjoint behaviors;
#else
   terminates \true;
   exits \false;
   assigns \result \from indirect: context;
   ensures \result == (context == \null ? ERROR_INVALID_PARAMETER : ERROR_WRITE_FAILED);
#endif
*/
error_t lldpSetBasicTlvFilter(LldpAgentContext *context, uint_t portIndex,
   uint8_t mask);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t lldpSetMgmtAddrFilter(LldpAgentContext *context, uint_t portIndex,
   uint32_t mask);

/*@
   requires context != \null ==> \valid_read(context);
#if (LLDP_TX_MODE_SUPPORT == ENABLED)
   requires context != \null && LLDP_MIN_MSG_TX_INTERVAL <= msgTxInterval <= LLDP_MAX_MSG_TX_INTERVAL ==>
      \valid(context);
   requires context != \null && LLDP_MIN_MSG_TX_INTERVAL <= msgTxInterval <= LLDP_MAX_MSG_TX_INTERVAL ==>
      \initialized(&context->numPorts);
   requires context != \null && LLDP_MIN_MSG_TX_INTERVAL <= msgTxInterval <= LLDP_MAX_MSG_TX_INTERVAL && context->numPorts > 0 ==>
      \initialized(&context->ports);
   requires context != \null && LLDP_MIN_MSG_TX_INTERVAL <= msgTxInterval <= LLDP_MAX_MSG_TX_INTERVAL && context->numPorts > 0 ==>
      \valid(context->ports + (0 .. context->numPorts-1));
   requires context != \null && LLDP_MIN_MSG_TX_INTERVAL <= msgTxInterval <= LLDP_MAX_MSG_TX_INTERVAL && context->numPorts > 0 ==>
      \separated(&context->numPorts, &context->ports, &context->msgTxInterval,
         context->ports + (0 .. context->numPorts-1));
   terminates \true;
   exits \false;
   behavior null_context:
      assumes context == \null;
      assigns \result \from indirect: context;
      ensures \result == ERROR_INVALID_PARAMETER;
   behavior wrong_value:
      assumes context != \null;
      assumes msgTxInterval < LLDP_MIN_MSG_TX_INTERVAL || msgTxInterval > LLDP_MAX_MSG_TX_INTERVAL;
      assigns \result \from indirect: context, indirect: msgTxInterval;
      ensures \result == ERROR_WRONG_VALUE;
   behavior update_empty:
      assumes context != \null && LLDP_MIN_MSG_TX_INTERVAL <= msgTxInterval <= LLDP_MAX_MSG_TX_INTERVAL && context->numPorts == 0;
      assigns context->msgTxInterval \from msgTxInterval, indirect: context, indirect: msgTxInterval;
      assigns \result \from indirect: context, indirect: msgTxInterval;
      ensures \result == NO_ERROR;
      ensures context->msgTxInterval == msgTxInterval;
      ensures \initialized(&context->msgTxInterval);
   behavior update_ports:
      assumes context != \null && LLDP_MIN_MSG_TX_INTERVAL <= msgTxInterval <= LLDP_MAX_MSG_TX_INTERVAL && context->numPorts > 0;
      assigns context->msgTxInterval \from msgTxInterval, indirect: context, indirect: msgTxInterval;
      assigns context->ports[0 .. context->numPorts-1].somethingChangedLocal
         \from indirect: context, indirect: context->ports, indirect: context->numPorts,
            indirect: msgTxInterval;
      assigns \result \from indirect: context, indirect: msgTxInterval;
      ensures \result == NO_ERROR;
      ensures context->msgTxInterval == msgTxInterval;
      ensures \initialized(&context->msgTxInterval);
      ensures \forall integer k; 0 <= k < context->numPorts ==>
         context->ports[k].somethingChangedLocal == TRUE;
      ensures \forall integer k; 0 <= k < context->numPorts ==>
         \initialized(&context->ports[k].somethingChangedLocal);
   complete behaviors;
   disjoint behaviors;
#else
   terminates \true;
   exits \false;
   assigns \result \from indirect: context;
   ensures \result == (context == \null ? ERROR_INVALID_PARAMETER : ERROR_WRITE_FAILED);
#endif
*/
error_t lldpSetMsgTxInterval(LldpAgentContext *context, uint_t msgTxInterval);
/*@
   requires context != \null ==> \valid_read(context);
#if (LLDP_TX_MODE_SUPPORT == ENABLED)
   requires context != \null && LLDP_MIN_MSG_TX_HOLD <= msgTxHold <= LLDP_MAX_MSG_TX_HOLD ==>
      \valid(context);
   requires context != \null && LLDP_MIN_MSG_TX_HOLD <= msgTxHold <= LLDP_MAX_MSG_TX_HOLD ==>
      \initialized(&context->numPorts);
   requires context != \null && LLDP_MIN_MSG_TX_HOLD <= msgTxHold <= LLDP_MAX_MSG_TX_HOLD && context->numPorts > 0 ==>
      \initialized(&context->ports);
   requires context != \null && LLDP_MIN_MSG_TX_HOLD <= msgTxHold <= LLDP_MAX_MSG_TX_HOLD && context->numPorts > 0 ==>
      \valid(context->ports + (0 .. context->numPorts-1));
   requires context != \null && LLDP_MIN_MSG_TX_HOLD <= msgTxHold <= LLDP_MAX_MSG_TX_HOLD && context->numPorts > 0 ==>
      \separated(&context->numPorts, &context->ports, &context->msgTxHold,
         context->ports + (0 .. context->numPorts-1));
   terminates \true;
   exits \false;
   behavior null_context:
      assumes context == \null;
      assigns \result \from indirect: context;
      ensures \result == ERROR_INVALID_PARAMETER;
   behavior wrong_value:
      assumes context != \null;
      assumes msgTxHold < LLDP_MIN_MSG_TX_HOLD || msgTxHold > LLDP_MAX_MSG_TX_HOLD;
      assigns \result \from indirect: context, indirect: msgTxHold;
      ensures \result == ERROR_WRONG_VALUE;
   behavior update_empty:
      assumes context != \null && LLDP_MIN_MSG_TX_HOLD <= msgTxHold <= LLDP_MAX_MSG_TX_HOLD && context->numPorts == 0;
      assigns context->msgTxHold \from msgTxHold, indirect: context, indirect: msgTxHold;
      assigns \result \from indirect: context, indirect: msgTxHold;
      ensures \result == NO_ERROR;
      ensures context->msgTxHold == msgTxHold;
      ensures \initialized(&context->msgTxHold);
   behavior update_ports:
      assumes context != \null && LLDP_MIN_MSG_TX_HOLD <= msgTxHold <= LLDP_MAX_MSG_TX_HOLD && context->numPorts > 0;
      assigns context->msgTxHold \from msgTxHold, indirect: context, indirect: msgTxHold;
      assigns context->ports[0 .. context->numPorts-1].somethingChangedLocal
         \from indirect: context, indirect: context->ports, indirect: context->numPorts,
            indirect: msgTxHold;
      assigns \result \from indirect: context, indirect: msgTxHold;
      ensures \result == NO_ERROR;
      ensures context->msgTxHold == msgTxHold;
      ensures \initialized(&context->msgTxHold);
      ensures \forall integer k; 0 <= k < context->numPorts ==>
         context->ports[k].somethingChangedLocal == TRUE;
      ensures \forall integer k; 0 <= k < context->numPorts ==>
         \initialized(&context->ports[k].somethingChangedLocal);
   complete behaviors;
   disjoint behaviors;
#else
   terminates \true;
   exits \false;
   assigns \result \from indirect: context;
   ensures \result == (context == \null ? ERROR_INVALID_PARAMETER : ERROR_WRITE_FAILED);
#endif
*/
error_t lldpSetMsgTxHold(LldpAgentContext *context, uint_t msgTxHold);
/*@
   requires context != \null ==> \valid_read(context);
#if (LLDP_TX_MODE_SUPPORT == ENABLED)
   requires context != \null && LLDP_MIN_REINIT_DELAY <= reinitDelay <= LLDP_MAX_REINIT_DELAY ==> \valid(context);
#endif
   terminates \true;
   exits \false;
#if (LLDP_TX_MODE_SUPPORT == ENABLED)
   behavior null_context:
      assumes context == \null;
      assigns \result \from indirect:context;
      ensures \result == ERROR_INVALID_PARAMETER;
   behavior wrong_value:
      assumes context != \null && (reinitDelay < LLDP_MIN_REINIT_DELAY || reinitDelay > LLDP_MAX_REINIT_DELAY);
      assigns \result \from indirect:context,indirect:reinitDelay;
      ensures \result == ERROR_WRONG_VALUE;
   behavior update:
      assumes context != \null && LLDP_MIN_REINIT_DELAY <= reinitDelay <= LLDP_MAX_REINIT_DELAY;
      assigns context->reinitDelay \from reinitDelay,indirect:context,indirect:reinitDelay;
      assigns \result \from indirect:context,indirect:reinitDelay;
      ensures \result == NO_ERROR;
      ensures context->reinitDelay == reinitDelay;
      ensures \initialized(&context->reinitDelay);
   complete behaviors;
   disjoint behaviors;
#else
   assigns \result \from indirect:context;
   ensures \result == (context == \null ? ERROR_INVALID_PARAMETER : ERROR_WRITE_FAILED);
#endif
*/
error_t lldpSetReinitDelay(LldpAgentContext *context, uint_t reinitDelay);
/*@
   requires context != \null ==> \valid_read(context);
#if (LLDP_TX_MODE_SUPPORT == ENABLED)
   requires context != \null && LLDP_MIN_TX_DELAY <= txDelay <= LLDP_MAX_TX_DELAY ==> \valid(context);
#endif
   terminates \true;
   exits \false;
#if (LLDP_TX_MODE_SUPPORT == ENABLED)
   behavior null_context:
      assumes context == \null;
      assigns \result \from indirect:context;
      ensures \result == ERROR_INVALID_PARAMETER;
   behavior wrong_value:
      assumes context != \null && (txDelay < LLDP_MIN_TX_DELAY || txDelay > LLDP_MAX_TX_DELAY);
      assigns \result \from indirect:context,indirect:txDelay;
      ensures \result == ERROR_WRONG_VALUE;
   behavior update:
      assumes context != \null && LLDP_MIN_TX_DELAY <= txDelay <= LLDP_MAX_TX_DELAY;
      assigns context->txDelay \from txDelay,indirect:context,indirect:txDelay;
      assigns \result \from indirect:context,indirect:txDelay;
      ensures \result == NO_ERROR;
      ensures context->txDelay == txDelay;
      ensures \initialized(&context->txDelay);
   complete behaviors;
   disjoint behaviors;
#else
   assigns \result \from indirect:context;
   ensures \result == (context == \null ? ERROR_INVALID_PARAMETER : ERROR_WRITE_FAILED);
#endif
*/
error_t lldpSetTxDelay(LldpAgentContext *context, uint_t txDelay);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t lldpSetLocalChassisId(LldpAgentContext *context,
   LldpChassisIdSubtype chassisIdSubtype, const void *chassisId,
   size_t chassisIdLen);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t lldpSetLocalPortId(LldpAgentContext *context, uint_t portIndex,
   LldpPortIdSubtype portIdSubtype, const void *portId, size_t portIdLen);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t lldpSetLocalPortDesc(LldpAgentContext *context, uint_t portIndex,
   const char_t *portDesc);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t lldpSetLocalSysName(LldpAgentContext *context, const char_t *sysName);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t lldpSetLocalSysDesc(LldpAgentContext *context, const char_t *sysDesc);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t lldpSetLocalSysCap(LldpAgentContext *context, uint16_t supportedCap,
   uint16_t enabledCap);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t lldpSetLocalMgmtAddr(LldpAgentContext *context, uint_t index,
   LldpMgmtAddrSubtype mgmtAddrSubtype, const void *mgmtAddr,
   size_t mgmtAddrLen, LldpIfNumSubtype ifNumSubtype, uint32_t ifNum,
   const uint8_t *oid, size_t oidLen);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t lldpDeleteLocalTlv(LldpAgentContext *context, LldpTlvType type);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void lldpTask(LldpAgentContext *context);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void lldpDeinit(LldpAgentContext *context);

//C++ guard
#ifdef __cplusplus
}
#endif

#endif
