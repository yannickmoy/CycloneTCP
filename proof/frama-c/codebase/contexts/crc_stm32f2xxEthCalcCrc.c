/* SPDX-License-Identifier: GPL-2.0-or-later */
#include "drivers/mac/stm32f2xx_eth_driver.c"
#define PROOF_CRC stm32f2xxEthCalcCrc
#include "proof/frama-c/codebase/contexts/crc_initialized64.h"
