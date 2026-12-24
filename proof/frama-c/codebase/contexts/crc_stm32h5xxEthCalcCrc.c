/* SPDX-License-Identifier: GPL-2.0-or-later */
#include "drivers/mac/stm32h5xx_eth_driver.c"
#define PROOF_CRC stm32h5xxEthCalcCrc
#include "proof/frama-c/codebase/contexts/crc_initialized64.h"
