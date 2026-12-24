/* SPDX-License-Identifier: GPL-2.0-or-later */
#include "drivers/mac/gd32e5xx_eth_driver.c"
#define PROOF_CRC gd32e5xxEthCalcCrc
#include "proof/frama-c/codebase/contexts/crc_initialized64.h"
