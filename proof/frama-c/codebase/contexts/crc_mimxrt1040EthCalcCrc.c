/* SPDX-License-Identifier: GPL-2.0-or-later */
#include "drivers/mac/mimxrt1040_eth_driver.c"
#define PROOF_CRC mimxrt1040EthCalcCrc
#include "proof/frama-c/codebase/contexts/crc_initialized64.h"
