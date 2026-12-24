/* SPDX-License-Identifier: GPL-2.0-or-later */
#include "drivers/mac/xmc4500_eth_driver.c"
#define PROOF_CRC xmc4500EthCalcCrc
#include "proof/frama-c/codebase/contexts/crc_initialized64.h"
