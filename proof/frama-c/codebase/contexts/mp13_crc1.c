/* SPDX-License-Identifier: GPL-2.0-or-later */
#include "drivers/mac/stm32mp13xx_eth1_driver.c"
#define PROOF_CRC stm32mp13xxEth1CalcCrc
#include "proof/frama-c/codebase/contexts/mp13_crc_context.h"
