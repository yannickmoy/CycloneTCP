/* SPDX-License-Identifier: GPL-2.0-or-later */
#include "drivers/mac/gd32f3xx_eth_driver.c"
#define PROOF_CRC gd32f3xxEthCalcCrc
#include "proof/frama-c/codebase/contexts/crc_initialized64.h"
