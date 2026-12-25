/**
 * @file mib2_impl.h
 * @brief MIB-II module implementation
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

#ifndef _MIB2_IMPL_H
#define _MIB2_IMPL_H

//Dependencies
#include "core/net.h"
#include "mibs/mib2_module.h"

//C++ guard
#ifdef __cplusplus
extern "C" {
#endif

//MIB-II related functions
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t mib2Init(void);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \true;
   exits \false;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void mib2InitSysGroup(Mib2SysGroup *sysGroup);
/*@
   requires \valid(ipGroup);
   terminates \true;
   exits \false;
   assigns ipGroup->ipForwarding \from indirect:ipGroup;
   assigns ipGroup->ipDefaultTTL \from indirect:ipGroup;
   assigns ipGroup->ipReasmTimeout \from indirect:ipGroup;
   ensures ipGroup->ipForwarding == MIB2_IP_FORWARDING_DISABLED;
   ensures \initialized(&ipGroup->ipForwarding);
   ensures ipGroup->ipDefaultTTL == IPV4_DEFAULT_TTL;
   ensures \initialized(&ipGroup->ipDefaultTTL);
   ensures ipGroup->ipReasmTimeout == IPV4_FRAG_TIME_TO_LIVE / 1000;
   ensures \initialized(&ipGroup->ipReasmTimeout);
*/
void mib2InitIpGroup(Mib2IpGroup *ipGroup);
/*@
   requires \valid(tcpGroup);
   terminates \true;
   exits \false;
   assigns tcpGroup->tcpRtoAlgorithm \from indirect:tcpGroup;
   assigns tcpGroup->tcpRtoMin \from indirect:tcpGroup;
   assigns tcpGroup->tcpRtoMax \from indirect:tcpGroup;
   assigns tcpGroup->tcpMaxConn \from indirect:tcpGroup;
   ensures tcpGroup->tcpRtoAlgorithm == MIB2_TCP_RTO_ALGORITHM_VANJ;
   ensures \initialized(&tcpGroup->tcpRtoAlgorithm);
   ensures tcpGroup->tcpRtoMin == TCP_MIN_RTO;
   ensures \initialized(&tcpGroup->tcpRtoMin);
   ensures tcpGroup->tcpRtoMax == TCP_MAX_RTO;
   ensures \initialized(&tcpGroup->tcpRtoMax);
   ensures tcpGroup->tcpMaxConn == SOCKET_MAX_COUNT;
   ensures \initialized(&tcpGroup->tcpMaxConn);
*/
void mib2InitTcpGroup(Mib2TcpGroup *tcpGroup);
/*@
   requires \valid(snmpGroup);
   terminates \true;
   exits \false;
   assigns snmpGroup->snmpEnableAuthenTraps \from indirect:snmpGroup;
   ensures snmpGroup->snmpEnableAuthenTraps == MIB2_AUTHEN_TRAPS_DISABLED;
   ensures \initialized(&snmpGroup->snmpEnableAuthenTraps);
*/
void mib2InitSnmpGroup(Mib2SnmpGroup *snmpGroup);

//C++ guard
#ifdef __cplusplus
}
#endif

#endif
