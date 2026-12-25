/**
 * @file lldp_mgmt.h
 * @brief Management of the LLDP agent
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

#ifndef _LLDP_MGMT_H
#define _LLDP_MGMT_H

//Dependencies
#include "core/net.h"
#include "lldp/lldp.h"

//C++ guard
#ifdef __cplusplus
extern "C" {
#endif

//LLDP related functions
/*@
#if defined(_OS_PORT_NONE_H)
   requires \valid_read(context);
   terminates \true;
   exits \false;
   assigns \nothing;
#else
   //Other RTOS backends require their own mutex effect/termination model.
   terminates \false;
   exits \true;
#endif
*/
void lldpMgmtLock(LldpAgentContext *context);
/*@
#if defined(_OS_PORT_NONE_H)
   requires \valid_read(context);
   terminates \true;
   exits \false;
   assigns \nothing;
#else
   //Other RTOS backends require their own mutex effect/termination model.
   terminates \false;
   exits \true;
#endif
*/
void lldpMgmtUnlock(LldpAgentContext *context);

/*@
#if (LLDP_TX_MODE_SUPPORT == ENABLED)
   requires context != \null && LLDP_MIN_MSG_TX_INTERVAL <= msgTxInterval <= LLDP_MAX_MSG_TX_INTERVAL && commit != 0 ==>
      \valid(context);
   requires context != \null && LLDP_MIN_MSG_TX_INTERVAL <= msgTxInterval <= LLDP_MAX_MSG_TX_INTERVAL && commit != 0 ==>
      \initialized(&context->numPorts);
   requires context != \null && LLDP_MIN_MSG_TX_INTERVAL <= msgTxInterval <= LLDP_MAX_MSG_TX_INTERVAL && commit != 0 && context->numPorts > 0 ==>
      \initialized(&context->ports);
   requires context != \null && LLDP_MIN_MSG_TX_INTERVAL <= msgTxInterval <= LLDP_MAX_MSG_TX_INTERVAL && commit != 0 && context->numPorts > 0 ==>
      \valid(context->ports + (0 .. context->numPorts-1));
   requires context != \null && LLDP_MIN_MSG_TX_INTERVAL <= msgTxInterval <= LLDP_MAX_MSG_TX_INTERVAL && commit != 0 && context->numPorts > 0 ==>
      \separated(&context->numPorts, &context->ports, &context->msgTxInterval,
         context->ports + (0 .. context->numPorts-1));
   terminates \true;
   exits \false;
   behavior null_context:
      assumes context == \null;
      assigns \result \from indirect: context;
      ensures \result == ERROR_WRITE_FAILED;
   behavior wrong_value:
      assumes context != \null;
      assumes msgTxInterval < LLDP_MIN_MSG_TX_INTERVAL || msgTxInterval > LLDP_MAX_MSG_TX_INTERVAL;
      assigns \result \from indirect: context, indirect: msgTxInterval;
      ensures \result == ERROR_WRONG_VALUE;
   behavior validate:
      assumes context != \null && LLDP_MIN_MSG_TX_INTERVAL <= msgTxInterval <= LLDP_MAX_MSG_TX_INTERVAL && commit == 0;
      assigns \result \from indirect: context, indirect: msgTxInterval, indirect: commit;
      ensures \result == NO_ERROR;
   behavior update_empty:
      assumes context != \null && LLDP_MIN_MSG_TX_INTERVAL <= msgTxInterval <= LLDP_MAX_MSG_TX_INTERVAL && commit != 0 && context->numPorts == 0;
      assigns context->msgTxInterval \from msgTxInterval, indirect: context, indirect: msgTxInterval, indirect: commit;
      assigns \result \from indirect: context, indirect: msgTxInterval, indirect: commit;
      ensures \result == NO_ERROR;
      ensures context->msgTxInterval == msgTxInterval;
      ensures \initialized(&context->msgTxInterval);
   behavior update_ports:
      assumes context != \null && LLDP_MIN_MSG_TX_INTERVAL <= msgTxInterval <= LLDP_MAX_MSG_TX_INTERVAL && commit != 0 && context->numPorts > 0;
      assigns context->msgTxInterval \from msgTxInterval, indirect: context, indirect: msgTxInterval, indirect: commit;
      assigns context->ports[0 .. context->numPorts-1].somethingChangedLocal
         \from indirect: context, indirect: context->ports, indirect: context->numPorts,
            indirect: msgTxInterval, indirect: commit;
      assigns \result \from indirect: context, indirect: msgTxInterval, indirect: commit;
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
   assigns \nothing;
   ensures \result == ERROR_WRITE_FAILED;
#endif
*/
error_t lldpMgmtSetMsgTxInterval(LldpAgentContext *context,
   uint_t msgTxInterval, bool_t commit);

/*@
#if (LLDP_TX_MODE_SUPPORT == ENABLED)
   requires context != \null && LLDP_MIN_MSG_TX_HOLD <= msgTxHold <= LLDP_MAX_MSG_TX_HOLD && commit != 0 ==>
      \valid(context);
   requires context != \null && LLDP_MIN_MSG_TX_HOLD <= msgTxHold <= LLDP_MAX_MSG_TX_HOLD && commit != 0 ==>
      \initialized(&context->numPorts);
   requires context != \null && LLDP_MIN_MSG_TX_HOLD <= msgTxHold <= LLDP_MAX_MSG_TX_HOLD && commit != 0 && context->numPorts > 0 ==>
      \initialized(&context->ports);
   requires context != \null && LLDP_MIN_MSG_TX_HOLD <= msgTxHold <= LLDP_MAX_MSG_TX_HOLD && commit != 0 && context->numPorts > 0 ==>
      \valid(context->ports + (0 .. context->numPorts-1));
   requires context != \null && LLDP_MIN_MSG_TX_HOLD <= msgTxHold <= LLDP_MAX_MSG_TX_HOLD && commit != 0 && context->numPorts > 0 ==>
      \separated(&context->numPorts, &context->ports, &context->msgTxHold,
         context->ports + (0 .. context->numPorts-1));
   terminates \true;
   exits \false;
   behavior null_context:
      assumes context == \null;
      assigns \result \from indirect: context;
      ensures \result == ERROR_WRITE_FAILED;
   behavior wrong_value:
      assumes context != \null;
      assumes msgTxHold < LLDP_MIN_MSG_TX_HOLD || msgTxHold > LLDP_MAX_MSG_TX_HOLD;
      assigns \result \from indirect: context, indirect: msgTxHold;
      ensures \result == ERROR_WRONG_VALUE;
   behavior validate:
      assumes context != \null && LLDP_MIN_MSG_TX_HOLD <= msgTxHold <= LLDP_MAX_MSG_TX_HOLD && commit == 0;
      assigns \result \from indirect: context, indirect: msgTxHold, indirect: commit;
      ensures \result == NO_ERROR;
   behavior update_empty:
      assumes context != \null && LLDP_MIN_MSG_TX_HOLD <= msgTxHold <= LLDP_MAX_MSG_TX_HOLD && commit != 0 && context->numPorts == 0;
      assigns context->msgTxHold \from msgTxHold, indirect: context, indirect: msgTxHold, indirect: commit;
      assigns \result \from indirect: context, indirect: msgTxHold, indirect: commit;
      ensures \result == NO_ERROR;
      ensures context->msgTxHold == msgTxHold;
      ensures \initialized(&context->msgTxHold);
   behavior update_ports:
      assumes context != \null && LLDP_MIN_MSG_TX_HOLD <= msgTxHold <= LLDP_MAX_MSG_TX_HOLD && commit != 0 && context->numPorts > 0;
      assigns context->msgTxHold \from msgTxHold, indirect: context, indirect: msgTxHold, indirect: commit;
      assigns context->ports[0 .. context->numPorts-1].somethingChangedLocal
         \from indirect: context, indirect: context->ports, indirect: context->numPorts,
            indirect: msgTxHold, indirect: commit;
      assigns \result \from indirect: context, indirect: msgTxHold, indirect: commit;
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
   assigns \nothing;
   ensures \result == ERROR_WRITE_FAILED;
#endif
*/
error_t lldpMgmtSetMsgTxHold(LldpAgentContext *context, uint_t msgTxHold,
   bool_t commit);

/*@
#if (LLDP_TX_MODE_SUPPORT == ENABLED)
   requires context != \null && LLDP_MIN_REINIT_DELAY <= reinitDelay <= LLDP_MAX_REINIT_DELAY && commit != 0 ==>
      \valid(context);
   terminates \true;
   exits \false;
   behavior null_context:
      assumes context == \null;
      assigns \result \from indirect: context;
      ensures \result == ERROR_WRITE_FAILED;
   behavior wrong_value:
      assumes context != \null;
      assumes reinitDelay < LLDP_MIN_REINIT_DELAY || reinitDelay > LLDP_MAX_REINIT_DELAY;
      assigns \result \from indirect: context, indirect: reinitDelay;
      ensures \result == ERROR_WRONG_VALUE;
   behavior validate:
      assumes context != \null && LLDP_MIN_REINIT_DELAY <= reinitDelay <= LLDP_MAX_REINIT_DELAY && commit == 0;
      assigns \result \from indirect: context, indirect: reinitDelay, indirect: commit;
      ensures \result == NO_ERROR;
   behavior update:
      assumes context != \null && LLDP_MIN_REINIT_DELAY <= reinitDelay <= LLDP_MAX_REINIT_DELAY && commit != 0;
      assigns context->reinitDelay \from reinitDelay, indirect: context, indirect: reinitDelay, indirect: commit;
      assigns \result \from indirect: context, indirect: reinitDelay, indirect: commit;
      ensures \result == NO_ERROR;
      ensures context->reinitDelay == reinitDelay;
      ensures \initialized(&context->reinitDelay);
   complete behaviors;
   disjoint behaviors;
#else
   terminates \true;
   exits \false;
   assigns \nothing;
   ensures \result == ERROR_WRITE_FAILED;
#endif
*/
error_t lldpMgmtSetReinitDelay(LldpAgentContext *context, uint_t reinitDelay,
   bool_t commit);

/*@
#if (LLDP_TX_MODE_SUPPORT == ENABLED)
   requires context != \null && LLDP_MIN_TX_DELAY <= txDelay <= LLDP_MAX_TX_DELAY && commit != 0 ==>
      \valid(context);
   terminates \true;
   exits \false;
   behavior null_context:
      assumes context == \null;
      assigns \result \from indirect: context;
      ensures \result == ERROR_WRITE_FAILED;
   behavior wrong_value:
      assumes context != \null;
      assumes txDelay < LLDP_MIN_TX_DELAY || txDelay > LLDP_MAX_TX_DELAY;
      assigns \result \from indirect: context, indirect: txDelay;
      ensures \result == ERROR_WRONG_VALUE;
   behavior validate:
      assumes context != \null && LLDP_MIN_TX_DELAY <= txDelay <= LLDP_MAX_TX_DELAY && commit == 0;
      assigns \result \from indirect: context, indirect: txDelay, indirect: commit;
      ensures \result == NO_ERROR;
   behavior update:
      assumes context != \null && LLDP_MIN_TX_DELAY <= txDelay <= LLDP_MAX_TX_DELAY && commit != 0;
      assigns context->txDelay \from txDelay, indirect: context, indirect: txDelay, indirect: commit;
      assigns \result \from indirect: context, indirect: txDelay, indirect: commit;
      ensures \result == NO_ERROR;
      ensures context->txDelay == txDelay;
      ensures \initialized(&context->txDelay);
   complete behaviors;
   disjoint behaviors;
#else
   terminates \true;
   exits \false;
   assigns \nothing;
   ensures \result == ERROR_WRITE_FAILED;
#endif
*/
error_t lldpMgmtSetTxDelay(LldpAgentContext *context, uint_t txDelay,
   bool_t commit);

/*@
#if (LLDP_RX_MODE_SUPPORT == ENABLED)
   requires context != \null && LLDP_MIN_NOTIFICATION_INTERVAL <= notificationInterval <= LLDP_MAX_NOTIFICATION_INTERVAL && commit != 0 ==>
      \valid(context);
   terminates \true;
   exits \false;
   behavior null_context:
      assumes context == \null;
      assigns \result \from indirect: context;
      ensures \result == ERROR_WRITE_FAILED;
   behavior wrong_value:
      assumes context != \null;
      assumes notificationInterval < LLDP_MIN_NOTIFICATION_INTERVAL || notificationInterval > LLDP_MAX_NOTIFICATION_INTERVAL;
      assigns \result \from indirect: context, indirect: notificationInterval;
      ensures \result == ERROR_WRONG_VALUE;
   behavior validate:
      assumes context != \null && LLDP_MIN_NOTIFICATION_INTERVAL <= notificationInterval <= LLDP_MAX_NOTIFICATION_INTERVAL && commit == 0;
      assigns \result \from indirect: context, indirect: notificationInterval, indirect: commit;
      ensures \result == NO_ERROR;
   behavior update:
      assumes context != \null && LLDP_MIN_NOTIFICATION_INTERVAL <= notificationInterval <= LLDP_MAX_NOTIFICATION_INTERVAL && commit != 0;
      assigns context->notificationInterval \from notificationInterval, indirect: context, indirect: notificationInterval, indirect: commit;
      assigns \result \from indirect: context, indirect: notificationInterval, indirect: commit;
      ensures \result == NO_ERROR;
      ensures context->notificationInterval == notificationInterval;
      ensures \initialized(&context->notificationInterval);
   complete behaviors;
   disjoint behaviors;
#else
   terminates \true;
   exits \false;
   assigns \nothing;
   ensures \result == ERROR_WRITE_FAILED;
#endif
*/
error_t lldpMgmtSetNotificationInterval(LldpAgentContext *context,
   uint_t notificationInterval, bool_t commit);

/*@
#if (LLDP_TX_MODE_SUPPORT == ENABLED)
   requires context != \null && portIndex > 0 ==> \valid_read(context);
   requires context != \null && portIndex > 0 ==> \initialized(&context->numPorts);
   requires context != \null && 1 <= portIndex <= context->numPorts && (adminStatus == LLDP_ADMIN_STATUS_DISABLED || adminStatus == LLDP_ADMIN_STATUS_ENABLED_TX_ONLY || adminStatus == LLDP_ADMIN_STATUS_ENABLED_RX_ONLY || adminStatus == LLDP_ADMIN_STATUS_ENABLED_TX_RX) ==> \initialized(&context->ports);
   requires context != \null && 1 <= portIndex <= context->numPorts && (adminStatus == LLDP_ADMIN_STATUS_DISABLED || adminStatus == LLDP_ADMIN_STATUS_ENABLED_TX_ONLY || adminStatus == LLDP_ADMIN_STATUS_ENABLED_RX_ONLY || adminStatus == LLDP_ADMIN_STATUS_ENABLED_TX_RX) ==> \valid_read(context->ports + (0 .. portIndex-1));
   requires context != \null && 1 <= portIndex <= context->numPorts && (adminStatus == LLDP_ADMIN_STATUS_DISABLED || adminStatus == LLDP_ADMIN_STATUS_ENABLED_TX_ONLY || adminStatus == LLDP_ADMIN_STATUS_ENABLED_RX_ONLY || adminStatus == LLDP_ADMIN_STATUS_ENABLED_TX_RX) && commit != 0 ==> \valid(context->ports + (0 .. context->numPorts-1));
   requires context != \null && 1 <= portIndex <= context->numPorts && (adminStatus == LLDP_ADMIN_STATUS_DISABLED || adminStatus == LLDP_ADMIN_STATUS_ENABLED_TX_ONLY || adminStatus == LLDP_ADMIN_STATUS_ENABLED_RX_ONLY || adminStatus == LLDP_ADMIN_STATUS_ENABLED_TX_RX) && commit != 0 ==>
      \separated(&context->numPorts, &context->ports, context->ports + (0 .. context->numPorts-1));
   terminates \true;
   exits \false;
   behavior null_context:
      assumes context == \null;
      assigns \result \from indirect: context;
      ensures \result == ERROR_WRITE_FAILED;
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
   behavior validate:
      assumes context != \null && 1 <= portIndex <= context->numPorts && (adminStatus == LLDP_ADMIN_STATUS_DISABLED || adminStatus == LLDP_ADMIN_STATUS_ENABLED_TX_ONLY || adminStatus == LLDP_ADMIN_STATUS_ENABLED_RX_ONLY || adminStatus == LLDP_ADMIN_STATUS_ENABLED_TX_RX) && commit == 0;
      assigns \result \from indirect: context, indirect: portIndex, indirect: context->numPorts, indirect: adminStatus, indirect: commit;
      ensures \result == NO_ERROR;
   behavior update:
      assumes context != \null && 1 <= portIndex <= context->numPorts && (adminStatus == LLDP_ADMIN_STATUS_DISABLED || adminStatus == LLDP_ADMIN_STATUS_ENABLED_TX_ONLY || adminStatus == LLDP_ADMIN_STATUS_ENABLED_RX_ONLY || adminStatus == LLDP_ADMIN_STATUS_ENABLED_TX_RX) && commit != 0;
      assigns context->ports[portIndex-1].adminStatus \from adminStatus, indirect: adminStatus,
         indirect: context, indirect: portIndex, indirect: context->ports,
         indirect: context->numPorts, indirect: commit;
      assigns context->ports[0 .. context->numPorts-1].somethingChangedLocal
         \from indirect: context, indirect: context->ports, indirect: context->numPorts,
            indirect: portIndex, indirect: adminStatus, indirect: commit;
      assigns \result \from indirect: context, indirect: portIndex, indirect: context->numPorts, indirect: adminStatus, indirect: commit;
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
   assigns \nothing;
   ensures \result == ERROR_WRITE_FAILED;
#endif
*/
error_t lldpMgmtSetAdminStatus(LldpAgentContext *context,
   uint_t portIndex, LldpAdminStatus adminStatus, bool_t commit);

/*@
#if (LLDP_RX_MODE_SUPPORT == ENABLED)
   requires context != \null && portIndex > 0 ==> \valid_read(context);
   requires context != \null && portIndex > 0 ==> \initialized(&context->numPorts);
   requires context != \null && 1 <= portIndex <= context->numPorts ==> \initialized(&context->ports);
   requires context != \null && 1 <= portIndex <= context->numPorts ==>
      \valid_read(context->ports + (0 .. portIndex-1));
   requires context != \null && 1 <= portIndex <= context->numPorts && commit != 0 ==>
      \valid(&context->ports[portIndex-1].notificationEnable);
   terminates \true;
   exits \false;
   behavior null_context:
      assumes context == \null;
      assigns \result \from indirect: context;
      ensures \result == ERROR_WRITE_FAILED;
   behavior zero_index:
      assumes context != \null && portIndex == 0;
      assigns \result \from indirect: context, indirect: portIndex;
      ensures \result == ERROR_INVALID_PORT;
   behavior high_index:
      assumes context != \null && portIndex > 0 && portIndex > context->numPorts;
      assigns \result \from indirect: context, indirect: portIndex, indirect: context->numPorts;
      ensures \result == ERROR_INVALID_PORT;
   behavior validate:
      assumes context != \null && 1 <= portIndex <= context->numPorts && commit == 0;
      assigns \result \from indirect: context, indirect: portIndex, indirect: context->numPorts, indirect: commit;
      ensures \result == NO_ERROR;
   behavior update:
      assumes context != \null && 1 <= portIndex <= context->numPorts && commit != 0;
      assigns context->ports[portIndex-1].notificationEnable \from notificationEnable,
         indirect: context, indirect: portIndex, indirect: context->ports,
         indirect: context->numPorts, indirect: commit;
      assigns \result \from indirect: context, indirect: portIndex, indirect: context->numPorts, indirect: commit;
      ensures \result == NO_ERROR;
      ensures \initialized(\old(&context->ports[portIndex-1].notificationEnable));
      ensures *\old(&context->ports[portIndex-1].notificationEnable) == notificationEnable;
   complete behaviors;
   disjoint behaviors;
#else
   terminates \true;
   exits \false;
   assigns \nothing;
   ensures \result == ERROR_WRITE_FAILED;
#endif
*/
error_t lldpMgmtSetNotificationEnable(LldpAgentContext *context,
   uint_t portIndex, bool_t notificationEnable, bool_t commit);

/*@
#if (LLDP_TX_MODE_SUPPORT == ENABLED)
   requires context != \null && portIndex > 0 ==> \valid_read(context);
   requires context != \null && portIndex > 0 ==> \initialized(&context->numPorts);
   requires context != \null && 1 <= portIndex <= context->numPorts && \true ==> \initialized(&context->ports);
   requires context != \null && 1 <= portIndex <= context->numPorts && \true ==> \valid_read(context->ports + (0 .. portIndex-1));
   requires context != \null && 1 <= portIndex <= context->numPorts && \true && commit != 0 ==> \valid(context->ports + (0 .. context->numPorts-1));
   requires context != \null && 1 <= portIndex <= context->numPorts && \true && commit != 0 ==>
      \separated(&context->numPorts, &context->ports, context->ports + (0 .. context->numPorts-1));
   terminates \true;
   exits \false;
   behavior null_context:
      assumes context == \null;
      assigns \result \from indirect: context;
      ensures \result == ERROR_WRITE_FAILED;
   behavior zero_index:
      assumes context != \null && portIndex == 0;
      assigns \result \from indirect: context, indirect: portIndex;
      ensures \result == ERROR_INVALID_PORT;
   behavior high_index:
      assumes context != \null && portIndex > 0 && portIndex > context->numPorts;
      assigns \result \from indirect: context, indirect: portIndex, indirect: context->numPorts;
      ensures \result == ERROR_INVALID_PORT;

   behavior validate:
      assumes context != \null && 1 <= portIndex <= context->numPorts && \true && commit == 0;
      assigns \result \from indirect: context, indirect: portIndex, indirect: context->numPorts, indirect: mask, indirect: commit;
      ensures \result == NO_ERROR;
   behavior update:
      assumes context != \null && 1 <= portIndex <= context->numPorts && \true && commit != 0;
      assigns context->ports[portIndex-1].basicTlvFilter \from mask,
         indirect: context, indirect: portIndex, indirect: context->ports,
         indirect: context->numPorts, indirect: commit;
      assigns context->ports[0 .. context->numPorts-1].somethingChangedLocal
         \from indirect: context, indirect: context->ports, indirect: context->numPorts,
            indirect: portIndex, indirect: mask, indirect: commit;
      assigns \result \from indirect: context, indirect: portIndex, indirect: context->numPorts, indirect: mask, indirect: commit;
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
   assigns \nothing;
   ensures \result == ERROR_WRITE_FAILED;
#endif
*/
error_t lldpMgmtSetBasicTlvFilter(LldpAgentContext *context, uint_t portIndex,
   uint8_t mask, bool_t commit);

/*@
   requires context == \null || \valid_read(context);
#if (LLDP_TX_MODE_SUPPORT == ENABLED)
   requires context == \null || \initialized(&context->msgTxInterval);
#endif
   requires msgTxInterval == \null || \valid(msgTxInterval);
   terminates \true;
   exits \false;
   ensures \result == NO_ERROR ==> \initialized(msgTxInterval);
#if (LLDP_TX_MODE_SUPPORT == ENABLED)
   behavior null_parameter:
      assumes context == \null || msgTxInterval == \null;
      assigns \result \from indirect:context, indirect:msgTxInterval;
      ensures \result == ERROR_READ_FAILED;
   behavior valid_parameters:
      assumes context != \null && msgTxInterval != \null;
      assigns *msgTxInterval \from context->msgTxInterval,
         indirect:context, indirect:msgTxInterval;
      assigns \result \from indirect:context, indirect:msgTxInterval;
      ensures \result == NO_ERROR;
      ensures *msgTxInterval == \old(context->msgTxInterval);
   complete behaviors;
   disjoint behaviors;
#else
   assigns \result \from \nothing;
   ensures \result == ERROR_READ_FAILED;
#endif
*/
error_t lldpMgmtGetMsgTxInterval(LldpAgentContext *context,
   uint_t *msgTxInterval);

/*@
#if (LLDP_TX_MODE_SUPPORT == ENABLED)
   requires context != \null && msgTxHold != \null ==> \valid_read(context);
   requires context != \null && msgTxHold != \null ==> \valid(msgTxHold);
   requires context != \null && msgTxHold != \null ==> \initialized(&context->msgTxHold);
   terminates \true;
   exits \false;
   behavior invalid:
      assumes context == \null || msgTxHold == \null;
      assigns \result \from indirect: context, indirect: msgTxHold;
      ensures \result == ERROR_READ_FAILED;
   behavior read:
      assumes context != \null && msgTxHold != \null;
      assigns *msgTxHold \from context->msgTxHold, indirect: context, indirect: msgTxHold;
      assigns \result \from indirect: context, indirect: msgTxHold;
      ensures \result == NO_ERROR;
      ensures \initialized(msgTxHold);
      ensures *msgTxHold == \old(context->msgTxHold);
   complete behaviors;
   disjoint behaviors;
#else
   terminates \true;
   exits \false;
   assigns \nothing;
   ensures \result == ERROR_READ_FAILED;
#endif
*/
error_t lldpMgmtGetMsgTxHold(LldpAgentContext *context, uint_t *msgTxHold);
/*@
#if (LLDP_TX_MODE_SUPPORT == ENABLED)
   requires context != \null && reinitDelay != \null ==> \valid_read(context);
   requires context != \null && reinitDelay != \null ==> \valid(reinitDelay);
   requires context != \null && reinitDelay != \null ==> \initialized(&context->reinitDelay);
   terminates \true;
   exits \false;
   behavior invalid:
      assumes context == \null || reinitDelay == \null;
      assigns \result \from indirect: context, indirect: reinitDelay;
      ensures \result == ERROR_READ_FAILED;
   behavior read:
      assumes context != \null && reinitDelay != \null;
      assigns *reinitDelay \from context->reinitDelay, indirect: context, indirect: reinitDelay;
      assigns \result \from indirect: context, indirect: reinitDelay;
      ensures \result == NO_ERROR;
      ensures \initialized(reinitDelay);
      ensures *reinitDelay == \old(context->reinitDelay);
   complete behaviors;
   disjoint behaviors;
#else
   terminates \true;
   exits \false;
   assigns \nothing;
   ensures \result == ERROR_READ_FAILED;
#endif
*/
error_t lldpMgmtGetReinitDelay(LldpAgentContext *context, uint_t *reinitDelay);
/*@
#if (LLDP_TX_MODE_SUPPORT == ENABLED)
   requires context != \null && txDelay != \null ==> \valid_read(context);
   requires context != \null && txDelay != \null ==> \valid(txDelay);
   requires context != \null && txDelay != \null ==> \initialized(&context->txDelay);
   terminates \true;
   exits \false;
   behavior invalid:
      assumes context == \null || txDelay == \null;
      assigns \result \from indirect: context, indirect: txDelay;
      ensures \result == ERROR_READ_FAILED;
   behavior read:
      assumes context != \null && txDelay != \null;
      assigns *txDelay \from context->txDelay, indirect: context, indirect: txDelay;
      assigns \result \from indirect: context, indirect: txDelay;
      ensures \result == NO_ERROR;
      ensures \initialized(txDelay);
      ensures *txDelay == \old(context->txDelay);
   complete behaviors;
   disjoint behaviors;
#else
   terminates \true;
   exits \false;
   assigns \nothing;
   ensures \result == ERROR_READ_FAILED;
#endif
*/
error_t lldpMgmtGetTxDelay(LldpAgentContext *context, uint_t *txDelay);

/*@
#if (LLDP_RX_MODE_SUPPORT == ENABLED)
   requires context != \null && notificationInterval != \null ==> \valid_read(context);
   requires context != \null && notificationInterval != \null ==> \valid(notificationInterval);
   requires context != \null && notificationInterval != \null ==> \initialized(&context->notificationInterval);
   terminates \true;
   exits \false;
   behavior invalid:
      assumes context == \null || notificationInterval == \null;
      assigns \result \from indirect: context, indirect: notificationInterval;
      ensures \result == ERROR_READ_FAILED;
   behavior read:
      assumes context != \null && notificationInterval != \null;
      assigns *notificationInterval \from context->notificationInterval, indirect: context, indirect: notificationInterval;
      assigns \result \from indirect: context, indirect: notificationInterval;
      ensures \result == NO_ERROR;
      ensures \initialized(notificationInterval);
      ensures *notificationInterval == \old(context->notificationInterval);
   complete behaviors;
   disjoint behaviors;
#else
   terminates \true;
   exits \false;
   assigns \nothing;
   ensures \result == ERROR_READ_FAILED;
#endif
*/
error_t lldpMgmtGetNotificationInterval(LldpAgentContext *context,
   uint_t *notificationInterval);

/*@
#if (LLDP_TX_MODE_SUPPORT == ENABLED)
   requires context != \null && adminStatus != \null && portIndex > 0 ==> \valid_read(context);
   requires context != \null && adminStatus != \null && portIndex > 0 ==> \initialized(&context->numPorts);
   requires context != \null && adminStatus != \null && 1 <= portIndex <= context->numPorts ==>
      \initialized(&context->ports);
   requires context != \null && adminStatus != \null && 1 <= portIndex <= context->numPorts ==>
      \valid_read(context->ports + (0 .. portIndex-1));
   requires context != \null && adminStatus != \null && 1 <= portIndex <= context->numPorts ==>
      \initialized(&context->ports[portIndex-1].adminStatus);
   requires context != \null && adminStatus != \null && 1 <= portIndex <= context->numPorts ==> \valid(adminStatus);
   terminates \true;
   exits \false;
   behavior invalid_pointer:
      assumes context == \null || adminStatus == \null;
      assigns \result \from indirect: context, indirect: adminStatus;
      ensures \result == ERROR_READ_FAILED;
   behavior zero_index:
      assumes context != \null && adminStatus != \null && portIndex == 0;
      assigns \result \from indirect: context, indirect: adminStatus, indirect: portIndex;
      ensures \result == ERROR_INVALID_PORT;
   behavior high_index:
      assumes context != \null && adminStatus != \null && portIndex > 0 && portIndex > context->numPorts;
      assigns \result \from indirect: context, indirect: adminStatus, indirect: portIndex,
         indirect: context->numPorts;
      ensures \result == ERROR_INVALID_PORT;
   behavior read:
      assumes context != \null && adminStatus != \null && 1 <= portIndex <= context->numPorts;
      assigns *adminStatus \from context->ports[portIndex-1].adminStatus, indirect: context,
         indirect: adminStatus, indirect: portIndex, indirect: context->ports,
         indirect: context->numPorts;
      assigns \result \from indirect: context, indirect: adminStatus, indirect: portIndex,
         indirect: context->numPorts;
      ensures \result == NO_ERROR;
      ensures \initialized(adminStatus);
      ensures *adminStatus == \old(context->ports[portIndex-1].adminStatus);
   complete behaviors;
   disjoint behaviors;
#else
   terminates \true;
   exits \false;
   assigns \nothing;
   ensures \result == ERROR_READ_FAILED;
#endif
*/
error_t lldpMgmtGetAdminStatus(LldpAgentContext *context,
   uint_t portIndex, LldpAdminStatus *adminStatus);

/*@
#if (LLDP_RX_MODE_SUPPORT == ENABLED)
   requires context != \null && portIndex > 0 ==> \valid_read(context);
   requires context != \null && portIndex > 0 ==> \initialized(&context->numPorts);
   requires context != \null && 1 <= portIndex <= context->numPorts ==> \initialized(&context->ports);
   requires context != \null && 1 <= portIndex <= context->numPorts ==>
      \valid_read(context->ports + (0 .. portIndex-1));
   requires context != \null && 1 <= portIndex <= context->numPorts ==>
      \initialized(&context->ports[portIndex-1].notificationEnable);
   requires context != \null && 1 <= portIndex <= context->numPorts ==> \valid(notificationEnable);
   terminates \true;
   exits \false;
   behavior null_context:
      assumes context == \null;
      assigns \result \from indirect: context;
      ensures \result == ERROR_WRITE_FAILED;
   behavior zero_index:
      assumes context != \null && portIndex == 0;
      assigns \result \from indirect: context, indirect: portIndex;
      ensures \result == ERROR_INVALID_PORT;
   behavior high_index:
      assumes context != \null && portIndex > 0 && portIndex > context->numPorts;
      assigns \result \from indirect: context, indirect: portIndex, indirect: context->numPorts;
      ensures \result == ERROR_INVALID_PORT;
   behavior read:
      assumes context != \null && 1 <= portIndex <= context->numPorts;
      assigns *notificationEnable \from context->ports[portIndex-1].notificationEnable,
         indirect: context, indirect: notificationEnable, indirect: portIndex,
         indirect: context->ports, indirect: context->numPorts;
      assigns \result \from indirect: context, indirect: portIndex, indirect: context->numPorts;
      ensures \result == NO_ERROR;
      ensures \initialized(notificationEnable);
      ensures *notificationEnable == \old(context->ports[portIndex-1].notificationEnable);
   complete behaviors;
   disjoint behaviors;
#else
   terminates \true;
   exits \false;
   assigns \nothing;
   ensures \result == ERROR_READ_FAILED;
#endif
*/
error_t lldpMgmtGetNotificationEnable(LldpAgentContext *context,
   uint_t portIndex, bool_t *notificationEnable);

/*@
#if (LLDP_TX_MODE_SUPPORT == ENABLED)
   requires context != \null && mibBasicTlvsTxEnable != \null && portIndex > 0 ==> \valid_read(context);
   requires context != \null && mibBasicTlvsTxEnable != \null && portIndex > 0 ==> \initialized(&context->numPorts);
   requires context != \null && mibBasicTlvsTxEnable != \null && 1 <= portIndex <= context->numPorts ==>
      \initialized(&context->ports);
   requires context != \null && mibBasicTlvsTxEnable != \null && 1 <= portIndex <= context->numPorts ==>
      \valid_read(context->ports + (0 .. portIndex-1));
   requires context != \null && mibBasicTlvsTxEnable != \null && 1 <= portIndex <= context->numPorts ==>
      \initialized(&context->ports[portIndex-1].basicTlvFilter);
   requires context != \null && mibBasicTlvsTxEnable != \null && 1 <= portIndex <= context->numPorts ==> \valid(mibBasicTlvsTxEnable);
   terminates \true;
   exits \false;
   behavior invalid_pointer:
      assumes context == \null || mibBasicTlvsTxEnable == \null;
      assigns \result \from indirect: context, indirect: mibBasicTlvsTxEnable;
      ensures \result == ERROR_READ_FAILED;
   behavior zero_index:
      assumes context != \null && mibBasicTlvsTxEnable != \null && portIndex == 0;
      assigns \result \from indirect: context, indirect: mibBasicTlvsTxEnable, indirect: portIndex;
      ensures \result == ERROR_INVALID_PORT;
   behavior high_index:
      assumes context != \null && mibBasicTlvsTxEnable != \null && portIndex > 0 && portIndex > context->numPorts;
      assigns \result \from indirect: context, indirect: mibBasicTlvsTxEnable, indirect: portIndex,
         indirect: context->numPorts;
      ensures \result == ERROR_INVALID_PORT;
   behavior read:
      assumes context != \null && mibBasicTlvsTxEnable != \null && 1 <= portIndex <= context->numPorts;
      assigns *mibBasicTlvsTxEnable \from context->ports[portIndex-1].basicTlvFilter, indirect: context,
         indirect: mibBasicTlvsTxEnable, indirect: portIndex, indirect: context->ports,
         indirect: context->numPorts;
      assigns \result \from indirect: context, indirect: mibBasicTlvsTxEnable, indirect: portIndex,
         indirect: context->numPorts;
      ensures \result == NO_ERROR;
      ensures \initialized(mibBasicTlvsTxEnable);
      ensures *mibBasicTlvsTxEnable == \old(context->ports[portIndex-1].basicTlvFilter);
   complete behaviors;
   disjoint behaviors;
#else
   terminates \true;
   exits \false;
   assigns \nothing;
   ensures \result == ERROR_READ_FAILED;
#endif
*/
error_t lldpMgmtGetMibBasicTlvsTxEnable(LldpAgentContext *context,
   uint_t portIndex, uint8_t *mibBasicTlvsTxEnable);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \false;
   assigns ((char *)context)[..], ((char *)chassisIdSubtype)[..], ((char *)chassisId)[..], ((char *)chassisIdLen)[..];
*/
error_t lldpMgmtGetLocalChassisId(LldpAgentContext *context,
   LldpChassisIdSubtype *chassisIdSubtype, const uint8_t **chassisId,
   size_t *chassisIdLen);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \false;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t lldpMgmtGetLocalPortId(LldpAgentContext *context, uint_t portIndex,
   LldpPortIdSubtype *portIdSubtype, const uint8_t **portId,
   size_t *portIdLen);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \false;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t lldpMgmtGetLocalPortDesc(LldpAgentContext *context, uint_t portIndex,
   const char_t **portDesc, size_t *portDescLen);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \false;
   assigns ((char *)context)[..], ((char *)sysName)[..], ((char *)sysNameLen)[..];
*/
error_t lldpMgmtGetLocalSysName(LldpAgentContext *context,
   const char_t **sysName, size_t *sysNameLen);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \false;
   assigns ((char *)context)[..], ((char *)sysDesc)[..], ((char *)sysDescLen)[..];
*/
error_t lldpMgmtGetLocalSysDesc(LldpAgentContext *context,
   const char_t **sysDesc, size_t *sysDescLen);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t lldpMgmtGetLocalSysCap(LldpAgentContext *context,
   uint16_t *supportedCap, uint16_t *enabledCap);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \false;
   assigns ((char *)context)[..];
*/
int_t lldpMgmtFindLocalMgmtAddr(LldpAgentContext *context,
   uint8_t mgmtAddrSubtype, const uint8_t *mgmtAddr, size_t mgmtAddrLen);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t lldpMgmtGetLocalMgmtAddr(LldpAgentContext *context, uint_t index,
   LldpMgmtAddrSubtype *mgmtAddrSubtype, const uint8_t **mgmtAddr,
   size_t *mgmtAddrLen, LldpIfNumSubtype *ifNumSubtype, uint32_t *ifNum,
   const uint8_t **oid, size_t *oidLen);

/*@
   requires \valid_read(context);
   requires \initialized(&context->numNeighbors);
   requires context->numNeighbors > 0 ==> \initialized(&context->neighbors);
   requires context->numNeighbors > 0 ==> \valid_read(context->neighbors + (0 .. context->numNeighbors-1));
   requires \forall integer k; 0 <= k < context->numNeighbors ==> \initialized(&context->neighbors[k].rxInfo.length);
   requires \forall integer k; 0 <= k < context->numNeighbors && context->neighbors[k].rxInfo.length > 0 ==> \initialized(&context->neighbors[k].timeMark);
   requires \forall integer k; 0 <= k < context->numNeighbors && context->neighbors[k].rxInfo.length > 0 && context->neighbors[k].timeMark == timeMark ==> \initialized(&context->neighbors[k].portIndex);
   requires \forall integer k; 0 <= k < context->numNeighbors && context->neighbors[k].rxInfo.length > 0 && context->neighbors[k].timeMark == timeMark && context->neighbors[k].portIndex == portIndex ==> \initialized(&context->neighbors[k].index);
   terminates \true;
   exits \false;
   behavior empty:
      assumes context->numNeighbors == 0;
      assigns \result \from indirect:context,indirect:context->numNeighbors;
      ensures \result == \null;
   behavior search:
      assumes context->numNeighbors > 0;
      assigns \result \from context->neighbors,timeMark,portIndex,index,context->neighbors[0 .. context->numNeighbors-1].rxInfo.length,context->neighbors[0 .. context->numNeighbors-1].timeMark,context->neighbors[0 .. context->numNeighbors-1].portIndex,context->neighbors[0 .. context->numNeighbors-1].index,indirect:context,indirect:context->neighbors,indirect:context->numNeighbors,indirect:timeMark,indirect:portIndex,indirect:index,indirect:context->neighbors[0 .. context->numNeighbors-1].rxInfo.length,indirect:context->neighbors[0 .. context->numNeighbors-1].timeMark,indirect:context->neighbors[0 .. context->numNeighbors-1].portIndex,indirect:context->neighbors[0 .. context->numNeighbors-1].index;
      ensures (\forall integer k; 0 <= k < context->numNeighbors ==> !(context->neighbors[k].rxInfo.length > 0 && context->neighbors[k].timeMark == timeMark && context->neighbors[k].portIndex == portIndex && context->neighbors[k].index == index)) ==> \result == \null;
      ensures !(\forall integer k; 0 <= k < context->numNeighbors ==> !(context->neighbors[k].rxInfo.length > 0 && context->neighbors[k].timeMark == timeMark && context->neighbors[k].portIndex == portIndex && context->neighbors[k].index == index)) ==> (\exists integer k; 0 <= k < context->numNeighbors && (context->neighbors[k].rxInfo.length > 0 && context->neighbors[k].timeMark == timeMark && context->neighbors[k].portIndex == portIndex && context->neighbors[k].index == index) && (\forall integer j; 0 <= j < k ==> !(context->neighbors[j].rxInfo.length > 0 && context->neighbors[j].timeMark == timeMark && context->neighbors[j].portIndex == portIndex && context->neighbors[j].index == index)) && \result == &context->neighbors[k]);
   complete behaviors;
   disjoint behaviors;
*/
LldpNeighborEntry *lldpMgmtFindRemoteTableEntry(LldpAgentContext *context,
   uint32_t timeMark, uint_t portIndex, uint32_t index);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \false;
   assigns ((char *)entry)[..], ((char *)chassisIdSubtype)[..], ((char *)chassisId)[..], ((char *)chassisIdLen)[..];
*/
error_t lldpMgmtGetRemoteChassisId(LldpNeighborEntry *entry,
   LldpChassisIdSubtype *chassisIdSubtype, const uint8_t **chassisId,
   size_t *chassisIdLen);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \false;
   assigns ((char *)entry)[..], ((char *)portIdSubtype)[..], ((char *)portId)[..], ((char *)portIdLen)[..];
*/
error_t lldpMgmtGetRemotePortId(LldpNeighborEntry *entry,
   LldpPortIdSubtype *portIdSubtype, const uint8_t **portId,
   size_t *portIdLen);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \false;
   assigns ((char *)entry)[..], ((char *)portDesc)[..], ((char *)portDescLen)[..];
*/
error_t lldpMgmtGetRemotePortDesc(LldpNeighborEntry *entry,
   const char_t **portDesc, size_t *portDescLen);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \false;
   assigns ((char *)entry)[..], ((char *)sysName)[..], ((char *)sysNameLen)[..];
*/
error_t lldpMgmtGetRemoteSysName(LldpNeighborEntry *entry,
   const char_t **sysName, size_t *sysNameLen);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \false;
   assigns ((char *)entry)[..], ((char *)sysDesc)[..], ((char *)sysDescLen)[..];
*/
error_t lldpMgmtGetRemoteSysDesc(LldpNeighborEntry *entry,
   const char_t **sysDesc, size_t *sysDescLen);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t lldpMgmtGetRemoteSysCap(LldpNeighborEntry *entry,
   uint16_t *supportedCap, uint16_t *enabledCap);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \false;
   assigns ((char *)entry)[..];
*/
int_t lldpMgmtFindRemoteMgmtAddr(LldpNeighborEntry *entry,
   uint8_t mgmtAddrSubtype, const uint8_t *mgmtAddr, size_t mgmtAddrLen);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t lldpMgmtGetRemoteMgmtAddr(LldpNeighborEntry *entry, uint_t index,
   LldpMgmtAddrSubtype *mgmtAddrSubtype, const uint8_t **mgmtAddr,
   size_t *mgmtAddrLen, LldpIfNumSubtype *ifNumSubtype, uint32_t *ifNum,
   const uint8_t **oid, size_t *oidLen);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \false;
   assigns ((char *)entry)[..], ((char *)info)[..], ((char *)infoLen)[..];
*/
error_t lldpMgmtGetRemoteUnknownTlv(LldpNeighborEntry *entry,
   uint8_t type, uint_t index, const uint8_t **info, size_t *infoLen);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \false;
   assigns ((char *)entry)[..], ((char *)info)[..], ((char *)infoLen)[..];
*/
error_t lldpMgmtGetRemoteOrgDefInfo(LldpNeighborEntry *entry,
   uint32_t oui, uint8_t subtype, uint_t index, const uint8_t **info,
   size_t *infoLen);

/*@
#if (LLDP_TX_MODE_SUPPORT == ENABLED)
   requires context != \null && statsFramesOutTotal != \null && portIndex > 0 ==> \valid_read(context);
   requires context != \null && statsFramesOutTotal != \null && portIndex > 0 ==> \initialized(&context->numPorts);
   requires context != \null && statsFramesOutTotal != \null && 1 <= portIndex <= context->numPorts ==>
      \initialized(&context->ports);
   requires context != \null && statsFramesOutTotal != \null && 1 <= portIndex <= context->numPorts ==>
      \valid_read(context->ports + (0 .. portIndex-1));
   requires context != \null && statsFramesOutTotal != \null && 1 <= portIndex <= context->numPorts ==>
      \initialized(&context->ports[portIndex-1].statsFramesOutTotal);
   requires context != \null && statsFramesOutTotal != \null && 1 <= portIndex <= context->numPorts ==> \valid(statsFramesOutTotal);
   terminates \true;
   exits \false;
   behavior invalid_pointer:
      assumes context == \null || statsFramesOutTotal == \null;
      assigns \result \from indirect: context, indirect: statsFramesOutTotal;
      ensures \result == ERROR_READ_FAILED;
   behavior zero_index:
      assumes context != \null && statsFramesOutTotal != \null && portIndex == 0;
      assigns \result \from indirect: context, indirect: statsFramesOutTotal, indirect: portIndex;
      ensures \result == ERROR_INVALID_PORT;
   behavior high_index:
      assumes context != \null && statsFramesOutTotal != \null && portIndex > 0 && portIndex > context->numPorts;
      assigns \result \from indirect: context, indirect: statsFramesOutTotal, indirect: portIndex,
         indirect: context->numPorts;
      ensures \result == ERROR_INVALID_PORT;
   behavior read:
      assumes context != \null && statsFramesOutTotal != \null && 1 <= portIndex <= context->numPorts;
      assigns *statsFramesOutTotal \from context->ports[portIndex-1].statsFramesOutTotal, indirect: context,
         indirect: statsFramesOutTotal, indirect: portIndex, indirect: context->ports,
         indirect: context->numPorts;
      assigns \result \from indirect: context, indirect: statsFramesOutTotal, indirect: portIndex,
         indirect: context->numPorts;
      ensures \result == NO_ERROR;
      ensures \initialized(statsFramesOutTotal);
      ensures *statsFramesOutTotal == \old(context->ports[portIndex-1].statsFramesOutTotal);
   complete behaviors;
   disjoint behaviors;
#else
   terminates \true;
   exits \false;
   assigns \nothing;
   ensures \result == ERROR_READ_FAILED;
#endif
*/
error_t lldpMgmtGetStatsFramesOutTotal(LldpAgentContext *context,
   uint_t portIndex, uint32_t *statsFramesOutTotal);

/*@
#if (LLDP_RX_MODE_SUPPORT == ENABLED)
   requires context != \null && statsFramesDiscardedTotal != \null && portIndex > 0 ==> \valid_read(context);
   requires context != \null && statsFramesDiscardedTotal != \null && portIndex > 0 ==> \initialized(&context->numPorts);
   requires context != \null && statsFramesDiscardedTotal != \null && 1 <= portIndex <= context->numPorts ==>
      \initialized(&context->ports);
   requires context != \null && statsFramesDiscardedTotal != \null && 1 <= portIndex <= context->numPorts ==>
      \valid_read(context->ports + (0 .. portIndex-1));
   requires context != \null && statsFramesDiscardedTotal != \null && 1 <= portIndex <= context->numPorts ==>
      \initialized(&context->ports[portIndex-1].statsFramesDiscardedTotal);
   requires context != \null && statsFramesDiscardedTotal != \null && 1 <= portIndex <= context->numPorts ==> \valid(statsFramesDiscardedTotal);
   terminates \true;
   exits \false;
   behavior invalid_pointer:
      assumes context == \null || statsFramesDiscardedTotal == \null;
      assigns \result \from indirect: context, indirect: statsFramesDiscardedTotal;
      ensures \result == ERROR_READ_FAILED;
   behavior zero_index:
      assumes context != \null && statsFramesDiscardedTotal != \null && portIndex == 0;
      assigns \result \from indirect: context, indirect: statsFramesDiscardedTotal, indirect: portIndex;
      ensures \result == ERROR_INVALID_PORT;
   behavior high_index:
      assumes context != \null && statsFramesDiscardedTotal != \null && portIndex > 0 && portIndex > context->numPorts;
      assigns \result \from indirect: context, indirect: statsFramesDiscardedTotal, indirect: portIndex,
         indirect: context->numPorts;
      ensures \result == ERROR_INVALID_PORT;
   behavior read:
      assumes context != \null && statsFramesDiscardedTotal != \null && 1 <= portIndex <= context->numPorts;
      assigns *statsFramesDiscardedTotal \from context->ports[portIndex-1].statsFramesDiscardedTotal, indirect: context,
         indirect: statsFramesDiscardedTotal, indirect: portIndex, indirect: context->ports,
         indirect: context->numPorts;
      assigns \result \from indirect: context, indirect: statsFramesDiscardedTotal, indirect: portIndex,
         indirect: context->numPorts;
      ensures \result == NO_ERROR;
      ensures \initialized(statsFramesDiscardedTotal);
      ensures *statsFramesDiscardedTotal == \old(context->ports[portIndex-1].statsFramesDiscardedTotal);
   complete behaviors;
   disjoint behaviors;
#else
   terminates \true;
   exits \false;
   assigns \nothing;
   ensures \result == ERROR_READ_FAILED;
#endif
*/
error_t lldpMgmtGetStatsFramesDiscardedTotal(LldpAgentContext *context,
   uint_t portIndex, uint32_t *statsFramesDiscardedTotal);

/*@
#if (LLDP_RX_MODE_SUPPORT == ENABLED)
   requires context != \null && statsFramesInErrorsTotal != \null && portIndex > 0 ==> \valid_read(context);
   requires context != \null && statsFramesInErrorsTotal != \null && portIndex > 0 ==> \initialized(&context->numPorts);
   requires context != \null && statsFramesInErrorsTotal != \null && 1 <= portIndex <= context->numPorts ==>
      \initialized(&context->ports);
   requires context != \null && statsFramesInErrorsTotal != \null && 1 <= portIndex <= context->numPorts ==>
      \valid_read(context->ports + (0 .. portIndex-1));
   requires context != \null && statsFramesInErrorsTotal != \null && 1 <= portIndex <= context->numPorts ==>
      \initialized(&context->ports[portIndex-1].statsFramesInErrorsTotal);
   requires context != \null && statsFramesInErrorsTotal != \null && 1 <= portIndex <= context->numPorts ==> \valid(statsFramesInErrorsTotal);
   terminates \true;
   exits \false;
   behavior invalid_pointer:
      assumes context == \null || statsFramesInErrorsTotal == \null;
      assigns \result \from indirect: context, indirect: statsFramesInErrorsTotal;
      ensures \result == ERROR_READ_FAILED;
   behavior zero_index:
      assumes context != \null && statsFramesInErrorsTotal != \null && portIndex == 0;
      assigns \result \from indirect: context, indirect: statsFramesInErrorsTotal, indirect: portIndex;
      ensures \result == ERROR_INVALID_PORT;
   behavior high_index:
      assumes context != \null && statsFramesInErrorsTotal != \null && portIndex > 0 && portIndex > context->numPorts;
      assigns \result \from indirect: context, indirect: statsFramesInErrorsTotal, indirect: portIndex,
         indirect: context->numPorts;
      ensures \result == ERROR_INVALID_PORT;
   behavior read:
      assumes context != \null && statsFramesInErrorsTotal != \null && 1 <= portIndex <= context->numPorts;
      assigns *statsFramesInErrorsTotal \from context->ports[portIndex-1].statsFramesInErrorsTotal, indirect: context,
         indirect: statsFramesInErrorsTotal, indirect: portIndex, indirect: context->ports,
         indirect: context->numPorts;
      assigns \result \from indirect: context, indirect: statsFramesInErrorsTotal, indirect: portIndex,
         indirect: context->numPorts;
      ensures \result == NO_ERROR;
      ensures \initialized(statsFramesInErrorsTotal);
      ensures *statsFramesInErrorsTotal == \old(context->ports[portIndex-1].statsFramesInErrorsTotal);
   complete behaviors;
   disjoint behaviors;
#else
   terminates \true;
   exits \false;
   assigns \nothing;
   ensures \result == ERROR_READ_FAILED;
#endif
*/
error_t lldpMgmtGetStatsFramesInErrorsTotal(LldpAgentContext *context,
   uint_t portIndex, uint32_t *statsFramesInErrorsTotal);

/*@
#if (LLDP_RX_MODE_SUPPORT == ENABLED)
   requires context != \null && statsFramesInTotal != \null && portIndex > 0 ==> \valid_read(context);
   requires context != \null && statsFramesInTotal != \null && portIndex > 0 ==> \initialized(&context->numPorts);
   requires context != \null && statsFramesInTotal != \null && 1 <= portIndex <= context->numPorts ==>
      \initialized(&context->ports);
   requires context != \null && statsFramesInTotal != \null && 1 <= portIndex <= context->numPorts ==>
      \valid_read(context->ports + (0 .. portIndex-1));
   requires context != \null && statsFramesInTotal != \null && 1 <= portIndex <= context->numPorts ==>
      \initialized(&context->ports[portIndex-1].statsFramesInTotal);
   requires context != \null && statsFramesInTotal != \null && 1 <= portIndex <= context->numPorts ==> \valid(statsFramesInTotal);
   terminates \true;
   exits \false;
   behavior invalid_pointer:
      assumes context == \null || statsFramesInTotal == \null;
      assigns \result \from indirect: context, indirect: statsFramesInTotal;
      ensures \result == ERROR_READ_FAILED;
   behavior zero_index:
      assumes context != \null && statsFramesInTotal != \null && portIndex == 0;
      assigns \result \from indirect: context, indirect: statsFramesInTotal, indirect: portIndex;
      ensures \result == ERROR_INVALID_PORT;
   behavior high_index:
      assumes context != \null && statsFramesInTotal != \null && portIndex > 0 && portIndex > context->numPorts;
      assigns \result \from indirect: context, indirect: statsFramesInTotal, indirect: portIndex,
         indirect: context->numPorts;
      ensures \result == ERROR_INVALID_PORT;
   behavior read:
      assumes context != \null && statsFramesInTotal != \null && 1 <= portIndex <= context->numPorts;
      assigns *statsFramesInTotal \from context->ports[portIndex-1].statsFramesInTotal, indirect: context,
         indirect: statsFramesInTotal, indirect: portIndex, indirect: context->ports,
         indirect: context->numPorts;
      assigns \result \from indirect: context, indirect: statsFramesInTotal, indirect: portIndex,
         indirect: context->numPorts;
      ensures \result == NO_ERROR;
      ensures \initialized(statsFramesInTotal);
      ensures *statsFramesInTotal == \old(context->ports[portIndex-1].statsFramesInTotal);
   complete behaviors;
   disjoint behaviors;
#else
   terminates \true;
   exits \false;
   assigns \nothing;
   ensures \result == ERROR_READ_FAILED;
#endif
*/
error_t lldpMgmtGetStatsFramesInTotal(LldpAgentContext *context,
   uint_t portIndex, uint32_t *statsFramesInTotal);

/*@
#if (LLDP_RX_MODE_SUPPORT == ENABLED)
   requires context != \null && statsTLVsDiscardedTotal != \null && portIndex > 0 ==> \valid_read(context);
   requires context != \null && statsTLVsDiscardedTotal != \null && portIndex > 0 ==> \initialized(&context->numPorts);
   requires context != \null && statsTLVsDiscardedTotal != \null && 1 <= portIndex <= context->numPorts ==>
      \initialized(&context->ports);
   requires context != \null && statsTLVsDiscardedTotal != \null && 1 <= portIndex <= context->numPorts ==>
      \valid_read(context->ports + (0 .. portIndex-1));
   requires context != \null && statsTLVsDiscardedTotal != \null && 1 <= portIndex <= context->numPorts ==>
      \initialized(&context->ports[portIndex-1].statsTLVsDiscardedTotal);
   requires context != \null && statsTLVsDiscardedTotal != \null && 1 <= portIndex <= context->numPorts ==> \valid(statsTLVsDiscardedTotal);
   terminates \true;
   exits \false;
   behavior invalid_pointer:
      assumes context == \null || statsTLVsDiscardedTotal == \null;
      assigns \result \from indirect: context, indirect: statsTLVsDiscardedTotal;
      ensures \result == ERROR_READ_FAILED;
   behavior zero_index:
      assumes context != \null && statsTLVsDiscardedTotal != \null && portIndex == 0;
      assigns \result \from indirect: context, indirect: statsTLVsDiscardedTotal, indirect: portIndex;
      ensures \result == ERROR_INVALID_PORT;
   behavior high_index:
      assumes context != \null && statsTLVsDiscardedTotal != \null && portIndex > 0 && portIndex > context->numPorts;
      assigns \result \from indirect: context, indirect: statsTLVsDiscardedTotal, indirect: portIndex,
         indirect: context->numPorts;
      ensures \result == ERROR_INVALID_PORT;
   behavior read:
      assumes context != \null && statsTLVsDiscardedTotal != \null && 1 <= portIndex <= context->numPorts;
      assigns *statsTLVsDiscardedTotal \from context->ports[portIndex-1].statsTLVsDiscardedTotal, indirect: context,
         indirect: statsTLVsDiscardedTotal, indirect: portIndex, indirect: context->ports,
         indirect: context->numPorts;
      assigns \result \from indirect: context, indirect: statsTLVsDiscardedTotal, indirect: portIndex,
         indirect: context->numPorts;
      ensures \result == NO_ERROR;
      ensures \initialized(statsTLVsDiscardedTotal);
      ensures *statsTLVsDiscardedTotal == \old(context->ports[portIndex-1].statsTLVsDiscardedTotal);
   complete behaviors;
   disjoint behaviors;
#else
   terminates \true;
   exits \false;
   assigns \nothing;
   ensures \result == ERROR_READ_FAILED;
#endif
*/
error_t lldpMgmtGetStatsTLVsDiscardedTotal(LldpAgentContext *context,
   uint_t portIndex, uint32_t *statsTLVsDiscardedTotal);

/*@
#if (LLDP_RX_MODE_SUPPORT == ENABLED)
   requires context != \null && statsTLVsUnrecognizedTotal != \null && portIndex > 0 ==> \valid_read(context);
   requires context != \null && statsTLVsUnrecognizedTotal != \null && portIndex > 0 ==> \initialized(&context->numPorts);
   requires context != \null && statsTLVsUnrecognizedTotal != \null && 1 <= portIndex <= context->numPorts ==>
      \initialized(&context->ports);
   requires context != \null && statsTLVsUnrecognizedTotal != \null && 1 <= portIndex <= context->numPorts ==>
      \valid_read(context->ports + (0 .. portIndex-1));
   requires context != \null && statsTLVsUnrecognizedTotal != \null && 1 <= portIndex <= context->numPorts ==>
      \initialized(&context->ports[portIndex-1].statsTLVsUnrecognizedTotal);
   requires context != \null && statsTLVsUnrecognizedTotal != \null && 1 <= portIndex <= context->numPorts ==> \valid(statsTLVsUnrecognizedTotal);
   terminates \true;
   exits \false;
   behavior invalid_pointer:
      assumes context == \null || statsTLVsUnrecognizedTotal == \null;
      assigns \result \from indirect: context, indirect: statsTLVsUnrecognizedTotal;
      ensures \result == ERROR_READ_FAILED;
   behavior zero_index:
      assumes context != \null && statsTLVsUnrecognizedTotal != \null && portIndex == 0;
      assigns \result \from indirect: context, indirect: statsTLVsUnrecognizedTotal, indirect: portIndex;
      ensures \result == ERROR_INVALID_PORT;
   behavior high_index:
      assumes context != \null && statsTLVsUnrecognizedTotal != \null && portIndex > 0 && portIndex > context->numPorts;
      assigns \result \from indirect: context, indirect: statsTLVsUnrecognizedTotal, indirect: portIndex,
         indirect: context->numPorts;
      ensures \result == ERROR_INVALID_PORT;
   behavior read:
      assumes context != \null && statsTLVsUnrecognizedTotal != \null && 1 <= portIndex <= context->numPorts;
      assigns *statsTLVsUnrecognizedTotal \from context->ports[portIndex-1].statsTLVsUnrecognizedTotal, indirect: context,
         indirect: statsTLVsUnrecognizedTotal, indirect: portIndex, indirect: context->ports,
         indirect: context->numPorts;
      assigns \result \from indirect: context, indirect: statsTLVsUnrecognizedTotal, indirect: portIndex,
         indirect: context->numPorts;
      ensures \result == NO_ERROR;
      ensures \initialized(statsTLVsUnrecognizedTotal);
      ensures *statsTLVsUnrecognizedTotal == \old(context->ports[portIndex-1].statsTLVsUnrecognizedTotal);
   complete behaviors;
   disjoint behaviors;
#else
   terminates \true;
   exits \false;
   assigns \nothing;
   ensures \result == ERROR_READ_FAILED;
#endif
*/
error_t lldpMgmtGetStatsTLVsUnrecognizedTotal(LldpAgentContext *context,
   uint_t portIndex, uint32_t *statsTLVsUnrecognizedTotal);

/*@
#if (LLDP_RX_MODE_SUPPORT == ENABLED)
   requires context != \null && statsAgeoutsTotal != \null && portIndex > 0 ==> \valid_read(context);
   requires context != \null && statsAgeoutsTotal != \null && portIndex > 0 ==> \initialized(&context->numPorts);
   requires context != \null && statsAgeoutsTotal != \null && 1 <= portIndex <= context->numPorts ==>
      \initialized(&context->ports);
   requires context != \null && statsAgeoutsTotal != \null && 1 <= portIndex <= context->numPorts ==>
      \valid_read(context->ports + (0 .. portIndex-1));
   requires context != \null && statsAgeoutsTotal != \null && 1 <= portIndex <= context->numPorts ==>
      \initialized(&context->ports[portIndex-1].statsAgeoutsTotal);
   requires context != \null && statsAgeoutsTotal != \null && 1 <= portIndex <= context->numPorts ==> \valid(statsAgeoutsTotal);
   terminates \true;
   exits \false;
   behavior invalid_pointer:
      assumes context == \null || statsAgeoutsTotal == \null;
      assigns \result \from indirect: context, indirect: statsAgeoutsTotal;
      ensures \result == ERROR_READ_FAILED;
   behavior zero_index:
      assumes context != \null && statsAgeoutsTotal != \null && portIndex == 0;
      assigns \result \from indirect: context, indirect: statsAgeoutsTotal, indirect: portIndex;
      ensures \result == ERROR_INVALID_PORT;
   behavior high_index:
      assumes context != \null && statsAgeoutsTotal != \null && portIndex > 0 && portIndex > context->numPorts;
      assigns \result \from indirect: context, indirect: statsAgeoutsTotal, indirect: portIndex,
         indirect: context->numPorts;
      ensures \result == ERROR_INVALID_PORT;
   behavior read:
      assumes context != \null && statsAgeoutsTotal != \null && 1 <= portIndex <= context->numPorts;
      assigns *statsAgeoutsTotal \from context->ports[portIndex-1].statsAgeoutsTotal, indirect: context,
         indirect: statsAgeoutsTotal, indirect: portIndex, indirect: context->ports,
         indirect: context->numPorts;
      assigns \result \from indirect: context, indirect: statsAgeoutsTotal, indirect: portIndex,
         indirect: context->numPorts;
      ensures \result == NO_ERROR;
      ensures \initialized(statsAgeoutsTotal);
      ensures *statsAgeoutsTotal == \old(context->ports[portIndex-1].statsAgeoutsTotal);
   complete behaviors;
   disjoint behaviors;
#else
   terminates \true;
   exits \false;
   assigns \nothing;
   ensures \result == ERROR_READ_FAILED;
#endif
*/
error_t lldpMgmtGetStatsAgeoutsTotal(LldpAgentContext *context,
   uint_t portIndex, uint32_t *statsAgeoutsTotal);

/*@
#if (LLDP_RX_MODE_SUPPORT == ENABLED)
   requires context != \null && statsRemTablesLastChangeTime != \null ==> \valid_read(context);
   requires context != \null && statsRemTablesLastChangeTime != \null ==> \valid(statsRemTablesLastChangeTime);
   requires context != \null && statsRemTablesLastChangeTime != \null ==> \initialized(&context->statsRemTablesLastChangeTime);
   terminates \true;
   exits \false;
   behavior invalid:
      assumes context == \null || statsRemTablesLastChangeTime == \null;
      assigns \result \from indirect: context, indirect: statsRemTablesLastChangeTime;
      ensures \result == ERROR_READ_FAILED;
   behavior read:
      assumes context != \null && statsRemTablesLastChangeTime != \null;
      assigns *statsRemTablesLastChangeTime \from context->statsRemTablesLastChangeTime, indirect: context, indirect: statsRemTablesLastChangeTime;
      assigns \result \from indirect: context, indirect: statsRemTablesLastChangeTime;
      ensures \result == NO_ERROR;
      ensures \initialized(statsRemTablesLastChangeTime);
      ensures *statsRemTablesLastChangeTime == \old(context->statsRemTablesLastChangeTime);
   complete behaviors;
   disjoint behaviors;
#else
   terminates \true;
   exits \false;
   assigns \nothing;
   ensures \result == ERROR_READ_FAILED;
#endif
*/
error_t lldpMgmtGetStatsRemTablesLastChangeTime(LldpAgentContext *context,
   uint32_t *statsRemTablesLastChangeTime);

/*@
#if (LLDP_RX_MODE_SUPPORT == ENABLED)
   requires context != \null && statsRemTablesInserts != \null ==> \valid_read(context);
   requires context != \null && statsRemTablesInserts != \null ==> \valid(statsRemTablesInserts);
   requires context != \null && statsRemTablesInserts != \null ==> \initialized(&context->statsRemTablesInserts);
   terminates \true;
   exits \false;
   behavior invalid:
      assumes context == \null || statsRemTablesInserts == \null;
      assigns \result \from indirect: context, indirect: statsRemTablesInserts;
      ensures \result == ERROR_READ_FAILED;
   behavior read:
      assumes context != \null && statsRemTablesInserts != \null;
      assigns *statsRemTablesInserts \from context->statsRemTablesInserts, indirect: context, indirect: statsRemTablesInserts;
      assigns \result \from indirect: context, indirect: statsRemTablesInserts;
      ensures \result == NO_ERROR;
      ensures \initialized(statsRemTablesInserts);
      ensures *statsRemTablesInserts == \old(context->statsRemTablesInserts);
   complete behaviors;
   disjoint behaviors;
#else
   terminates \true;
   exits \false;
   assigns \nothing;
   ensures \result == ERROR_READ_FAILED;
#endif
*/
error_t lldpMgmtGetStatsRemTablesInserts(LldpAgentContext *context,
   uint32_t *statsRemTablesInserts);

/*@
#if (LLDP_RX_MODE_SUPPORT == ENABLED)
   requires context != \null && statsRemTablesDeletes != \null ==> \valid_read(context);
   requires context != \null && statsRemTablesDeletes != \null ==> \valid(statsRemTablesDeletes);
   requires context != \null && statsRemTablesDeletes != \null ==> \initialized(&context->statsRemTablesDeletes);
   terminates \true;
   exits \false;
   behavior invalid:
      assumes context == \null || statsRemTablesDeletes == \null;
      assigns \result \from indirect: context, indirect: statsRemTablesDeletes;
      ensures \result == ERROR_READ_FAILED;
   behavior read:
      assumes context != \null && statsRemTablesDeletes != \null;
      assigns *statsRemTablesDeletes \from context->statsRemTablesDeletes, indirect: context, indirect: statsRemTablesDeletes;
      assigns \result \from indirect: context, indirect: statsRemTablesDeletes;
      ensures \result == NO_ERROR;
      ensures \initialized(statsRemTablesDeletes);
      ensures *statsRemTablesDeletes == \old(context->statsRemTablesDeletes);
   complete behaviors;
   disjoint behaviors;
#else
   terminates \true;
   exits \false;
   assigns \nothing;
   ensures \result == ERROR_READ_FAILED;
#endif
*/
error_t lldpMgmtGetStatsRemTablesDeletes(LldpAgentContext *context,
   uint32_t *statsRemTablesDeletes);

/*@
#if (LLDP_RX_MODE_SUPPORT == ENABLED)
   requires context != \null && statsRemTablesDrops != \null ==> \valid_read(context);
   requires context != \null && statsRemTablesDrops != \null ==> \valid(statsRemTablesDrops);
   requires context != \null && statsRemTablesDrops != \null ==> \initialized(&context->statsRemTablesDrops);
   terminates \true;
   exits \false;
   behavior invalid:
      assumes context == \null || statsRemTablesDrops == \null;
      assigns \result \from indirect: context, indirect: statsRemTablesDrops;
      ensures \result == ERROR_READ_FAILED;
   behavior read:
      assumes context != \null && statsRemTablesDrops != \null;
      assigns *statsRemTablesDrops \from context->statsRemTablesDrops, indirect: context, indirect: statsRemTablesDrops;
      assigns \result \from indirect: context, indirect: statsRemTablesDrops;
      ensures \result == NO_ERROR;
      ensures \initialized(statsRemTablesDrops);
      ensures *statsRemTablesDrops == \old(context->statsRemTablesDrops);
   complete behaviors;
   disjoint behaviors;
#else
   terminates \true;
   exits \false;
   assigns \nothing;
   ensures \result == ERROR_READ_FAILED;
#endif
*/
error_t lldpMgmtGetStatsRemTablesDrops(LldpAgentContext *context,
   uint32_t *statsRemTablesDrops);

/*@
#if (LLDP_RX_MODE_SUPPORT == ENABLED)
   requires context != \null && statsRemTablesAgeouts != \null ==> \valid_read(context);
   requires context != \null && statsRemTablesAgeouts != \null ==> \valid(statsRemTablesAgeouts);
   requires context != \null && statsRemTablesAgeouts != \null ==> \initialized(&context->statsRemTablesAgeouts);
   terminates \true;
   exits \false;
   behavior invalid:
      assumes context == \null || statsRemTablesAgeouts == \null;
      assigns \result \from indirect: context, indirect: statsRemTablesAgeouts;
      ensures \result == ERROR_READ_FAILED;
   behavior read:
      assumes context != \null && statsRemTablesAgeouts != \null;
      assigns *statsRemTablesAgeouts \from context->statsRemTablesAgeouts, indirect: context, indirect: statsRemTablesAgeouts;
      assigns \result \from indirect: context, indirect: statsRemTablesAgeouts;
      ensures \result == NO_ERROR;
      ensures \initialized(statsRemTablesAgeouts);
      ensures *statsRemTablesAgeouts == \old(context->statsRemTablesAgeouts);
   complete behaviors;
   disjoint behaviors;
#else
   terminates \true;
   exits \false;
   assigns \nothing;
   ensures \result == ERROR_READ_FAILED;
#endif
*/
error_t lldpMgmtGetStatsRemTablesAgeouts(LldpAgentContext *context,
   uint32_t *statsRemTablesAgeouts);

//C++ guard
#ifdef __cplusplus
}
#endif

#endif
