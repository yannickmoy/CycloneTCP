/* SPDX-License-Identifier: GPL-2.0-or-later */
#include "drivers/mac/stm32h7rsxx_eth_driver.c"
#define PROOF_CRC stm32h7rsxxEthCalcCrc
#include "proof/frama-c/codebase/contexts/crc_initialized64.h"
