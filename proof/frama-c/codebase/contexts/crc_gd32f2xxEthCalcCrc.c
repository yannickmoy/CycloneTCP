/* SPDX-License-Identifier: GPL-2.0-or-later */
#include "drivers/mac/gd32f2xx_eth_driver.c"
#define PROOF_CRC gd32f2xxEthCalcCrc
#include "proof/frama-c/codebase/contexts/crc_initialized64.h"
