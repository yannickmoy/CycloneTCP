/* SPDX-License-Identifier: GPL-2.0-or-later */
#include "drivers/mac/at32f4xx_eth_driver.c"
#define PROOF_CRC at32f4xxEthCalcCrc
#include "proof/frama-c/codebase/contexts/crc_initialized64.h"
