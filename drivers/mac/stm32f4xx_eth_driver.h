/**
 * @file stm32f4xx_eth_driver.h
 * @brief STM32F4 Ethernet MAC driver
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

#ifndef _STM32F4XX_ETH_DRIVER_H
#define _STM32F4XX_ETH_DRIVER_H

//Dependencies
#include "core/nic.h"

//Number of TX buffers
#ifndef STM32F4XX_ETH_TX_BUFFER_COUNT
   #define STM32F4XX_ETH_TX_BUFFER_COUNT 3
#elif (STM32F4XX_ETH_TX_BUFFER_COUNT < 1)
   #error STM32F4XX_ETH_TX_BUFFER_COUNT parameter is not valid
#endif

//TX buffer size
#ifndef STM32F4XX_ETH_TX_BUFFER_SIZE
   #define STM32F4XX_ETH_TX_BUFFER_SIZE 1536
#elif (STM32F4XX_ETH_TX_BUFFER_SIZE != 1536)
   #error STM32F4XX_ETH_TX_BUFFER_SIZE parameter is not valid
#endif

//Number of RX buffers
#ifndef STM32F4XX_ETH_RX_BUFFER_COUNT
   #define STM32F4XX_ETH_RX_BUFFER_COUNT 6
#elif (STM32F4XX_ETH_RX_BUFFER_COUNT < 1)
   #error STM32F4XX_ETH_RX_BUFFER_COUNT parameter is not valid
#endif

//RX buffer size
#ifndef STM32F4XX_ETH_RX_BUFFER_SIZE
   #define STM32F4XX_ETH_RX_BUFFER_SIZE 1536
#elif (STM32F4XX_ETH_RX_BUFFER_SIZE != 1536)
   #error STM32F4XX_ETH_RX_BUFFER_SIZE parameter is not valid
#endif

//Interrupt priority grouping
#ifndef STM32F4XX_ETH_IRQ_PRIORITY_GROUPING
   #define STM32F4XX_ETH_IRQ_PRIORITY_GROUPING 3
#elif (STM32F4XX_ETH_IRQ_PRIORITY_GROUPING < 0)
   #error STM32F4XX_ETH_IRQ_PRIORITY_GROUPING parameter is not valid
#endif

//Ethernet interrupt group priority
#ifndef STM32F4XX_ETH_IRQ_GROUP_PRIORITY
   #define STM32F4XX_ETH_IRQ_GROUP_PRIORITY 12
#elif (STM32F4XX_ETH_IRQ_GROUP_PRIORITY < 0)
   #error STM32F4XX_ETH_IRQ_GROUP_PRIORITY parameter is not valid
#endif

//Ethernet interrupt subpriority
#ifndef STM32F4XX_ETH_IRQ_SUB_PRIORITY
   #define STM32F4XX_ETH_IRQ_SUB_PRIORITY 0
#elif (STM32F4XX_ETH_IRQ_SUB_PRIORITY < 0)
   #error STM32F4XX_ETH_IRQ_SUB_PRIORITY parameter is not valid
#endif

//ETH_MACCR register
#define ETH_MACCR_RESERVED15 0x00008000

//Transmit DMA descriptor flags
#define ETH_TDES0_OWN       0x80000000
#define ETH_TDES0_IC        0x40000000
#define ETH_TDES0_LS        0x20000000
#define ETH_TDES0_FS        0x10000000
#define ETH_TDES0_DC        0x08000000
#define ETH_TDES0_DP        0x04000000
#define ETH_TDES0_TTSE      0x02000000
#define ETH_TDES0_CIC       0x00C00000
#define ETH_TDES0_TER       0x00200000
#define ETH_TDES0_TCH       0x00100000
#define ETH_TDES0_TTSS      0x00020000
#define ETH_TDES0_IHE       0x00010000
#define ETH_TDES0_ES        0x00008000
#define ETH_TDES0_JT        0x00004000
#define ETH_TDES0_FF        0x00002000
#define ETH_TDES0_IPE       0x00001000
#define ETH_TDES0_LCA       0x00000800
#define ETH_TDES0_NC        0x00000400
#define ETH_TDES0_LCO       0x00000200
#define ETH_TDES0_EC        0x00000100
#define ETH_TDES0_VF        0x00000080
#define ETH_TDES0_CC        0x00000078
#define ETH_TDES0_ED        0x00000004
#define ETH_TDES0_UF        0x00000002
#define ETH_TDES0_DB        0x00000001
#define ETH_TDES1_TBS2      0x1FFF0000
#define ETH_TDES1_TBS1      0x00001FFF
#define ETH_TDES2_TBAP1     0xFFFFFFFF
#define ETH_TDES3_TBAP2     0xFFFFFFFF
#define ETH_TDES6_TTSL      0xFFFFFFFF
#define ETH_TDES7_TTSH      0xFFFFFFFF

//Receive DMA descriptor flags
#define ETH_RDES0_OWN       0x80000000
#define ETH_RDES0_AFM       0x40000000
#define ETH_RDES0_FL        0x3FFF0000
#define ETH_RDES0_ES        0x00008000
#define ETH_RDES0_DE        0x00004000
#define ETH_RDES0_SAF       0x00002000
#define ETH_RDES0_LE        0x00001000
#define ETH_RDES0_OE        0x00000800
#define ETH_RDES0_VLAN      0x00000400
#define ETH_RDES0_FS        0x00000200
#define ETH_RDES0_LS        0x00000100
#define ETH_RDES0_IPHCE_TSV 0x00000080
#define ETH_RDES0_LCO       0x00000040
#define ETH_RDES0_FT        0x00000020
#define ETH_RDES0_RWT       0x00000010
#define ETH_RDES0_RE        0x00000008
#define ETH_RDES0_DBE       0x00000004
#define ETH_RDES0_CE        0x00000002
#define ETH_RDES0_PCE_ESA   0x00000001
#define ETH_RDES1_DIC       0x80000000
#define ETH_RDES1_RBS2      0x1FFF0000
#define ETH_RDES1_RER       0x00008000
#define ETH_RDES1_RCH       0x00004000
#define ETH_RDES1_RBS1      0x00001FFF
#define ETH_RDES2_RBAP1     0xFFFFFFFF
#define ETH_RDES3_RBAP2     0xFFFFFFFF
#define ETH_RDES4_PV        0x00002000
#define ETH_RDES4_PFT       0x00001000
#define ETH_RDES4_PMT       0x00000F00
#define ETH_RDES4_IPV6PR    0x00000080
#define ETH_RDES4_IPV4PR    0x00000040
#define ETH_RDES4_IPCB      0x00000020
#define ETH_RDES4_IPPE      0x00000010
#define ETH_RDES4_IPHE      0x00000008
#define ETH_RDES4_IPPT      0x00000007
#define ETH_RDES6_RTSL      0xFFFFFFFF
#define ETH_RDES7_RTSH      0xFFFFFFFF

//C++ guard
#ifdef __cplusplus
extern "C" {
#endif


/**
 * @brief Enhanced TX DMA descriptor
 **/

typedef struct
{
   uint32_t tdes0;
   uint32_t tdes1;
   uint32_t tdes2;
   uint32_t tdes3;
   uint32_t tdes4;
   uint32_t tdes5;
   uint32_t tdes6;
   uint32_t tdes7;
} Stm32f4xxTxDmaDesc;


/**
 * @brief Enhanced RX DMA descriptor
 **/

typedef struct
{
   uint32_t rdes0;
   uint32_t rdes1;
   uint32_t rdes2;
   uint32_t rdes3;
   uint32_t rdes4;
   uint32_t rdes5;
   uint32_t rdes6;
   uint32_t rdes7;
} Stm32f4xxRxDmaDesc;


//STM32F4 Ethernet MAC driver
extern const NicDriver stm32f4xxEthDriver;

//STM32F4 Ethernet MAC related functions
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t stm32f4xxEthInit(NetInterface *interface);
/*@
#if !defined(USE_MCBSTM32F400) && !defined(USE_STM324x9I_EVAL) && !defined(USE_STM324xG_EVAL) && !defined(USE_STM32F469I_EVAL) && !defined(USE_STM32F4XX_NUCLEO_144) && !defined(USE_STM32F4_DISCO) && !defined(USE_STM32_E407) && !defined(USE_STM32_P407)
   //Only the selected empty default hook; board overrides need their own frame.
   terminates \true;
   exits \false;
   assigns \nothing;
#else
   terminates \false;
   exits \true;
#endif
*/
void stm32f4xxEthInitGpio(NetInterface *interface);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \false;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void stm32f4xxEthInitDmaDesc(NetInterface *interface);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void stm32f4xxEthTick(NetInterface *interface);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void stm32f4xxEthEnableIrq(NetInterface *interface);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void stm32f4xxEthDisableIrq(NetInterface *interface);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void stm32f4xxEthEventHandler(NetInterface *interface);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t stm32f4xxEthSendPacket(NetInterface *interface,
   const NetBuffer *buffer, size_t offset, NetTxAncillary *ancillary);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \true;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t stm32f4xxEthReceivePacket(NetInterface *interface);

/*@
   requires \valid_read(interface);
   requires \initialized(&interface->promiscuous);
   requires !interface->promiscuous ==>
      \initialized(&interface->acceptAllMulticast);
   requires !interface->promiscuous ==>
      \initialized(interface->macAddr.b + (0 .. 5));
   requires \forall integer n; !interface->promiscuous &&
      0 <= n < MAC_ADDR_FILTER_SIZE ==>
      \initialized(&interface->macAddrFilter[n].refCount);
   requires \forall integer n; !interface->promiscuous &&
      0 <= n < MAC_ADDR_FILTER_SIZE && interface->macAddrFilter[n].refCount > 0 ==>
      \initialized(interface->macAddrFilter[n].addr.b + (0 .. 5));
#if defined(ETH) && defined(TRACE_LEVEL_DEBUG) && NIC_TRACE_LEVEL < TRACE_LEVEL_DEBUG
   // The platform maps these physical registers as ordinary volatile memory.
   // This explicit environment assumption does not verify physical device effects.
   requires \object_pointer(ETH);
   requires \valid(&ETH->MACFFR);
   requires \valid(&ETH->MACA0LR);
   requires \valid(&ETH->MACA0HR);
   requires \valid(&ETH->MACA1LR);
   requires \valid(&ETH->MACA1HR);
   requires \valid(&ETH->MACA2LR);
   requires \valid(&ETH->MACA2HR);
   requires \valid(&ETH->MACA3LR);
   requires \valid(&ETH->MACA3HR);
   requires \valid(&ETH->MACHTLR);
   requires \valid(&ETH->MACHTHR);
   requires \separated(interface, ETH);
   requires \separated(&MAC_UNSPECIFIED_ADDR, ETH);
   requires \initialized(MAC_UNSPECIFIED_ADDR.b + (0 .. 5));
   terminates \true;
   exits \false;
   assigns ETH->MACFFR, ETH->MACA0LR, ETH->MACA0HR, ETH->MACA1LR, ETH->MACA1HR, ETH->MACA2LR, ETH->MACA2HR, ETH->MACA3LR, ETH->MACA3HR, ETH->MACHTLR, ETH->MACHTHR
      \from ETH->MACFFR, ETH->MACA0LR, ETH->MACA0HR, ETH->MACA1LR, ETH->MACA1HR, ETH->MACA2LR, ETH->MACA2HR, ETH->MACA3LR, ETH->MACA3HR, ETH->MACHTLR, ETH->MACHTHR, interface->macAddr,
      interface->macAddrFilter[0 .. MAC_ADDR_FILTER_SIZE - 1],
      MAC_UNSPECIFIED_ADDR,
      interface->promiscuous, interface->acceptAllMulticast,
      indirect:interface, indirect:interface->macAddr,
      indirect:interface->macAddrFilter[0 .. MAC_ADDR_FILTER_SIZE - 1],
      indirect:interface->promiscuous, indirect:interface->acceptAllMulticast;
   assigns \result \from \nothing;
   ensures \result == NO_ERROR;
#else
   // Register guarantees require the SDK type and resolved debug level.
#endif
*/
error_t stm32f4xxEthUpdateMacAddrFilter(NetInterface *interface);
/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \true;
   exits \false;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
error_t stm32f4xxEthUpdateMacConfig(NetInterface *interface);

/*@
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \false;
   //Write effects remain unresolved; no bounded assigns guarantee.
*/
void stm32f4xxEthWritePhyReg(uint8_t opcode, uint8_t phyAddr,
   uint8_t regAddr, uint16_t data);

/*@
#if defined(FRAMAC_STM32F4_PHY_MODEL)
   // Actual backend body under ordinary mapped-register assumptions. Hardware
   // progress, external interference and termination of the busy wait are not
   // claimed. Callers must establish readable initialized register storage.
   requires opcode == SMI_OPCODE_READ ==> \object_pointer(ETH);
   requires opcode == SMI_OPCODE_READ ==>
      \valid(&ETH->MACMIIAR) && \initialized(&ETH->MACMIIAR) &&
      \valid_read(&ETH->MACMIIDR) && \initialized(&ETH->MACMIIDR);
   terminates \false;
   exits \false;
   assigns ETH->MACMIIAR, \result;
#else
   //Body-derived candidate; see proof/frama-c/codebase/ALL_FUNCTION_CONTRACTS.md.
   terminates \false;
   exits \false;
   //Write effects remain unresolved; no bounded assigns guarantee.
#endif
*/
uint16_t stm32f4xxEthReadPhyReg(uint8_t opcode, uint8_t phyAddr,
   uint8_t regAddr);

/*@
   // The byte-loop counter must represent the complete input length.
   requires length <= (uint_t) -1;
   requires \valid_read((const uint8_t *)data + (0 .. length - 1));
   requires \initialized((const uint8_t *)data + (0 .. length - 1));
   terminates \true;
   exits \false;
   assigns \result \from length, ((const uint8_t *)data)[0 .. length - 1],
      indirect:length, indirect:data,
      indirect:((const uint8_t *)data)[0 .. length - 1];
*/
uint32_t stm32f4xxEthCalcCrc(const void *data, size_t length);

//C++ guard
#ifdef __cplusplus
}
#endif

#endif
