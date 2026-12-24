/* SPDX-License-Identifier: GPL-2.0-or-later */
#include "drivers/mac/stm32mp13xx_eth2_driver.c"
#define PROOF_CRC stm32mp13xxEth2CalcCrc
#include "proof/frama-c/codebase/contexts/mp13_crc_context.h"
