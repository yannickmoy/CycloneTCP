/**
 * @file auto_ip_misc.h
 * @brief Helper functions for Auto-IP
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

#ifndef _AUTO_IP_MISC_H
#define _AUTO_IP_MISC_H

//Dependencies
#include "core/net.h"
#include "ipv4/auto_ip.h"

//C++ guard
#ifdef __cplusplus
extern "C" {
#endif

//Auto-IP related functions
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void autoIpTick(AutoIpContext *context);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void autoIpLinkChangeEvent(AutoIpContext *context);

/*@
   requires \valid(context);
   requires \initialized(&context->stateChangeEvent);
#ifdef FRAMAC_AUTO_IP_CALLBACK_MODEL
   //The application callback body is unavailable. This named external target
   //represents the explicitly assumed contract in the proof model: normal
   //return, no allocation/free, and writes confined to context->state. Binding
   //the pointer lets WP use that contract; it does not prove that arbitrary
   //application callbacks satisfy it. Callers must establish this restriction.
   requires context->stateChangeEvent == \null ||
      context->stateChangeEvent == proofAutoIpStateChangeCallback;
#else
   requires context->stateChangeEvent == \null ||
      \valid_function(context->stateChangeEvent);
#endif
   requires context->stateChangeEvent == \null ||
      \initialized(&context->netContext);
   requires context->stateChangeEvent == \null ||
      \valid(context->netContext);
   requires context->stateChangeEvent == \null ||
      \initialized(&context->interface);
   requires context->stateChangeEvent == \null || context->interface == \null ||
      \object_pointer(context->interface);
#if defined(_OS_PORT_NONE_H) && !defined(__linux__) && !defined(__FreeBSD__) && !defined(_WIN32)
   requires \initialized(&systemTicks);
   requires \separated(context + (..), &systemTicks);
   //The no-RTOS clock and locks have no write effects in this configuration.
#ifdef FRAMAC_AUTO_IP_CALLBACK_MODEL
   terminates \true;
#else
   terminates context->stateChangeEvent == \null;
#endif
   behavior no_callback:
      assumes context->stateChangeEvent == \null;
      exits \false;
      assigns context->timestamp, context->timeout, context->retransmitCount,
         context->state \from systemTicks, newState, delay, indirect:context;
      ensures context->timeout == delay;
      ensures context->retransmitCount == 0;
      ensures context->state == newState;
      ensures \initialized(&context->timestamp);
   behavior callback:
      assumes context->stateChangeEvent != \null;
#ifdef FRAMAC_AUTO_IP_CALLBACK_MODEL
      exits \false;
      assigns context->timestamp, context->timeout, context->retransmitCount,
         context->state;
      ensures context->timeout == delay;
      ensures context->retransmitCount == 0;
      ensures \initialized(&context->timestamp);
#else
      exits \true;
      //Callback effects are unspecified. In particular, its return must leave
      //context alive and its netContext field initialized, with a valid target
      //for the subsequent netLock.
#endif
   complete behaviors;
   disjoint behaviors;
#else
   terminates \false;
   exits \true;
#endif
*/
void autoIpChangeState(AutoIpContext *context, AutoIpState newState,
   systime_t delay);

/*@
   requires \valid(context);
   requires \initialized(&context->netContext);
   requires \valid(context->netContext);
   requires \initialized(context->netContext->randState.s + (0 .. 35));
   requires \initialized(&context->netContext->entropy);
   terminates \true;
   exits \false;
   assigns context->linkLocalAddr, context->netContext->randState.s[0 .. 35]
      \from context->netContext->randState.s[0 .. 35], context->netContext->entropy,
         indirect:context, indirect:context->netContext;
   ensures \initialized(&context->linkLocalAddr);
   ensures \initialized(\old(context->netContext)->randState.s + (0 .. 35));
   ensures NTOHL(AUTO_IP_ADDR_MIN) <= NTOHL(context->linkLocalAddr) <= NTOHL(AUTO_IP_ADDR_MAX);
*/
void autoIpGenerateAddr(AutoIpContext *context);

void autoIpResetConfig(AutoIpContext *context);
void autoIpDumpConfig(AutoIpContext *context);

//C++ guard
#ifdef __cplusplus
}
#endif

#endif
